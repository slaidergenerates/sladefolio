/**
 * The world engine.
 *
 * The page is a tall column: the present at the top, the past at the bottom.
 * The visitor lands at the bottom and scrolls up. The character's position is
 * tied to scroll progress, so it walks the trail as the page moves.
 */
import { stages, outfits, NOW, type Quest } from '../data/journey';
import { paintTrail, paintCampusTrail } from './trail-art';
import { prefersReducedMotion } from './motion';
import {
	sprite,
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
const STRIDE_PER_FRAME = 3.4; // native pixels travelled per walking cel
const MAX_WALK_FPS = 16;
const root = document.documentElement;
const world = document.getElementById('world') as HTMLElement | null;

/** "2024-06" -> months since year 0, so dates can be compared and interpolated. */
const months = (date: string) => {
	const [y, m] = date.split('-').map(Number);
	return y * 12 + m - 1;
};

/** A school's landmark marks graduation. A job's landmark marks its first month. */
const milestone = (q: Quest) => q.kind === 'school' ? q.end ?? q.start : q.start;

function start(world: HTMLElement) {
	let reduceMotion = prefersReducedMotion();
	const player = document.getElementById('player') as HTMLElement;
	const bodySprite = player.querySelector<HTMLElement>('.player__sprite')!;
	const shadow = player.querySelector<HTMLElement>('.player__shadow')!;
	bodySprite.style.transformOrigin = '50% 100%';
	const trail = world.querySelector('.trail') as SVGSVGElement;
	const trailSurfaces = trail.querySelector('.trail__surfaces') as SVGGElement;
	const trailLanes = trail.querySelector('.trail__lanes') as SVGGElement;
	const propsLayer = world.querySelector('.props') as HTMLElement;
	const hudZone = document.getElementById('hud-zone');
	const hudSchool = document.getElementById('hud-school');
	const hudQuests = document.getElementById('hud-quests');
	const hudGigs = document.getElementById('hud-gigs');

	const stageEls = new Map<string, HTMLElement>();
	world.querySelectorAll<HTMLElement>('[data-stage]').forEach((el) => stageEls.set(el.dataset.stage!, el));
	const questEls = new Map<string, HTMLElement>();
	world.querySelectorAll<HTMLElement>('.quest').forEach((el) => questEls.set(el.dataset.quest!, el));

	const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

	/* ---------- one-off painting ---------- */

	// Only run sprite-strip animations close enough to be seen.
	const animatedSprites = new IntersectionObserver((entries) => {
		for (const entry of entries) {
			(entry.target as HTMLElement).style.animationPlayState = entry.isIntersecting ? 'running' : 'paused';
		}
	}, { rootMargin: '100px' });

	function applySprite(el: HTMLElement) {
		const s = sprite(el.dataset.sprite!, el.dataset.variant);
		// --fit shrinks a landmark that would be too wide for a phone screen.
		el.style.width = `calc(var(--px) * var(--fit, 1) * ${s.w}px)`;
		el.style.height = `calc(var(--px) * var(--fit, 1) * ${s.h}px)`;
		el.style.backgroundImage = `url(${s.url})`;
		if (s.frames && s.frames > 1) {
			// An animated strip: step through the frames by sliding the image along.
			el.classList.add('is-strip');
			el.style.animationPlayState = 'paused';
			animatedSprites.observe(el);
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
		el.style.setProperty('--tile', `url("${stage.theme.tile}")`);
		el.style.setProperty('--tile-size', String(stage.theme.tileSize));
		const above = stages[i + 1];
		const wall = stage.theme.wallTile ? stage.theme : above?.theme;
		if (el.hasAttribute('data-walled') && wall?.wallTile && wall.doorTile) {
			el.setAttribute('data-painted-wall', '');
			el.style.setProperty('--wall-tile', `url("${wall.wallTile}")`);
			el.style.setProperty('--door-tile', `url("${wall.doorTile}")`);
		} else if (above) {
			el.style.setProperty('--rag', `url(${edgeTile(above.theme.ground, stage.id + 'edge')})`);
		}
	});

	/* ---------- layout: path, quests, lanes, scenery ---------- */

	interface P {
		x: number;
		y: number;
	}
	interface Stop extends P {
		q: Quest;
		scale: number;
		el: HTMLElement;
		/** Where the character stands when it visits. */
		stand: P;
	}
	interface Lane {
		q: Quest;
		fromY: number;
		toY: number;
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
	// The campus environment and its graduation landmark have different extents.
	let campuses: { school: Stop; from: number; to: number }[] = [];
	let anchors: { t: number; y: number }[] = []; // date <-> height, oldest first
	let lanes: Lane[] = [];
	let calendarPins: number[] = [];
	const snap = (value: number) => Math.round(value / px) * px;
	type Bounds = { l: number; r: number; t: number; b: number };
	const overlaps = (a: Bounds, b: Bounds, pad: number) =>
		a.l < b.r + pad && b.l < a.r + pad && a.t < b.b + pad && b.t < a.b + pad;
	const boundsOf = (el: HTMLElement): Bounds => {
		const rect = el.getBoundingClientRect();
		const worldRect = world.getBoundingClientRect();
		return { l: rect.left - worldRect.left, r: rect.right - worldRect.left,
			t: rect.top - worldRect.top, b: rect.bottom - worldRect.top };
	};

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

		pts = [];
		zones = [];
		const found: { q: Quest; el: HTMLElement; at: P }[] = [];
		for (const stage of stages) {
			const el = stageEls.get(stage.id);
			if (!el) continue;
			zones.push({ id: stage.id, top: el.offsetTop, bottom: el.offsetTop + el.offsetHeight });
			for (const p of stage.path) {
				const point = toWorld(el, p);
				if (stage.kind === 'summit') {
					point.y = Math.min(point.y, el.offsetTop + window.innerHeight * .84);
					el.style.setProperty('--summit-feet', `${point.y - el.offsetTop}px`);
				}
				pts.push(point);
			}
			for (const q of stage.quests) {
				const qEl = questEls.get(q.id);
				if (!qEl) continue;
				const art = qEl.querySelector<HTMLElement>('.quest__art')!;
				const nativeWidth = sprite(q.landmark).w;
				// Keep quest art at a whole-number pixel scale. Bend the path a little
				// farther from a landmark on smaller phones to make the full piece fit.
				const scale = Math.max(1, Math.min(px, Math.floor((W - px * 54) / nativeWidth)));
				art.style.setProperty('--fit', String(scale / px));
				const w = nativeWidth * scale;
				const at = toWorld(el, q.pos);
				if (q.kind === 'side') {
					at.x = clamp(at.x, w / 2 + px * 3, W - w / 2 - px * 3);
				} else {
					const clearance = w + px * 31;
					at.x = q.side === 'left' ? Math.max(at.x, clearance) : Math.min(at.x, W - clearance);
					pts.push(at);
				}
				found.push({ q, el: qEl, at });
			}
		}
		pts.sort((a, b) => b.y - a.y);
		startY = pts[0].y;
		endY = pts[pts.length - 1].y;

		// A landmark occupies several metres of the route. Reserve the aisle
		// beside its full footprint, so a bend never passes through its corners.
		const clearances = found.map(({ q, el, at }) => {
			const side = q.kind === 'side';
			const dir = side ? (at.x > pathX(at.y) ? 1 : -1) : (q.side === 'left' ? -1 : 1);
			const nearEdge = side ? at.x - dir * el.offsetWidth / 2 : at.x + dir * px * 28;
			return {
				top: at.y - el.offsetHeight / 2 - px * 2,
				bottom: at.y + el.offsetHeight / 2 + px * 2,
				limit: nearEdge - dir * px * 25, dir,
			};
		});
		const borders = clearances.flatMap(({ top, bottom }) =>
			[top, bottom].filter(y => y > endY && y < startY).map(y => ({ x: pathX(y), y }))
		);
		for (const point of [...pts, ...borders]) {
			for (const area of clearances) {
				if (point.y < area.top || point.y > area.bottom) continue;
				point.x = area.dir > 0 ? Math.min(point.x, area.limit) : Math.max(point.x, area.limit);
			}
		}
		pts.push(...borders);
		pts.sort((a, b) => b.y - a.y);

		stops = found.map(({ q, el, at }) => {
			const isSide = q.kind === 'side';
			const dir = isSide ? (at.x > pathX(at.y) ? 1 : -1) : (q.side === 'left' ? -1 : 1);
			const center = isSide ? at.x : at.x + dir * (px * 28 + el.offsetWidth / 2);
			// Set the actual top-left corner on a pixel boundary. The original
			// percentage coordinates on the button still work before hydration.
			const left = snap(center - el.offsetWidth / 2);
			const stageTop = el.parentElement!.offsetTop;
			const top = snap(at.y - stageTop - el.offsetHeight / 2);
			el.style.left = `${left}px`;
			el.style.bottom = 'auto';
			el.style.top = `${top}px`;
			el.style.transform = 'none';

			let stand = { x: at.x + dir * px * 10, y: at.y };
			if (isSide) stand = { x: center - dir * (el.offsetWidth / 2 + px * 9), y: at.y + el.offsetHeight / 2 - px * 2 };
			const anchor = q.action?.anchor;
			const scale = el.offsetWidth / sprite(q.landmark).w;
			if (anchor) {
				stand = { x: left + anchor.x * scale, y: stageTop + top + anchor.y * scale };
			}
			return { q, el, scale, x: at.x, y: at.y, stand };
		});
		stops.sort((a, b) => b.y - a.y);

		const dates = stops.map(stop => milestone(stop.q));
		const present = months(NOW);
		const first = dates[0];
		anchors = [{ t: months(first.length === 4 ? `${first}-01` : first) - 6, y: startY }];
		for (const [i, date] of dates.entries()) {
			let t: number;
			if (date.length === 4) {
				// A year-only stop has a place in the sequence, but no claimed month.
				// Use the middle of its possible interval for smooth interpolation.
				const nextDated = dates.slice(i + 1).find(next => next.length > 4);
				const earliest = Math.max(months(`${date}-01`), anchors[anchors.length - 1].t);
				const latest = Math.min(months(`${date}-12`), nextDated ? months(nextDated) : present);
				t = (earliest + latest) / 2;
			} else {
				t = months(date);
			}
			anchors.push({ t, y: stops[i].y });
		}
		anchors.push({ t: present, y: endY });

		campuses = stops.filter(stop => stop.q.kind === 'school' && stop.q.end).map(school => ({
			school, from: dateToY(months(school.q.start)), to: school.y,
		}));

		// Rooms with a wall along the top get a doorway where the trail passes through.
		stageEls.forEach((el) => {
			if (el.dataset.walled !== undefined) el.style.setProperty('--door', `${snap(pathX(el.offsetTop))}px`);
		});

		drawTrail();
		// Browser scroll offsets and the drawn feet each have their own pixel
		// rounding. A foot on a marker's pixel reads that exact milestone.
		calendarPins = [...stops.map(stop => stop.y), ...lanes.map(lane => lane.toY), endY];
		placeScenery();
	}

	function drawTrail() {
		const H = world.offsetHeight;
		trail.setAttribute('width', String(W));
		trail.setAttribute('height', String(H));
		trail.setAttribute('viewBox', `0 0 ${W} ${H}`);

		// A staircase of pixel-sized steps, so the trail reads as pixel art.
		const step = px * 3;
		const stair = (from: number, to: number, off: number) => {
			let d = `M${snap(pathX(from) + off)} ${Math.round(from)}`;
			for (let y = from - step; y > to; y -= step) d += `V${Math.round(y)}H${snap(pathX(y) + off)}`;
			return d + `V${Math.round(to)}`;
		};
		paintTrail(trailSurfaces, zones, startY, endY, px, pathX, stair);
		for (const campus of campuses) {
			paintCampusTrail(trailSurfaces, campus.school.q.id, campus.from, campus.to, px, stair);
		}
		const bedHalf = px * 11;

		// One coloured lane per gig, running beside the trail from its start to its end.
		trailLanes.textContent = '';
		lanes = [];
		const pitch = px * 4;
		const slots = { left: [] as number[], right: [] as number[] };
		const add = (tag: string, cls: string, attrs: Record<string, string>) => {
			const el = document.createElementNS(SVG, tag);
			el.setAttribute('class', cls);
			for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
			trailLanes.appendChild(el);
			return el;
		};
		for (const s of stops) {
			const q = s.q;
			if (!q.end || q.kind === 'school') continue;
			const y0 = s.y;
			const y1 = q.end === NOW ? endY : Math.min(y0, dateToY(months(q.end)));
			lanes.push({ q, fromY: y0, toY: y1 });
			// Start the lane on the same side as its doorway so the branch
			// joins the bundle without cutting across Slade's walking route.
			const dir = q.kind === 'side' ? (s.x > pathX(y0) ? 1 : -1) : (q.side === 'left' ? -1 : 1);
			const ends = dir === -1 ? slots.left : slots.right;
			let slot = ends.findIndex((end) => end > y0 + px * 4);
			if (slot === -1) slot = ends.length;
			ends[slot] = y1;
			const off = dir * (bedHalf + px * 3 + slot * pitch);
			const laneX = snap(pathX(y0) + off);
			const width = px * (q.kind === 'main' ? 2 : 1.5);

			// The spur that ties the lane to its stop: dotted out to a side quest, solid for a main one.
			const from = q.kind === 'side' ? snap(s.x - dir * s.el.offsetWidth / 2) : snap(s.x + dir * px * 28);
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

	function placeScenery() {
		for (const old of propsLayer.querySelectorAll('.is-strip')) animatedSprites.unobserve(old);
		propsLayer.replaceChildren();

		// Reserve landmarks, markers and authored text before placing furnishings.
		const blocks = [...world.querySelectorAll<HTMLElement>('.quest, .quest__marker, [data-block], .summit .links')].map(boundsOf);
		const outsideRoute = (box: Bounds) => {
			// Check the bends inside the object's footprint, too.
			const path = [pathX(box.t), pathX(box.b), ...pts.filter(p => p.y > box.t && p.y < box.b).map(p => p.x)];
			return box.r <= Math.min(...path) - px * 25 || box.l >= Math.max(...path) + px * 25;
		};
		const free = (box: Bounds) => outsideRoute(box) && !blocks.some(other => overlaps(box, other, px * 3));
		function furnitureSpace(stage: HTMLElement, preferred: P, w: number, h: number) {
			const margin = px * 3;
			const left = clamp(preferred.x - w / 2, margin, W - w - margin);
			const top = clamp(preferred.y - h / 2, stage.offsetTop + px * 18, stage.offsetTop + stage.offsetHeight - h - margin);
			let nearest: Bounds | undefined;
			let bestDistance = Infinity;
			// Start at the art-directed point. Search symmetrically up and down,
			// including both room edges so large furniture can fit on phones.
			const xs = [left, margin, W - w - margin];
			for (let x = margin; x + w <= W - margin; x += px * 8) xs.push(x);
			for (let n = 0; n < stage.offsetHeight / (px * 5); n++) {
				const dy = Math.ceil(n / 2) * (n % 2 ? 1 : -1) * px * 10;
				if (dy * dy > bestDistance) break;
				const y = snap(top + dy);
				if (y < stage.offsetTop + px * 16 || y + h > stage.offsetTop + stage.offsetHeight) continue;
				for (const candidate of xs) {
					const x = snap(candidate);
					const distance = (x - left) ** 2 + dy ** 2;
					if (distance >= bestDistance) continue;
					const box = { l: x, r: x + w, t: y, b: y + h };
					if (free(box)) {
						bestDistance = distance;
						nearest = box;
					}
				}
			}
			return nearest;
		}

		for (const stage of stageEls.values()) {
			for (const el of stage.querySelectorAll<HTMLElement>('.decor')) {
				if (el.hasAttribute('data-fixed')) {
					blocks.push(boundsOf(el));
					continue;
				}
				const preferred = toWorld(stage, {
					x: Number(el.style.getPropertyValue('--x')),
					y: Number(el.style.getPropertyValue('--y')),
				});
				const art = sprite(el.dataset.sprite!, el.dataset.variant);
				if (stage.dataset.stage === 'summit' && el.dataset.sprite === 'flag') {
					preferred.y = endY - art.h * px / 2;
				}
				let room: Bounds | undefined;
				let scale = px;
				while (scale >= 1) {
					room = furnitureSpace(stage, preferred, art.w * scale, art.h * scale);
					if (room) break;
					scale--;
				}
				if (!room) {
					el.style.visibility = 'hidden';
					continue;
				}
				el.style.visibility = '';
				el.style.setProperty('--fit', String(scale / px));
				el.style.left = `${room.l}px`;
				el.style.top = `${room.t - stage.offsetTop}px`;
				el.style.bottom = 'auto';
				el.style.transform = 'none';
				blocks.push(room);
			}
		}
		const nodes: { el: HTMLElement; foot: number }[] = [];

		for (const stage of stages) {
			const el = stageEls.get(stage.id);
			if (!el) continue;
			const top = el.offsetTop;
			const h = el.offsetHeight;
			const rand = rng(stage.id + 'scatter');
			const density = clamp((W * h) / (px * px * 195 * 400), 0.4, 10);
			for (const [id, perScreen] of Object.entries(stage.scatter)) {
				const count = Math.round(perScreen * density);
				for (let i = 0; i < count; i++) {
					const s = sprite(id);
					const sw = s.w * px;
					const sh = s.h * px;
					for (let tries = 0; tries < 16; tries++) {
						const x = snap(rand() * (W - sw));
						const y = snap(top + px * 20 + rand() * (h - sh - px * 28));
						const box = { l: x, r: x + sw, t: y, b: y + sh };
						if (!free(box)) continue;
						blocks.push(box);
						const node = document.createElement('i');
						node.className = 'prop sprite';
						node.dataset.sprite = id;
						applySprite(node);
						node.style.left = `${Math.round(x)}px`;
						node.style.top = `${Math.round(y)}px`;
						node.style.animationDelay = `${(rand() * -8).toFixed(2)}s`;
						nodes.push({ el: node, foot: y + sh });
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
	let trackY = 0;
	let ready = false;
	let facing: keyof typeof FACING = 'down';
	let gait = 0;
	let lastMoveAt = -Infinity;
	let prevTime = performance.now();
	let currentZone = '';
	let worn = '';
	let frameCol = -1;
	let frameRow = -1;
	let animationFrame = 0;
	let idleTimer = 0;

	interface Visit {
		stop: Stop;
		phase: 'going' | 'waiting' | 'acting' | 'there' | 'returning';
		leg: 'rejoin' | 'trail' | 'branch';
		actionSeconds: number;
		scroll0: number;
		speed: number;
	}
	let detour: Visit | null = null;
	const stageById = new Map(stages.map(stage => [stage.id, stage]));
	const zoneAt = (y: number) => zones.find(z => y >= z.top && y < z.bottom) ?? zones[zones.length - 1];
	function campusAt(y: number) {
		return campuses.find(campus => y <= campus.from + .5 && y >= campus.to - .5);
	}

	function updateAcademicHud(y: number) {
		const campus = campusAt(y);
		const label = campus?.school.q.short ?? '';
		if (hudSchool && hudSchool.textContent !== label) hudSchool.textContent = label;
	}

	const worldOutfit = (y: number) => {
		const zone = zoneAt(y);
		const stage = stageById.get(zone.id)!;
		const graduation = campuses.find(({ school }) => school.el.parentElement?.dataset.stage === zone.id);
		if (graduation && y <= graduation.to + px / 2) {
			// Only the commencement side of the pin uses graduation dress.
			if (zone.id === 'ucla') return 'ucla-grad';
			if (zone.id === 'highschool' && graduation.to - y < px * 32) return 'highschool';
		}

		const campus = campusAt(y);
		if (campus?.school.q.id === 'ucla') {
			// The campus spans several jobs. Wear each job's work clothes at its
			// opening, then return to the student outfit along the campus path.
			const atWork = stops.some(stop => stop.q.kind === 'main' && stop.el.parentElement?.dataset.stage === zone.id
				&& y <= stop.y && y >= stop.y - stop.el.offsetHeight / 2);
			if (!atWork) return 'ucla';
		}
		if (zone.id === 'highschool') return 'me';
		return stage.outfit;
	};
	const outfitAt = (stop: Stop) => stop.q.outfit ?? stageById.get(stop.el.parentElement!.dataset.stage!)!.outfit;
	const idleSheet = (id: string) => `/art/character/idle/${id}.png`;

	const images = new Map<string, Promise<boolean>>();
	function preload(src: string) {
		if (!images.has(src)) {
			const image = new Image();
			const ready = new Promise<boolean>(resolve => {
				image.onload = () => resolve(true);
				image.onerror = () => resolve(false);
				image.src = src;
				image.decode?.().then(() => resolve(true), () => {
					if (image.complete) resolve(image.naturalWidth > 0);
				});
			});
			images.set(src, ready);
			ready.then(ok => { if (!ok) images.delete(src); });
		}
		return images.get(src)!;
	}

	// Decode the next room's wardrobe and actions before the visitor arrives.
	const upcoming = new IntersectionObserver((entries, observer) => {
		for (const { target, isIntersecting } of entries) {
			if (!isIntersecting) continue;
			const stage = stageById.get((target as HTMLElement).dataset.stage!)!;
			const wardrobe = new Set([stage.outfit]);
			const zone = zoneAt((target as HTMLElement).offsetTop + (target as HTMLElement).offsetHeight / 2);
			if (campuses.some(era => era.school.q.id === 'ucla' && era.from >= zone.top && era.to <= zone.bottom)) wardrobe.add('ucla');
			for (const q of stage.quests) {
				if (q.outfit) wardrobe.add(q.outfit);
				if (q.action) preload(q.action.sheet);
				if (q.action?.scene) preload(q.action.scene);
			}
			for (const id of wardrobe) {
				preload(outfits[id].sheet!);
				preload(idleSheet(id));
			}
			observer.unobserve(target);
		}
	}, { rootMargin: '400px' });
	for (const el of stageEls.values()) upcoming.observe(el);

	player.style.setProperty('--fw', String(FRAME_W));
	player.style.setProperty('--fh', String(FRAME_H));
	player.style.setProperty('--cols', String(SHEET_COLS));
	player.style.setProperty('--rows', String(SHEET_ROWS));

	function wear(id: string, change = true) {
		if (id === worn) return;
		const first = !worn;
		worn = id;
		player.dataset.outfit = id;
		player.style.setProperty('--sheet', `url("${outfits[id].sheet}")`);
		player.style.setProperty('--idle-sheet', `url("${idleSheet(id)}")`);
		if (!first && change && !reduceMotion) {
			player.classList.remove('is-changing');
			void player.offsetWidth;
			player.classList.add('is-changing');
		}
	}

	player.addEventListener('animationend', (event) => {
		if (event.pseudoElement === '::after') player.classList.remove('is-changing');
	});

	function wake() {
		window.clearTimeout(idleTimer);
		if (!animationFrame) animationFrame = requestAnimationFrame(tick);
	}

	// While idle the sheet only changes for a breath or a blink. Sleep between
	// these beats so a motionless map does not need a continuous render loop.
	function idlePose(now: number) {
		if (reduceMotion) {
			player.style.setProperty('--idle-col', '0');
			return;
		}
		const beats = [[920, 0], [1780, 1], [2450, 0], [2535, 2], [3350, 0], [4230, 1], [4750, 0]];
		const time = now % 4750;
		const [next, col] = beats.find(([end]) => end > time)!;
		player.style.setProperty('--idle-col', String(col));
		idleTimer = window.setTimeout(wake, Math.ceil(next - time));
	}

	function renderHud(routeY: number) {
		const y = calendarPins.find(pin => Math.abs(pin - routeY) <= px / 2) ?? routeY;
		updateAcademicHud(y);
		if (hudZone) {
			const t = Math.floor(yToDate(y) + 1e-7);
			const stage = stageById.get(zoneAt(y).id)!;
			const yearOnly = stops.find(stop => milestone(stop.q).length === 4 && Math.abs(stop.y - y) <= stop.el.offsetHeight / 2);
			let label = `${MONTHS[t % 12]} ${Math.floor(t / 12)}`;
			if (yearOnly) label = milestone(yearOnly.q);
			else if (stage.kind === 'spawn') label = stage.era;
			else if (y <= endY + 0.5) label = 'Now';
			if (hudZone.textContent !== label) hudZone.textContent = label;
		}
		if (hudGigs) {
			// Two distinct stops can share a month. Follow the drawn start and
			// end of each lane so the active list changes at the right landmark.
			const active = lanes.filter(lane => y <= lane.fromY + 1e-6 && (y > lane.toY + 1e-6 || lane.q.end === NOW));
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
	}

	let performing: Stop | undefined;

	function endAction() {
		player.classList.remove('is-action', 'is-action-held', 'is-action-playing');
		if (!performing) return;
		const art = performing.el.querySelector<HTMLElement>('.quest__art')!;
		art.style.removeProperty('transform');
		art.style.removeProperty('transition');
		performing.el.classList.remove('is-performing');
		if (performing.q.action?.scene) {
			animatedSprites.unobserve(art);
			applySprite(art);
		}
		performing = undefined;
	}

	function actionPose(stop: Stop, sceneReady = true) {
		const action = stop.q.action;
		player.classList.remove('is-idle');
		wear(outfitAt(stop));
		if (!action) return;
		performing = stop;
		stop.el.classList.add('is-performing');
		const art = stop.el.querySelector<HTMLElement>('.quest__art')!;
		art.style.transition = 'none';
		art.style.transform = 'none';
		if (action.scene && sceneReady) {
			animatedSprites.unobserve(art);
			art.classList.remove('is-strip');
			art.style.backgroundImage = `url("${action.scene}")`;
			art.style.backgroundSize = '100% 100%';
		}
		player.style.setProperty('--act-sheet', `url("${action.sheet}")`);
		player.style.setProperty('--act-frames', String(action.frames));
		player.style.setProperty('--act-w', String(action.frameW ?? 48));
		player.style.setProperty('--act-time', `${action.frames / action.fps}s`);
		player.classList.add('is-action');
	}

	function arrive(visit: Visit) {
		visit.phase = 'waiting';
		wear(outfitAt(visit.stop));
		const action = visit.stop.q.action;
		const sheet = action ? preload(action.sheet) : Promise.resolve(false);
		const scene = action?.scene ? preload(action.scene) : Promise.resolve(false);
		Promise.all([sheet, scene]).then(([available, sceneReady]) => {
			// A second click or a scroll may have cancelled the visit during loading.
			if (detour !== visit || visit.phase !== 'waiting') return;
			if (available) {
				actionPose(visit.stop, sceneReady);
				player.style.setProperty('--act-col', '0');
				player.classList.add('is-action-playing');
			}
			visit.phase = 'acting';
			visit.actionSeconds = 0;
			wake();
		});
	}

	function leave() {
		if (!detour) return;
		if (detour.phase === 'there' || detour.phase === 'acting' || detour.phase === 'waiting') {
			gait = 0;
			prevTime = performance.now();
		}
		endAction();
		if (reduceMotion) {
			detour = null;
		} else {
			detour.phase = 'returning';
			detour.leg = 'branch';
			wear(worldOutfit(pos.y));
		}
		wake();
	}

	function walkTo(to: P, step: number) {
		const dx = to.x - pos.x, dy = to.y - pos.y;
		const distance = Math.hypot(dx, dy);
		if (distance <= step) {
			Object.assign(pos, to);
			return true;
		}
		pos.x += dx / distance * step;
		pos.y += dy / distance * step;
		return false;
	}

	function followTrail(toY: number, step: number) {
		const delta = toY - pos.y;
		pos.y += clamp(delta, -step, step);
		pos.x = pathX(pos.y);
		return Math.abs(delta) <= step;
	}

	/** The tiny side sets have their own perspective. Scale about the feet
	 * during the last part of the branch walk; the action art is already
	 * painted to match the chair, stage or car in the set. */
	function frameForScene() {
		const action = detour?.stop.q.action;
		const artScale = detour && action?.anchor ? detour.stop.scale / px : 1;
		const approach = artScale * (action?.approachScale ?? 1);
		let scale = 1;
		if (detour && approach !== 1) {
			const mark = detour.stop.stand;
			const depth = Math.max(px * 8, Math.abs(mark.x - pathX(mark.y)) * 0.8);
			const progress = clamp(1 - Math.hypot(mark.x - pos.x, mark.y - pos.y) / depth, 0, 1);
			const eased = progress * progress * (3 - 2 * progress);
			scale = Math.round(FRAME_H * (1 - (1 - approach) * eased)) / FRAME_H;
		}
		const bodyScale = performing ? artScale : scale;
		bodySprite.style.scale = bodyScale === 1 ? '' : String(bodyScale);
		shadow.style.scale = scale === 1 ? '' : String(scale);
	}

	function tick(now: number) {
		animationFrame = 0;
		const dt = clamp((now - prevTime) / 1000, 0, 0.05);
		prevTime = now;
		const vh = window.innerHeight;
		const sy = window.scrollY;
		const maxScroll = Math.max(1, root.scrollHeight - vh);
		const progress = 1 - clamp(sy / maxScroll, 0, 1);
		const targetY = startY + (endY - startY) * progress;

		if (!ready || reduceMotion) {
			trackY = targetY;
		} else {
			trackY += (targetY - trackY) * (1 - Math.exp(-dt * 12));
			// Stay visible during a fast flick, including when the summit or the
			// starting room intentionally places the destination near an edge.
			trackY = clamp(trackY, Math.min(targetY, sy + vh * 0.28), Math.max(targetY, sy + vh * 0.92));
			if (Math.abs(targetY - trackY) < 0.4) trackY = targetY;
		}
		const beforeX = pos.x, beforeY = pos.y;
		if (detour && detour.phase !== 'there' && detour.phase !== 'returning' && Math.abs(sy - detour.scroll0) > 8) {
			const { stand, scale } = detour.stop;
			if (stand.y < sy || stand.y - FRAME_H * scale > sy + vh) leave();
		}
		const onBranch = detour && detour.leg !== 'trail';
		if (detour) {
			const gateY = detour.stop.stand.y;
			const step = detour.speed * dt;
			// Finish the garage approach at the mechanic's step rate so his boots
			// meet the creeper at a walk, even when the trail visit began far away.
			const floorStep = detour.stop.q.id === 'car-flipping'
				? Math.min(step, px * STRIDE_PER_FRAME * MAX_WALK_FPS * dt) : step;
			if (detour.phase === 'going') {
				if (detour.leg === 'rejoin') {
					if (walkTo({ x: pathX(pos.y), y: pos.y }, floorStep)) detour.leg = 'trail';
				} else if (detour.leg === 'trail') {
					if (followTrail(gateY, step)) detour.leg = 'branch';
				} else if (walkTo(detour.stop.stand, floorStep)) arrive(detour);
			} else if (detour.phase === 'acting') {
				const action = performing?.q.action;
				// Count displayed time. A stalled frame or backgrounded browser must
				// not consume the entire performance and uncover only its card.
				if (!document.hidden) detour.actionSeconds += dt;
				const frame = action ? Math.floor(detour.actionSeconds * action.fps) : 0;
				if (action && frame < action.frames) {
					player.style.setProperty('--act-col', String(frame));
				} else {
					player.classList.remove('is-action-playing');
					detour.phase = 'there';
					openQuest(detour.stop.q.id);
				}
			} else if (detour.phase === 'returning') {
				const trailGap = Math.abs(trackY - pos.y);
				if (trailGap > vh || pos.y < sy || pos.y > sy + vh) {
					// A flick moved the entire work station out of view.
					pos.x = pathX(trackY);
					pos.y = trackY;
					detour = null;
				} else if (detour.leg === 'branch') {
					if (walkTo({ x: pathX(pos.y), y: pos.y }, floorStep)) detour.leg = 'trail';
				} else if (followTrail(trackY, Math.max(step * 1.3, trailGap * (1 - Math.exp(-dt * 8))))) detour = null;
			}
		} else {
			pos.x = pathX(trackY);
			pos.y = trackY;
		}
		player.style.transform = `translate3d(${snap(pos.x)}px, ${snap(pos.y)}px, 0)`;
		frameForScene();

		const atStop = detour && detour.phase !== 'going' && detour.phase !== 'returning';
		if (!atStop) wear(worldOutfit(pos.y));
		const dx = pos.x - beforeX, dy = pos.y - beforeY;
		const distance = Math.hypot(dx, dy);
		if (ready && !reduceMotion && distance > 0.18 && !atStop) {
			lastMoveAt = now;
			// Frame cadence follows distance, but a trackpad flick cannot skip
			// whole strides each display frame. Each step lands on a drawn foot.
			gait = (gait + Math.min(distance / (px * STRIDE_PER_FRAME), dt * MAX_WALK_FPS)) % SHEET_COLS;
			facing = (onBranch || detour?.leg === 'branch') && Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 'right' : 'left') : (dy < 0 ? 'up' : 'down');
		}
		const rest = now - lastMoveAt;
		const idle = !atStop && (reduceMotion || rest >= 360);
		let direction = facing;
		if (idle || reduceMotion) direction = 'down';
		else if (facing === 'up' && rest >= 240) direction = 'right';
		const col = reduceMotion || rest >= 120 || atStop ? 0 : Math.floor(gait);
		const row = FACING[direction];
		if (col !== frameCol || row !== frameRow) {
			frameCol = col;
			frameRow = row;
			player.dataset.facing = direction;
			player.style.setProperty('--col', String(col));
			player.style.setProperty('--row', String(row));
		}
		player.classList.toggle('is-idle', idle);
		const zone = zoneAt(trackY);
		if (currentZone !== zone.id) {
			currentZone = zone.id;
			root.dataset.stage = currentZone;
		}
		// The action's feet can sit far below the landmark's timeline position.
		// Keep a visit on the month at the branch, including for direct links.
		const hudY = detour && (atStop || detour.leg === 'branch') ? detour.stop.y : pos.y;
		renderHud(hudY);
		for (const stop of stops) {
			stop.el.classList.toggle('is-near', Math.abs(stop.y - trackY) < px * 60);
		}
		ready = true;
		const moving = detour?.phase === 'going' || detour?.phase === 'returning';
		if (moving || detour?.phase === 'acting' || trackY !== targetY || (!atStop && !idle)) wake();
		else if (idle) idlePose(now);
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
		if (performing?.q.action?.holdLast) player.classList.add('is-action-held');
		card.returnValue = '';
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

	/** Keep the entire performance between the phone's top bar and bottom HUD. */
	function frameStop(stop: Stop, force = false) {
		const vh = window.innerHeight;
		const feet = stop.stand.y - window.scrollY;
		const head = feet - FRAME_H * stop.scale;
		if (force || head < Math.min(72, vh * .15) || feet > vh * .82) {
			window.scrollTo(0, clamp(stop.stand.y - vh * .65, 0, root.scrollHeight - vh));
		}
	}

	/** A replay starts where the action happens, including a visitor-requested replay with motion off. */
	function visit(id: string, replay = false) {
		const stop = stops.find((s) => s.q.id === id);
		if (!stop) return;
		if (!replay && detour?.stop.q.id === id && detour.phase !== 'returning') return;
		endAction();
		frameStop(stop);
		const rejoin = Math.abs(pos.x - pathX(pos.y));
		const dist = rejoin + Math.abs(stop.stand.y - pos.y) + Math.abs(stop.stand.x - pathX(stop.stand.y));
		detour = {
			stop, phase: reduceMotion ? 'there' : 'going', leg: rejoin > px ? 'rejoin' : 'trail',
			actionSeconds: 0, scroll0: window.scrollY, speed: Math.max(px * 120, dist / 0.95),
		};
		if (replay) {
			Object.assign(pos, stop.stand);
			arrive(detour);
		} else if (reduceMotion) {
			Object.assign(pos, stop.stand);
			actionPose(stop);
			openQuest(id);
		}
		wake();
	}

	world.addEventListener('click', (e) => {
		const btn = (e.target as HTMLElement).closest<HTMLElement>('.quest');
		if (btn) visit(btn.dataset.quest!);
	});

	document.querySelectorAll<HTMLDialogElement>('dialog.card').forEach((card) => {
		card.querySelector('[data-replay-quest]')?.addEventListener('click', () => card.close('replay'));
		card.addEventListener('close', () => {
			if (card.returnValue === 'replay') {
				visit(card.id.slice(5), true);
				return;
			}
			if (location.hash === `#${card.id.replace('card-', '')}`) {
				history.replaceState(null, '', location.pathname + location.search);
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

	// A shared quest link starts beside its landmark and shows the same performance as a tap.
	const linked = stops.find((s) => `#${s.q.id}` === location.hash);
	if (linked) {
		frameStop(linked, true);
		pos.x = pathX(linked.stand.y);
		pos.y = linked.stand.y;
		linked.el.focus({ preventScroll: true });
		visit(linked.q.id);
	}

	let lastW = W;
	let lastH = world.offsetHeight;
	new ResizeObserver(() => {
		if (world.clientWidth === lastW && world.offsetHeight === lastH) return;
		lastW = world.clientWidth;
		lastH = world.offsetHeight;
		layout();
		if (detour) {
			const id = detour.stop.q.id;
			detour.stop = stops.find(stop => stop.q.id === id)!;
			if (detour.phase !== 'going' && detour.phase !== 'returning') Object.assign(pos, detour.stop.stand);
		}
		wake();
	}).observe(world);

	window.addEventListener('scroll', wake, { passive: true });
	window.addEventListener('resize', wake);
	window.addEventListener('slade:motionchange', () => {
		reduceMotion = prefersReducedMotion();
		if (reduceMotion && detour && detour.phase !== 'there') {
			if (detour.phase === 'returning') detour = null;
			else {
				detour.phase = 'there';
				Object.assign(pos, detour.stop.stand);
				actionPose(detour.stop);
				openQuest(detour.stop.q.id);
			}
		}
		wake();
	});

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
	document.fonts?.ready.then(placeScenery);
	wake();
}

if (world) start(world);
