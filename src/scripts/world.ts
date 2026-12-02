/**
 * The world engine.
 *
 * The page is a tall column: the present at the top, the past at the bottom.
 * The visitor lands at the bottom and scrolls up. The character's position is
 * tied to scroll progress, so it walks the trail as the page moves.
 */
import { stages, outfits, NOW, type Quest } from '../data/journey';
import {
	sprite,
	characterSheet,
	loadCharacter,
	groundTile,
	edgeTile,
	rng,
	FRAME_W,
	FRAME_H,
	SHEET_COLS,
	SHEET_ROWS,
	FACING,
} from './pixelart';

const BAND_MAX = 760; // keep in sync with --band in world.css
const SVG = 'http://www.w3.org/2000/svg';
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June', 'July', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const root = document.documentElement;
const world = document.getElementById('world') as HTMLElement | null;

if (world) {
	loadCharacter()
		.catch(() => {
			/* the engine falls back to a block figure */
		})
		.finally(() => start(world));
}

/** "2024-06" -> months since year 0, so dates can be compared and interpolated. */
const months = (date: string) => {
	const [y, m] = date.split('-').map(Number);
	return y * 12 + m - 1;
};

function start(world: HTMLElement) {
	const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
	const player = document.getElementById('player') as HTMLElement;
	const trail = world.querySelector('.trail') as SVGSVGElement;
	const trailBed = trail.querySelector('.trail__bed') as SVGPathElement;
	const trailDots = trail.querySelector('.trail__dots') as SVGPathElement;
	const trailLanes = trail.querySelector('.trail__lanes') as SVGGElement;
	const propsLayer = world.querySelector('.props') as HTMLElement;
	const hudZone = document.getElementById('hud-zone');
	const hudQuests = document.getElementById('hud-quests');
	const hudGigs = document.getElementById('hud-gigs');

	const stageEls = new Map<string, HTMLElement>();
	world.querySelectorAll<HTMLElement>('[data-stage]').forEach((el) => stageEls.set(el.dataset.stage!, el));
	const questEls = new Map<string, HTMLElement>();
	world.querySelectorAll<HTMLElement>('.quest').forEach((el) => questEls.set(el.dataset.quest!, el));

	const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

	/* ---------- one-off painting ---------- */

	function applySprite(el: HTMLElement) {
		const s = sprite(el.dataset.sprite!, el.dataset.variant);
		// --fit shrinks a landmark that would be too wide for a phone screen.
		el.style.width = `calc(var(--px) * var(--fit, 1) * ${s.w}px)`;
		el.style.height = `calc(var(--px) * var(--fit, 1) * ${s.h}px)`;
		el.style.backgroundImage = `url(${s.url})`;
		if (s.frames && s.frames > 1) {
			// An animated strip: step through the frames by sliding the image along.
			el.classList.add('is-strip');
			el.style.backgroundSize = `${s.frames * 100}% 100%`;
			el.style.setProperty('--frames', String(s.frames));
			el.style.setProperty('--strip-w', `calc(var(--px) * var(--fit, 1) * ${s.w * s.frames}px)`);
			el.style.animationDuration = `${(s.frames / (s.fps ?? 6)).toFixed(3)}s`;
		}
	}
	world.querySelectorAll<HTMLElement>('[data-sprite]').forEach(applySprite);

	stages.forEach((stage, i) => {
		const el = stageEls.get(stage.id);
		if (!el) return;
		el.style.setProperty('--tile', `url(${stage.theme.tile ?? groundTile(stage.theme, stage.id)})`);
		if (stage.theme.tileSize) el.style.setProperty('--tile-size', String(stage.theme.tileSize));
		const above = stages[i + 1];
		if (above) el.style.setProperty('--rag', `url(${edgeTile(above.theme.ground, stage.id + 'edge')})`);
	});

	const sheets = new Map<string, string>();
	function sheetFor(outfitId: string) {
		let url = sheets.get(outfitId);
		if (!url) {
			const outfit = outfits[outfitId] ?? outfits.me;
			url = outfit.sheet ?? characterSheet(outfit).url;
			sheets.set(outfitId, url);
		}
		return url;
	}

	/* ---------- layout: path, quests, lanes, scenery ---------- */

	interface P {
		x: number;
		y: number;
	}
	interface Stop extends P {
		q: Quest;
		el: HTMLElement;
		/** Where the character stands when it visits. */
		stand: P;
	}
	interface Lane {
		q: Quest;
		t0: number;
		t1: number;
		/** Where the lane runs on the page: from y0 at its stop up to y1 where it ends (y1 is the smaller number). */
		y0: number;
		y1: number;
	}
	let px = 2;
	let W = 0;
	let bandLeft = 0;
	let bandW = 0;
	let pts: P[] = []; // the path, from the start (largest y) to the end (smallest y)
	let startY = 0;
	let endY = 0;
	let zones: { id: string; top: number; bottom: number }[] = [];
	let stops: Stop[] = [];
	let anchors: { t: number; y: number }[] = []; // date <-> height, oldest first
	let lanes: Lane[] = [];
	let scenery: { el: HTMLElement; x: number; y: number }[] = [];

	const toWorld = (el: HTMLElement, p: P): P => ({
		x: bandLeft + bandW * p.x,
		y: el.offsetTop + el.offsetHeight * (1 - p.y),
	});

	/** Where the trail is, left to right, at a given height in the world. */
	function pathX(y: number) {
		if (y >= pts[0].y) return pts[0].x;
		const last = pts[pts.length - 1];
		if (y <= last.y) return last.x;
		let i = 0;
		while (i < pts.length - 2 && pts[i + 1].y > y) i++;
		const a = pts[i];
		const b = pts[i + 1];
		const t = (a.y - y) / (a.y - b.y);
		const s = t * t * (3 - 2 * t);
		return a.x + (b.x - a.x) * s;
	}

	/** The height in the world that a date falls at. */
	function dateToY(t: number) {
		if (t <= anchors[0].t) return anchors[0].y;
		for (let i = 1; i < anchors.length; i++) {
			const a = anchors[i - 1];
			const b = anchors[i];
			if (t <= b.t) return b.t === a.t ? b.y : a.y + ((b.y - a.y) * (t - a.t)) / (b.t - a.t);
		}
		return anchors[anchors.length - 1].y;
	}

	/** The date at a height in the world. */
	function yToDate(y: number) {
		if (y >= anchors[0].y) return anchors[0].t;
		for (let i = 1; i < anchors.length; i++) {
			const a = anchors[i - 1];
			const b = anchors[i];
			if (y >= b.y) return a.y === b.y ? b.t : a.t + ((b.t - a.t) * (a.y - y)) / (a.y - b.y);
		}
		return anchors[anchors.length - 1].t;
	}

	function layout() {
		px = parseFloat(getComputedStyle(world).getPropertyValue('--px')) || 2;
		W = world.clientWidth;
		bandW = Math.min(W, BAND_MAX);
		bandLeft = (W - bandW) / 2;

		// Landmarks shrink to fit narrow screens: at most 52% of the band for a main stop, 43% for a side one.
		for (const el of questEls.values()) {
			const art = el.querySelector<HTMLElement>('.quest__art');
			if (!art) continue;
			const max = bandW * (el.classList.contains('quest--side') ? 0.43 : 0.52);
			art.style.setProperty('--fit', String(Math.min(1, max / (sprite(art.dataset.sprite!).w * px)).toFixed(3)));
		}

		pts = [];
		zones = [];
		const found: { q: Quest; el: HTMLElement; at: P }[] = [];
		for (const stage of stages) {
			const el = stageEls.get(stage.id);
			if (!el) continue;
			zones.push({ id: stage.id, top: el.offsetTop, bottom: el.offsetTop + el.offsetHeight });
			for (const p of stage.path) pts.push(toWorld(el, p));
			for (const q of stage.quests) {
				const at = toWorld(el, q.pos);
				if (q.kind !== 'side') pts.push(at);
				const qEl = questEls.get(q.id);
				if (qEl) found.push({ q, el: qEl, at });
			}
		}
		pts.sort((a, b) => b.y - a.y);
		startY = pts[0].y;
		endY = pts[pts.length - 1].y;

		stops = found.map(({ q, el, at }) => {
			let stand: P;
			if (q.kind === 'side') {
				const dir = at.x > pathX(at.y) ? 1 : -1;
				stand = { x: at.x - dir * (el.offsetWidth / 2 + px * 9), y: at.y + el.offsetHeight / 2 - px * 2 };
			} else {
				stand = { x: at.x + (q.side === 'left' ? -1 : 1) * px * 10, y: at.y };
			}
			return { q, el, x: at.x, y: at.y, stand };
		});
		stops.sort((a, b) => b.y - a.y);

		// Every stop pins its start date to its height; dates in between are interpolated.
		anchors = [{ t: months(stops[0].q.start) - 6, y: startY }];
		for (const s of stops) anchors.push({ t: Math.max(months(s.q.start), anchors[anchors.length - 1].t), y: s.y });
		anchors.push({ t: Math.max(months(NOW), anchors[anchors.length - 1].t), y: endY });

		// Rooms with a wall along the top get a doorway where the trail passes through.
		stageEls.forEach((el) => {
			if (el.dataset.walled !== undefined) el.style.setProperty('--door', `${Math.round(pathX(el.offsetTop))}px`);
		});

		drawTrail();
		scatter();
		lastMonth = -1; // forces the HUD to refresh
	}

	function drawTrail() {
		const H = world.offsetHeight;
		trail.setAttribute('width', String(W));
		trail.setAttribute('height', String(H));
		trail.setAttribute('viewBox', `0 0 ${W} ${H}`);

		// A staircase of pixel-sized steps, so the trail reads as pixel art.
		const step = px * 3;
		const snap = (v: number) => Math.round(v / px) * px;
		const stair = (from: number, to: number, off: number) => {
			let d = `M${snap(pathX(from) + off)} ${Math.round(from)}`;
			for (let y = from - step; y > to; y -= step) d += `V${Math.round(y)}H${snap(pathX(y) + off)}`;
			return d + `V${Math.round(to)}`;
		};
		const d = stair(startY, endY, 0);
		trailBed.setAttribute('d', d);
		trailDots.setAttribute('d', d);
		const bedHalf = px * 11;
		trailBed.style.strokeWidth = `${bedHalf * 2}`;
		trailDots.style.strokeWidth = `${px * 2}`;
		trailDots.style.strokeDasharray = `${px * 3} ${px * 9}`;

		// One coloured lane per gig, running beside the trail from its start to its end.
		trailLanes.textContent = '';
		lanes = [];
		const pitch = px * 4;
		const slotEnds: number[] = []; // per slot: the height where its latest lane ends
		const add = (tag: string, cls: string, attrs: Record<string, string>) => {
			const el = document.createElementNS(SVG, tag);
			el.setAttribute('class', cls);
			for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
			trailLanes.appendChild(el);
			return el;
		};
		for (const s of stops) {
			const q = s.q;
			if (!q.end) continue;
			const t0 = months(q.start);
			const t1 = months(q.end);
			const y0 = s.y;
			const y1 = Math.max(endY, Math.min(y0 - px * 16, dateToY(t1)));
			lanes.push({ q, t0, t1, y0, y1 });
			let slot = slotEnds.findIndex((end) => end > y0 + px * 8);
			if (slot < 0) slot = slotEnds.length;
			slotEnds[slot] = y1;
			const off = (slot % 2 ? 1 : -1) * (bedHalf + px * 3 + Math.floor(slot / 2) * pitch);
			const laneX = snap(pathX(y0) + off);
			const width = px * (q.kind === 'main' ? 2 : 1.5);

			// The spur that ties the lane to its stop: dotted out to a side quest, solid for a main one.
			const from = q.kind === 'side' ? Math.round(s.x) : snap(pathX(y0));
			const spur = add('path', q.kind === 'side' ? 'lane lane--spur' : 'lane', {
				d: `M${from} ${Math.round(y0)}H${laneX}`,
				stroke: q.color,
				'stroke-width': String(width),
			});
			if (q.kind === 'side') spur.setAttribute('stroke-dasharray', `${px * 2} ${px * 2}`);

			const line = stair(y0, y1, off);
			add('path', 'lane lane--edge', { d: line, 'stroke-width': String(width + px * 1.5) });
			add('path', 'lane', { d: line, stroke: q.color, 'stroke-width': String(width) });
			const cap = px * 4;
			add('rect', 'lane__cap', {
				x: String(snap(pathX(y1) + off) - cap / 2),
				y: String(Math.round(y1) - cap / 2),
				width: String(cap),
				height: String(cap),
				fill: q.color,
				'stroke-width': String(px * 0.75),
			});
		}
	}

	function scatter() {
		propsLayer.textContent = '';
		scenery = [];

		// Things scenery must not land on: quests, hand-placed decor, and text.
		const blocks = [...world.querySelectorAll<HTMLElement>('.quest, .decor, [data-block]')].map((el) => {
			const r = el.getBoundingClientRect();
			const pad = px * 8;
			return { l: r.left - pad, r: r.right + pad, t: r.top + scrollY - pad, b: r.bottom + scrollY + pad };
		});
		const corridor = px * 32;
		const placed: { x: number; y: number; w: number; h: number }[] = [];
		const nodes: { el: HTMLElement; foot: number }[] = [];

		for (const stage of stages) {
			const el = stageEls.get(stage.id);
			if (!el) continue;
			const top = el.offsetTop;
			const h = el.offsetHeight;
			const rand = rng(stage.id + 'scatter');
			const density = clamp((W * h) / (390 * 800), 0.6, 4);
			for (const [id, perScreen] of Object.entries(stage.scatter)) {
				const count = Math.round(perScreen * density);
				for (let i = 0; i < count; i++) {
					const variant = id === 'flower' && rand() > 0.5 ? 'b' : undefined;
					const s = sprite(id, variant);
					const sw = s.w * px;
					const sh = s.h * px;
					for (let tries = 0; tries < 16; tries++) {
						const x = rand() * (W - sw);
						const y = top + px * 14 + rand() * (h - sh - px * 28);
						const cx = x + sw / 2;
						const cy = y + sh / 2;
						if (Math.abs(cx - pathX(y + sh)) < corridor + sw / 2) continue;
						if (Math.abs(cx - pathX(y)) < corridor + sw / 2) continue;
						if (blocks.some((k) => x < k.r && x + sw > k.l && y < k.b && y + sh > k.t)) continue;
						if (placed.some((o) => Math.abs(o.x - cx) < (o.w + sw) * 0.6 && Math.abs(o.y - cy) < (o.h + sh) * 0.6))
							continue;
						placed.push({ x: cx, y: cy, w: sw, h: sh });
						const node = document.createElement('i');
						node.className = 'prop sprite';
						node.dataset.sprite = id;
						if (variant) node.dataset.variant = variant;
						applySprite(node);
						node.style.left = `${Math.round(x)}px`;
						node.style.top = `${Math.round(y)}px`;
						node.style.setProperty('--delay', `${(rand() * -8).toFixed(2)}s`);
						nodes.push({ el: node, foot: y + sh });
						scenery.push({ el: node, x: cx, y: y + sh });
						break;
					}
				}
			}
		}
		// Things lower on screen overlap things higher up.
		nodes.sort((a, b) => a.foot - b.foot).forEach((n) => propsLayer.appendChild(n.el));
	}

	/* ---------- the character ---------- */

	const pos = { x: 0, y: 0 };
	let trackY = 0; // where the scroll says the character should be on the trail
	let ready = false;
	let facing: keyof typeof FACING = 'down';
	let travelled = 0;
	let lastMoveAt = 0;
	let prevTime = performance.now();
	let currentZone = '';
	let worn = '';
	let lastMonth = -1;
	let frameCol = -1;
	let frameRow = -1;

	/** A walk off the trail to visit a stop. While it runs, scrolling does not move the character. */
	let detour: {
		stop: Stop;
		phase: 'going' | 'acting' | 'there' | 'returning';
		until: number;
		scroll0: number;
		/** Walking speed in px per second: brisk, and never more than about a second to arrive. */
		speed: number;
	} | null = null;

	player.style.setProperty('--fw', String(FRAME_W));
	player.style.setProperty('--fh', String(FRAME_H));
	player.style.setProperty('--cols', String(SHEET_COLS));
	player.style.setProperty('--rows', String(SHEET_ROWS));

	player.addEventListener('animationend', (e) => {
		if (e.animationName === 'change') player.classList.remove('is-changing');
	});

	function wear(outfitId: string, flash = true) {
		if (outfitId === worn) return;
		worn = outfitId;
		player.style.setProperty('--sheet', `url(${sheetFor(outfitId)})`);
		if (flash && !reduceMotion) {
			player.classList.remove('is-changing');
			void player.offsetWidth; // restart the animation
			player.classList.add('is-changing');
		}
	}

	const stageOutfit = () => stages.find((s) => s.id === currentZone)?.outfit ?? 'me';
	/** What to wear at a stop: its own outfit for a side quest, otherwise the outfit of the world it belongs to. */
	const outfitAt = (q: Quest) => q.outfit ?? stages.find((s) => s.quests.includes(q))?.outfit ?? 'me';

	function setZone(id: string) {
		if (id === currentZone) return;
		const first = currentZone === '';
		currentZone = id;
		root.dataset.stage = id;
		lastMonth = -1;
		if (!detour) wear(stageOutfit(), !first);
	}

	function renderHud() {
		// The colour key names the gigs whose lane is beside the character right now. It goes by
		// position, not date: several stops share a month, so a date alone would list a gig for
		// screens before its lane starts and after it ends.
		if (hudGigs) {
			const active = lanes.filter((l) => trackY <= l.y0 && trackY >= l.y1);
			const key = active.map((l) => l.q.id).join();
			if (hudGigs.dataset.key !== key) {
				hudGigs.dataset.key = key;
				hudGigs.textContent = '';
				for (const l of active) {
					const li = document.createElement('li');
					li.style.setProperty('--gig', l.q.color);
					li.textContent = l.q.short;
					hudGigs.appendChild(li);
				}
			}
		}
		const t = Math.round(yToDate(trackY));
		if (t === lastMonth) return;
		lastMonth = t;
		const stage = stages.find((s) => s.id === currentZone);
		if (hudZone && stage) {
			// Just the point in time: the worlds themselves carry no labels, only the title cards do.
			hudZone.textContent = stage.kind === 'spawn' ? stage.era : `${MONTHS[t % 12]} ${Math.floor(t / 12)}`;
		}
	}

	function leave() {
		if (!detour) return;
		detour.phase = 'returning';
		player.classList.remove('is-acting', 'is-action');
		wear(stageOutfit());
	}

	function tick(now: number) {
		const dt = Math.min(0.05, (now - prevTime) / 1000);
		prevTime = now;
		const vh = window.innerHeight;
		const sy = window.scrollY;
		const maxScroll = Math.max(1, root.scrollHeight - vh);
		const progress = 1 - clamp(sy / maxScroll, 0, 1);
		const targetY = startY + (endY - startY) * progress;

		if (!ready || reduceMotion) {
			trackY = targetY;
		} else {
			trackY += (targetY - trackY) * (1 - Math.pow(0.0004, dt));
			if (Math.abs(targetY - trackY) < 0.4) trackY = targetY;
			trackY = clamp(trackY, sy + vh * 0.3, sy + vh * 0.9); // never fall off screen on a fast flick
		}
		trackY = clamp(trackY, endY, startY);
		// On short screens (small phones, landscape) the ends of the trail can sit outside the first
		// or last screenful. Keep him in view there; he then stands just past the end of the trail.
		trackY = clamp(trackY, sy + vh * 0.3, sy + vh * 0.93);
		const home = { x: pathX(trackY), y: trackY };

		const before = { x: pos.x, y: pos.y };
		if (!detour) {
			pos.x = home.x;
			pos.y = home.y;
		} else {
			const speed = detour.speed;
			const walkTo = (to: P, v: number) => {
				const dx = to.x - pos.x;
				const dy = to.y - pos.y;
				const dist = Math.hypot(dx, dy);
				if (dist <= v * dt) {
					pos.x = to.x;
					pos.y = to.y;
					return true;
				}
				pos.x += (dx / dist) * v * dt;
				pos.y += (dy / dist) * v * dt;
				return false;
			};
			const { stop } = detour;
			if (detour.phase === 'going') {
				if (Math.abs(sy - detour.scroll0) > 80) leave();
				else if (walkTo(stop.stand, speed)) {
					detour.phase = 'acting';
					wear(outfitAt(stop.q));
					const act = stop.q.action;
					if (act) {
						// A drawn action for this stop: play it through once, then open the card while it loops.
						player.style.setProperty('--act-sheet', `url(${act.sheet})`);
						player.style.setProperty('--act-frames', String(act.frames));
						player.style.setProperty('--act-w', String(act.frameW ?? 48));
						player.style.setProperty('--act-time', `${(act.frames / act.fps).toFixed(3)}s`);
						player.classList.add('is-action');
						detour.until = now + clamp((act.frames / act.fps) * 1000, 450, 1800);
					} else {
						player.classList.add('is-acting');
						detour.until = now + 450;
					}
				}
			} else if (detour.phase === 'acting') {
				if (now > detour.until) {
					player.classList.remove('is-acting');
					detour.phase = 'there';
					openQuest(stop.q.id);
				}
			} else if (detour.phase === 'returning') {
				// The trail spot he is heading for moves with the page, so a fixed walking pace loses to
				// any flick. Close most of the gap every frame, and skip the walk if he is a screen behind.
				const gap = Math.hypot(home.x - pos.x, home.y - pos.y);
				if (gap > vh || walkTo(home, Math.max(speed * 1.3, gap * 8))) {
					detour = null;
					// He may have crossed into another world on the way back: dress for where he is now.
					wear(stageOutfit());
				}
			}
		}
		player.style.transform = `translate3d(${Math.round(pos.x)}px, ${Math.round(pos.y)}px, 0)`;

		// Which way is it walking, and which frame of the walk cycle?
		const dx = pos.x - before.x;
		const dy = pos.y - before.y;
		const moved = Math.hypot(dx, dy);
		if (ready && moved > 0.35) {
			lastMoveAt = now;
			travelled += moved;
			const sideways = Math.abs(dx) > Math.abs(dy) * (facing === 'left' || facing === 'right' ? 0.4 : 0.6);
			facing = sideways ? (dx > 0 ? 'right' : 'left') : dy < 0 ? 'up' : 'down';
		}
		const idle = now - lastMoveAt > 180;
		if (idle) facing = 'down'; // turns to face you when you stop
		const col = idle ? 0 : Math.floor(travelled / (px * 9)) % SHEET_COLS;
		const row = FACING[facing];
		if (col !== frameCol || row !== frameRow) {
			frameCol = col;
			frameRow = row;
			player.style.setProperty('--col', String(col));
			player.style.setProperty('--row', String(row));
		}
		player.classList.toggle('is-idle', idle);

		// Which stage is it in? Changes the outfit and the HUD.
		const zone = zones.find((z) => trackY >= z.top && trackY < z.bottom) ?? zones[zones.length - 1];
		setZone(zone.id);
		renderHud();

		// Wake up quests and scenery it walks past.
		const reach = px * 60;
		for (const s of stops) s.el.classList.toggle('is-near', Math.abs(s.y - trackY) < reach);
		if (!reduceMotion && moved > 0.35) {
			for (const s of scenery) {
				if (Math.abs(s.y - pos.y) < px * 16 && Math.abs(s.x - pos.x) < px * 40 && !s.el.classList.contains('is-rustle')) {
					s.el.classList.add('is-rustle');
					s.el.addEventListener('animationend', () => s.el.classList.remove('is-rustle'), { once: true });
				}
			}
		}

		ready = true;
		requestAnimationFrame(tick);
	}

	/* ---------- quest cards ---------- */

	const STORE = 'sladefolio:quests';
	const opened = new Set<string>();
	try {
		for (const id of JSON.parse(sessionStorage.getItem(STORE) ?? '[]')) {
			if (questEls.has(id)) opened.add(id);
		}
	} catch {
		/* storage unavailable: the counter just starts from zero */
	}

	function renderQuestCount(pop = false) {
		for (const [id, el] of questEls) el.classList.toggle('is-done', opened.has(id));
		if (!hudQuests) return;
		hudQuests.textContent = `Quests ${opened.size}/${questEls.size}`;
		if (pop && !reduceMotion) {
			hudQuests.classList.remove('is-pop');
			void hudQuests.offsetWidth;
			hudQuests.classList.add('is-pop');
		}
	}

	function openQuest(id: string) {
		const card = document.getElementById(`card-${id}`) as HTMLDialogElement | null;
		if (!card || card.open) return;
		card.showModal();
		history.replaceState(null, '', `#${id}`);
		if (!opened.has(id)) {
			opened.add(id);
			try {
				sessionStorage.setItem(STORE, JSON.stringify([...opened]));
			} catch {
				/* fine */
			}
			renderQuestCount(true);
		}
	}

	/** Tap a stop: the character walks over, does its bit, then the card opens. */
	function visit(id: string) {
		const stop = stops.find((s) => s.q.id === id);
		if (!stop) return;
		if (reduceMotion) return openQuest(id);
		if (detour && detour.stop === stop && detour.phase !== 'returning') return;
		player.classList.remove('is-acting', 'is-action');
		const dist = Math.hypot(stop.stand.x - pos.x, stop.stand.y - pos.y);
		detour = { stop, phase: 'going', until: 0, scroll0: window.scrollY, speed: Math.max(px * 150, dist / 0.9) };
	}

	world.addEventListener('click', (e) => {
		const btn = (e.target as HTMLElement).closest<HTMLElement>('.quest');
		if (btn) visit(btn.dataset.quest!);
	});

	document.querySelectorAll<HTMLDialogElement>('dialog.card').forEach((card) => {
		card.addEventListener('close', () => {
			if (location.hash === `#${card.id.replace('card-', '')}`) {
				history.replaceState(null, '', location.pathname);
			}
			leave();
		});
	});

	/* ---------- go ---------- */

	layout();
	renderQuestCount();

	// Land at the bottom (the past), or wherever the visitor left off last time.
	// Skipped if they have already started scrolling while the page was loading.
	const boot = window as { __startAt?: number; __startScroll?: number };
	if (Math.abs(window.scrollY - (boot.__startScroll ?? 0)) < 8) {
		window.scrollTo(0, Math.max(0, root.scrollHeight - window.innerHeight) * (boot.__startAt ?? 1));
	}

	// A link straight to a quest (slademendoza.com/#car-flipping) lands there with the card open.
	const linked = stops.find((s) => `#${s.q.id}` === location.hash);
	if (linked) {
		const maxScroll = Math.max(1, root.scrollHeight - window.innerHeight);
		// Put the stop a little below the middle of the screen, whatever the screen's height.
		window.scrollTo(0, clamp(linked.y - window.innerHeight * 0.6, 0, maxScroll));
		detour = { stop: linked, phase: 'there', until: 0, scroll0: window.scrollY, speed: px * 150 };
		pos.x = linked.stand.x;
		pos.y = linked.stand.y;
		wear(outfitAt(linked.q), false);
		// Focus the stop first, so closing the card returns keyboard focus to it instead of nowhere.
		linked.el.focus({ preventScroll: true });
		openQuest(linked.q.id);
	}

	let lastW = W;
	let lastH = world.offsetHeight;
	new ResizeObserver(() => {
		if (world.clientWidth === lastW && world.offsetHeight === lastH) return;
		lastW = world.clientWidth;
		lastH = world.offsetHeight;
		layout();
	}).observe(world);

	// Remember where the visitor was, so coming back from Writings or Resume doesn't restart the climb.
	const remember = () => {
		try {
			const maxScroll = Math.max(1, root.scrollHeight - window.innerHeight);
			sessionStorage.setItem('sladefolio:scroll', String(window.scrollY / maxScroll));
		} catch {
			/* fine */
		}
	};
	window.addEventListener('pagehide', remember);
	document.addEventListener('visibilitychange', () => document.hidden && remember());

	document.querySelectorAll<HTMLElement>('[data-to-top]').forEach((el) =>
		el.addEventListener('click', (e) => {
			e.preventDefault();
			window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
		}),
	);

	root.classList.add('world-ready');
	requestAnimationFrame(tick);

	// Scenery keeps clear of the name and tagline, and those change size when the pixel font
	// arrives. If the engine started first, place the scenery again once the fonts are in.
	document.fonts?.ready.then(() => layout());
}
