/**
 * Placeholder pixel art, drawn in code so the world works before real art exists.
 *
 * Every sprite here is a stand-in. To swap one for real art, add an entry to
 * ART_FILES below pointing at a PNG in /public; the engine does the rest.
 */
import type { Outfit, Theme } from '../data/journey';

export interface Sprite {
	/** Size in art pixels (one art pixel = --px CSS pixels on screen). */
	w: number;
	h: number;
	url: string;
	/** Animated sprites: the image is a horizontal strip of this many frames, each `w` wide. */
	frames?: number;
	/** Frames per second for a strip. Default 6. */
	fps?: number;
}

/**
 * Real art overrides: sprite id -> { url, w, h } in art pixels, plus { frames, fps }
 * for an animated strip (w is then the width of one frame). Empty for now.
 * design-handoff/06-how-art-plugs-in.md lists the ids and shows examples.
 */
export const ART_FILES: Record<string, Sprite> = {};

const INK = '#1a1626';
type Palette = Record<string, string>;
type Rect = [color: string, x: number, y: number, w: number, h: number];

function makeCanvas(w: number, h: number) {
	const c = document.createElement('canvas');
	c.width = w;
	c.height = h;
	const ctx = c.getContext('2d')!;
	ctx.imageSmoothingEnabled = false;
	return { c, ctx };
}

function rgb(hex: string): [number, number, number] {
	const n = parseInt(hex.slice(1), 16);
	return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}

/** Adds a 1px dark outline around everything already drawn. */
function outline(ctx: CanvasRenderingContext2D, w: number, h: number, color = INK) {
	const img = ctx.getImageData(0, 0, w, h);
	const d = img.data;
	const src = new Uint8ClampedArray(d);
	const [r, g, b] = rgb(color);
	const solid = (x: number, y: number) => x >= 0 && y >= 0 && x < w && y < h && src[(y * w + x) * 4 + 3] > 0;
	for (let y = 0; y < h; y++) {
		for (let x = 0; x < w; x++) {
			if (solid(x, y)) continue;
			if (solid(x - 1, y) || solid(x + 1, y) || solid(x, y - 1) || solid(x, y + 1)) {
				const i = (y * w + x) * 4;
				d[i] = r;
				d[i + 1] = g;
				d[i + 2] = b;
				d[i + 3] = 255;
			}
		}
	}
	ctx.putImageData(img, 0, 0);
}

function fromRows(rows: string[], pal: Palette, withOutline = true): Sprite {
	const cols = Math.max(...rows.map((r) => r.length));
	const w = cols + 2;
	const h = rows.length + 2;
	const { c, ctx } = makeCanvas(w, h);
	rows.forEach((row, y) => {
		for (let x = 0; x < row.length; x++) {
			const color = pal[row[x]];
			if (!color) continue;
			ctx.fillStyle = color;
			ctx.fillRect(x + 1, y + 1, 1, 1);
		}
	});
	if (withOutline) outline(ctx, w, h);
	return { w, h, url: c.toDataURL() };
}

function fromRects(cols: number, rowsN: number, rects: Rect[], withOutline = true): Sprite {
	const w = cols + 2;
	const h = rowsN + 2;
	const { c, ctx } = makeCanvas(w, h);
	for (const [color, x, y, rw, rh] of rects) {
		ctx.fillStyle = color;
		ctx.fillRect(x + 1, y + 1, rw, rh);
	}
	if (withOutline) outline(ctx, w, h);
	return { w, h, url: c.toDataURL() };
}

/** An animated stand-in: the same canvas size drawn once per frame, side by side. */
function fromFrames(cols: number, rowsN: number, frames: Rect[][], fps = 6): Sprite {
	const w = cols + 2;
	const h = rowsN + 2;
	const { c, ctx } = makeCanvas(w * frames.length, h);
	frames.forEach((rects, i) => {
		for (const [color, x, y, rw, rh] of rects) {
			ctx.fillStyle = color;
			ctx.fillRect(i * w + x + 1, y + 1, rw, rh);
		}
	});
	outline(ctx, w * frames.length, h);
	return { w, h, url: c.toDataURL(), frames: frames.length, fps };
}

/* ---------- scenery ---------- */

const LEAF: Palette = { G: '#2f7d3b', g: '#4ea855', d: '#215c2c', T: '#6b4a2b', t: '#4f3620' };

const builders: Record<string, (variant?: string) => Sprite> = {
	tree: () =>
		fromRows(
			[
				'......GGGG......',
				'....GGGGGGGG....',
				'...GGGgGGGGGG...',
				'..GGGGGGGgGGGG..',
				'..GGgGGGGGGGGG..',
				'.GGGGGGGGGGGgGG.',
				'.GGGGGgGGGGGGGG.',
				'.GGGGGGGGGGGGGG.',
				'.dGGGGGGGGgGGGd.',
				'..dGGGGGGGGGGd..',
				'..ddGGGGGGGGdd..',
				'...dddGGGGddd...',
				'.....dddddd.....',
				'......TTTT......',
				'......TtTT......',
				'......TTTT......',
				'.....TTTTTT.....',
			],
			LEAF,
		),
	pine: () =>
		fromRows(
			[
				'......GG......',
				'.....GGGG.....',
				'.....GgGG.....',
				'....GGGGGG....',
				'...GGGgGGGG...',
				'....GGGGGG....',
				'...GGGGGGGG...',
				'..GGGGGgGGGG..',
				'...GGGGGGGG...',
				'..GGGGGGGGGG..',
				'.GGGgGGGGGGGG.',
				'..GGGGGGGGGG..',
				'.GGGGGGGGGGGG.',
				'GGGGGGGgGGGGGG',
				'.dddGGGGGGddd.',
				'......TT......',
				'......Tt......',
				'......TT......',
			],
			{ G: '#1f5d55', g: '#2f8576', d: '#16433d', T: '#4f3620', t: '#3a2716' },
		),
	bush: () =>
		fromRows(
			['..GGG.GG..', '.GGgGGGGG.', 'GGGGGGgGGG', 'GGGGGGGGGG', 'dGGGGGGGGd', '.ddGGGGdd.'],
			LEAF,
		),
	rock: () =>
		fromRows(
			['...RRRR...', '.RRrrRRR..', 'RRrRRRRRR.', 'RRRRRRRdRR', 'RRRRRRddRR', '.RddddddR.'],
			{ R: '#8d8a99', r: '#b5b2c2', d: '#65627a' },
		),
	flower: (variant) =>
		fromRows(['.P.', 'PYP', '.P.', '.S.'], {
			P: variant === 'b' ? '#ff9ecb' : '#fff3b0',
			Y: '#f6a13a',
			S: '#2f7d3b',
		}),
	cactus: () =>
		fromRows(
			[
				'...GG...',
				'...Gg...',
				'G..GG...',
				'G..GG..G',
				'G..Gg..G',
				'GGGGG..G',
				'...GGGGG',
				'...GG...',
				'...Gg...',
				'...GG...',
			],
			{ G: '#3f8f52', g: '#63b56f' },
		),
	cloud: () =>
		fromRows(
			[
				'......WWWWW...........',
				'....WWWWWWWWW..WWW....',
				'...WWWWWWWWWWWWWWWW...',
				'.WWWWWWWWWWWWWWWWWWW..',
				'WWWWWWWWWWWWWWWWWWWWW.',
				'WWWWWWWWWWWWWWWWWWWWWW',
				'.sWWWWWWWWWWWWWWWWWWs.',
				'..ssssWWWWWWWsssssss..',
				'......sssssss.........',
			],
			{ W: '#ffffff', s: '#cfe9fb' },
			false,
		),
	car: (variant) => {
		const body: Record<string, [string, string]> = {
			red: ['#d94f4f', '#a83a3a'],
			teal: ['#3aa6a0', '#2b7f7a'],
			yellow: ['#f2c14e', '#c99a2e'],
			orange: ['#f28c28', '#c46a14'],
			white: ['#e8e6df', '#b9b6ad'],
		};
		const [C, c] = body[variant ?? 'red'] ?? body.red;
		return fromRows(
			[
				'........CCCCCCCCCC........',
				'.......CWWWWCWWWWWC.......',
				'......CWWWWWCWWWWWWC......',
				'.....CCWWWWWCWWWWWWCC.....',
				'.CCCCCCCCCCCCCCCCCCCCCCCC.',
				'RCCCCCCCCCCCCCCCCCCCCCCCCY',
				'RccccccccccccccccccccccccY',
				'cccKKKKKKccccccccKKKKKKccc',
				'...KKkkKK........KKkkKK...',
				'....KKKK..........KKKK....',
			],
			{ C, c, W: '#bfe6f5', K: '#22202e', k: '#b5b2c2', Y: '#fff3b0', R: '#ff6b6b' },
		);
	},
	cone: () =>
		fromRows(['...O...', '...O...', '..OOO..', '..WWW..', '.OOOOO.', '.WWWWW.', 'OOOOOOO'], {
			O: '#f6893a',
			W: '#f4f1e8',
		}),
	garage: () =>
		fromRects(40, 30, [
			['#ffcd75', 12, 0, 16, 6],
			['#1a1626', 15, 2, 2, 2],
			['#1a1626', 19, 2, 2, 2],
			['#1a1626', 23, 2, 2, 2],
			['#8a3b32', 0, 5, 40, 8],
			['#a6483c', 0, 5, 40, 2],
			['#d8d2c4', 2, 13, 36, 17],
			['#bdb6a6', 2, 27, 36, 3],
			['#4f5b6b', 5, 16, 21, 14],
			['#3d4756', 5, 19, 21, 1],
			['#3d4756', 5, 23, 21, 1],
			['#3d4756', 5, 27, 21, 1],
			['#2a2742', 28, 16, 8, 8],
			['#8fd3ff', 29, 17, 6, 6],
			['#d7f0ff', 29, 17, 2, 2],
		]),
	auction: () => {
		const rects: Rect[] = [];
		// chequered banner
		for (let x = 0; x < 12; x++) {
			for (let y = 0; y < 2; y++) {
				rects.push([(x + y) % 2 ? '#1a1626' : '#f4f1e8', 7 + x * 2, y * 2, 2, 2]);
			}
		}
		// striped canopy
		for (let i = 0; i < 9; i++) {
			rects.push([i % 2 ? '#f4f1e8' : '#d94f4f', 1 + i * 4, 6, 4, 8]);
			rects.push([i % 2 ? '#d8d2c4' : '#a83a3a', 1 + i * 4 + 1, 14, 2, 2]);
		}
		rects.push(['#6b4a2b', 3, 14, 2, 14], ['#6b4a2b', 33, 14, 2, 14]);
		// auctioneer's podium
		rects.push(['#8a5a2b', 15, 19, 8, 9], ['#a8763e', 14, 18, 10, 2]);
		return fromRects(38, 28, rects);
	},
	mystery: () =>
		fromRects(18, 18, [
			['#ffcd75', 0, 0, 18, 18],
			['#ffe2a8', 0, 0, 18, 2],
			['#ffe2a8', 0, 0, 2, 18],
			['#e09f3e', 0, 16, 18, 2],
			['#e09f3e', 16, 0, 2, 18],
			['#1a1626', 6, 3, 6, 2],
			['#1a1626', 10, 5, 2, 3],
			['#1a1626', 8, 8, 4, 2],
			['#1a1626', 8, 10, 2, 1],
			['#1a1626', 8, 13, 2, 2],
		]),
	flag: () =>
		fromRects(16, 28, [
			['#d8d2c4', 2, 0, 2, 27],
			['#ef5d5d', 4, 1, 11, 8],
			['#c94444', 4, 7, 11, 2],
			['#ffcd75', 7, 3, 4, 3],
			['#65627a', 0, 26, 6, 2],
		]),
	sign: () =>
		fromRects(16, 18, [
			['#6b4a2b', 7, 9, 2, 9],
			['#c8935a', 0, 0, 16, 10],
			['#a8763e', 0, 8, 16, 2],
			['#1a1626', 7, 2, 2, 6],
			['#1a1626', 6, 3, 4, 1],
			['#1a1626', 5, 4, 6, 1],
		]),

	/* ----- indoor props ----- */
	box: (variant) => {
		if (variant === 'red')
			return fromRects(10, 9, [
				['#d9302c', 0, 0, 10, 9],
				['#b3231f', 0, 7, 10, 2],
				['#f4f1e8', 2, 3, 6, 2],
			]);
		if (variant === 'pool')
			return fromRects(16, 11, [
				['#2f8fd0', 0, 0, 16, 11],
				['#2474ad', 0, 9, 16, 2],
				['#f4f1e8', 2, 2, 12, 6],
				['#73c7ee', 3, 3, 10, 4],
			]);
		return fromRects(10, 9, [
			['#c8935a', 0, 1, 10, 8],
			['#d9a871', 0, 0, 10, 2],
			['#a8763e', 0, 7, 10, 2],
			['#e6c98a', 4, 0, 2, 9],
		]);
	},
	shelf: () =>
		fromRects(16, 22, [
			['#6b4a2b', 0, 0, 2, 22],
			['#6b4a2b', 14, 0, 2, 22],
			['#8a5a2b', 0, 6, 16, 2],
			['#8a5a2b', 0, 13, 16, 2],
			['#8a5a2b', 0, 20, 16, 2],
			['#d9302c', 3, 2, 4, 4],
			['#f6a13a', 9, 3, 4, 3],
			['#3aa6a0', 3, 9, 5, 4],
			['#f4f1e8', 10, 10, 3, 3],
			['#c8935a', 3, 16, 4, 4],
			['#8d6fd1', 9, 16, 4, 4],
		]),
	plant: () =>
		fromRects(8, 12, [
			['#2f7d3b', 1, 2, 6, 6],
			['#4ea855', 2, 1, 2, 3],
			['#4ea855', 5, 3, 2, 2],
			['#2f7d3b', 3, 0, 2, 2],
			['#b5651d', 2, 8, 4, 4],
			['#8a4a12', 2, 11, 4, 1],
		]),
	chair: () =>
		fromRects(8, 10, [
			['#2a2742', 1, 0, 6, 5],
			['#3d3a5c', 0, 5, 8, 3],
			['#1a1626', 1, 8, 1, 2],
			['#1a1626', 6, 8, 1, 2],
		]),
	desk: () =>
		fromRects(16, 10, [
			['#22202e', 5, 0, 6, 3],
			['#73eff7', 6, 0, 4, 2],
			['#a8763e', 0, 3, 16, 3],
			['#6b4a2b', 1, 6, 2, 4],
			['#6b4a2b', 13, 6, 2, 4],
		]),
	books: () =>
		fromRects(8, 8, [
			['#f2c14e', 0, 0, 6, 2],
			['#3aa6a0', 1, 2, 7, 3],
			['#d94f4f', 0, 5, 8, 3],
			['#f4f1e8', 6, 6, 2, 1],
		]),
	pallet: () =>
		fromRects(14, 8, [
			['#c8935a', 1, 0, 5, 5],
			['#c8935a', 7, 1, 6, 4],
			['#a8763e', 1, 4, 5, 1],
			['#8a5a2b', 0, 5, 14, 1],
			['#6b4a2b', 0, 6, 2, 2],
			['#6b4a2b', 6, 6, 2, 2],
			['#6b4a2b', 12, 6, 2, 2],
		]),
	screen: () =>
		fromRects(10, 7, [
			['#0f1730', 0, 0, 10, 7],
			['#22d3ee', 1, 1, 8, 1],
			['#3b82f6', 1, 3, 3, 3],
			['#a78bfa', 5, 3, 4, 3],
		]),
	truck: () =>
		fromRects(30, 14, [
			['#f4f1e8', 0, 0, 19, 11],
			['#d8d2c4', 0, 9, 19, 2],
			['#f6a13a', 2, 4, 14, 2],
			['#3b82f6', 19, 3, 9, 8],
			['#bfe6f5', 22, 4, 5, 3],
			['#22202e', 3, 10, 5, 4],
			['#22202e', 20, 10, 5, 4],
		]),
	bear: () =>
		fromRects(14, 14, [
			['#8a5a2b', 1, 3, 12, 6],
			['#8a5a2b', 9, 0, 5, 5],
			['#6b4a2b', 12, 0, 2, 1],
			['#6b4a2b', 1, 9, 3, 3],
			['#6b4a2b', 9, 9, 3, 3],
			['#b5b2c2', 0, 12, 14, 2],
		]),

	/* ----- landmarks: one per stop ----- */
	stockroom: () =>
		fromRects(36, 28, [
			['#5c5f70', 0, 0, 36, 28],
			['#3a3d4c', 0, 9, 36, 1],
			['#3a3d4c', 0, 18, 36, 1],
			['#3a3d4c', 0, 27, 36, 1],
			['#d9302c', 2, 4, 7, 5],
			['#f4f1e8', 3, 6, 5, 1],
			['#f6a13a', 11, 3, 6, 6],
			['#1a1626', 12, 5, 4, 1],
			['#d9302c', 19, 2, 7, 3],
			['#f4f1e8', 20, 3, 5, 1],
			['#f6a13a', 19, 5, 7, 4],
			['#2f8fd0', 28, 2, 7, 7],
			['#bfe6f5', 29, 4, 5, 3],
			['#f2c14e', 2, 12, 4, 6],
			['#3b82f6', 7, 13, 4, 5],
			['#d94f4f', 12, 12, 4, 6],
			['#22202e', 19, 11, 8, 7],
			['#73eff7', 20, 12, 6, 4],
			['#c8935a', 29, 12, 6, 6],
			['#c8935a', 2, 20, 9, 7],
			['#e6c98a', 6, 20, 1, 7],
			['#c8935a', 13, 21, 8, 6],
			['#f4f1e8', 23, 20, 5, 7],
			['#d9302c', 23, 22, 5, 2],
			['#8d6fd1', 30, 21, 5, 6],
		]),
	concrete: () =>
		fromRects(24, 18, [
			['#b5b2c2', 0, 12, 24, 6],
			['#8d8a99', 0, 16, 24, 2],
			['#65627a', 5, 13, 1, 3],
			['#65627a', 6, 14, 3, 1],
			['#8d8a99', 15, 10, 4, 2],
			['#8d8a99', 18, 9, 3, 2],
			['#3f8f52', 2, 5, 9, 4],
			['#6b4a2b', 10, 6, 5, 1],
			['#22202e', 2, 9, 3, 3],
			['#22202e', 18, 1, 5, 1],
			['#f2c14e', 19, 2, 3, 6],
			['#65627a', 20, 8, 1, 2],
		]),
	monitors: () => {
		const desk: Rect[] = [
			['#22202e', 0, 7, 7, 7],
			['#22202e', 8, 6, 8, 8],
			['#22202e', 17, 7, 7, 7],
			['#0f3d2e', 1, 8, 5, 5],
			['#0f3d2e', 9, 7, 6, 6],
			['#0f3d2e', 18, 8, 5, 5],
			['#7ddc7a', 2, 11, 1, 1],
			['#7ddc7a', 3, 10, 1, 1],
			['#7ddc7a', 4, 9, 1, 1],
			['#7ddc7a', 10, 11, 2, 1],
			['#7ddc7a', 12, 9, 2, 2],
			['#ef5d5d', 19, 9, 1, 3],
			['#7ddc7a', 21, 9, 1, 2],
			['#65627a', 3, 14, 1, 2],
			['#65627a', 11, 14, 2, 2],
			['#65627a', 20, 14, 1, 2],
			['#8a5a2b', 0, 16, 24, 3],
			['#6b4a2b', 1, 19, 2, 3],
			['#6b4a2b', 21, 19, 2, 3],
		];
		// A coin pops out of each screen in turn and rises.
		const coin = (x: number, y: number): Rect[] => [
			['#ffcd75', x, y, 3, 3],
			['#e09f3e', x + 1, y + 1, 1, 1],
		];
		return fromFrames(24, 22, [
			[...desk, ...coin(2, 4), ...coin(19, 0)],
			[...desk, ...coin(2, 1), ...coin(10, 3)],
			[...desk, ...coin(10, 0), ...coin(19, 4)],
			[...desk, ...coin(2, 4), ...coin(19, 2)],
		]);
	},
	treelot: () =>
		fromRects(24, 20, [
			['#22202e', 0, 1, 24, 1],
			['#ffcd75', 2, 2, 1, 1],
			['#ef5d5d', 7, 2, 1, 1],
			['#73eff7', 12, 2, 1, 1],
			['#ffcd75', 17, 2, 1, 1],
			['#ef5d5d', 22, 2, 1, 1],
			['#1f5d55', 5, 4, 2, 2],
			['#1f5d55', 4, 6, 4, 3],
			['#1f5d55', 3, 9, 6, 3],
			['#1f5d55', 2, 12, 8, 4],
			['#4f3620', 5, 16, 2, 3],
			['#2f8576', 16, 6, 2, 2],
			['#2f8576', 15, 8, 4, 3],
			['#2f8576', 14, 11, 6, 3],
			['#2f8576', 13, 14, 8, 3],
			['#4f3620', 16, 17, 2, 2],
			['#6b4a2b', 3, 19, 6, 1],
			['#6b4a2b', 14, 19, 6, 1],
		]),
	school: () => schoolFront('#7b1e2b', '#e0b03a'),
	college: () => schoolFront('#c9c2b2', '#5c6b7a'),
	conference: () =>
		fromRects(36, 22, [
			['#2a2742', 7, 1, 5, 4],
			['#2a2742', 16, 1, 5, 4],
			['#2a2742', 25, 1, 5, 4],
			['#2a2742', 7, 17, 5, 4],
			['#2a2742', 16, 17, 5, 4],
			['#2a2742', 25, 17, 5, 4],
			['#8a5a2b', 4, 6, 28, 10],
			['#a8763e', 4, 6, 28, 2],
			['#6b4a2b', 4, 14, 28, 2],
			['#f4f1e8', 8, 9, 4, 3],
			['#f4f1e8', 17, 9, 4, 3],
			['#f4f1e8', 26, 9, 4, 3],
			['#22202e', 13, 10, 3, 1],
			['#d94f4f', 22, 10, 2, 2],
		]),
	lounge: () =>
		fromRects(22, 18, [
			['#8d6fd1', 2, 2, 5, 12],
			['#8d6fd1', 2, 10, 14, 5],
			['#6f55b0', 2, 14, 14, 1],
			['#8d6fd1', 16, 12, 5, 3],
			['#22202e', 3, 15, 1, 3],
			['#22202e', 14, 15, 1, 3],
			['#b5b2c2', 9, 5, 6, 4],
			['#73eff7', 10, 6, 4, 2],
			['#8d8a99', 8, 9, 8, 1],
		]),
	whiteboard: () =>
		fromRects(24, 20, [
			['#8d8a99', 2, 0, 20, 11],
			['#f4f1e8', 3, 1, 18, 9],
			['#3b82f6', 5, 3, 8, 1],
			['#3b82f6', 15, 3, 4, 1],
			['#ef5d5d', 5, 5, 5, 1],
			['#22202e', 12, 6, 6, 1],
			['#65627a', 4, 11, 1, 3],
			['#65627a', 19, 11, 1, 3],
			['#d94f4f', 6, 12, 4, 2],
			['#a8763e', 0, 14, 24, 3],
			['#6b4a2b', 2, 17, 2, 3],
			['#6b4a2b', 20, 17, 2, 3],
		]),
	filmset: () =>
		fromRects(26, 20, [
			['#d94f4f', 1, 1, 11, 3],
			['#f4f1e8', 0, 4, 13, 12],
			['#d8d2c4', 0, 4, 13, 2],
			['#2a2742', 4, 9, 5, 7],
			['#22202e', 18, 2, 3, 3],
			['#22202e', 21, 2, 3, 3],
			['#22202e', 17, 5, 7, 5],
			['#65627a', 24, 6, 2, 3],
			['#65627a', 20, 10, 1, 9],
			['#65627a', 18, 14, 1, 5],
			['#65627a', 22, 14, 1, 5],
			['#22202e', 13, 16, 4, 4],
			['#f4f1e8', 13, 16, 4, 1],
		]),
	concert: () =>
		fromRects(26, 20, [
			['#65627a', 0, 0, 26, 1],
			['#65627a', 1, 1, 1, 9],
			['#65627a', 24, 1, 1, 9],
			['#ef5d5d', 5, 1, 3, 2],
			['#73eff7', 11, 1, 3, 2],
			['#ffcd75', 17, 1, 3, 2],
			['#1a1626', 3, 5, 4, 5],
			['#1a1626', 19, 5, 4, 5],
			['#b5b2c2', 13, 5, 1, 5],
			['#22202e', 0, 10, 26, 6],
			['#3d3a5c', 0, 10, 26, 1],
			['#b5b2c2', 0, 17, 26, 1],
			['#b5b2c2', 2, 17, 1, 3],
			['#b5b2c2', 8, 17, 1, 3],
			['#b5b2c2', 14, 17, 1, 3],
			['#b5b2c2', 20, 17, 1, 3],
			['#b5b2c2', 25, 17, 1, 3],
		]),
	office: () =>
		fromRects(34, 24, [
			['#22202e', 3, 3, 13, 9],
			['#f4f1e8', 4, 4, 11, 7],
			['#2f9e6e', 4, 4, 11, 2],
			['#b5b2c2', 4, 7, 11, 1],
			['#b5b2c2', 4, 9, 11, 1],
			['#b5b2c2', 8, 6, 1, 5],
			['#b5b2c2', 12, 6, 1, 5],
			['#22202e', 18, 4, 12, 8],
			['#0f1730', 19, 5, 10, 6],
			['#7ddc7a', 20, 8, 2, 3],
			['#7ddc7a', 23, 6, 2, 5],
			['#7ddc7a', 26, 7, 2, 4],
			['#65627a', 9, 12, 2, 2],
			['#65627a', 23, 12, 2, 2],
			['#f4f1e8', 31, 12, 2, 2],
			['#a8763e', 0, 14, 34, 3],
			['#6b4a2b', 2, 17, 2, 7],
			['#6b4a2b', 30, 17, 2, 7],
			['#2a2742', 13, 18, 8, 6],
		]),
	royce: () =>
		fromRects(40, 30, [
			['#b5673f', 3, 0, 8, 30],
			['#b5673f', 29, 0, 8, 30],
			['#e6c9a0', 3, 0, 8, 2],
			['#e6c9a0', 29, 0, 8, 2],
			['#3a2a1a', 6, 5, 2, 5],
			['#3a2a1a', 32, 5, 2, 5],
			['#b5673f', 14, 6, 12, 4],
			['#e6c9a0', 14, 6, 12, 1],
			['#b5673f', 11, 10, 18, 20],
			['#e6c9a0', 18, 12, 4, 4],
			['#e6c9a0', 11, 17, 18, 1],
			['#3a2a1a', 14, 20, 3, 10],
			['#3a2a1a', 19, 20, 3, 10],
			['#3a2a1a', 24, 20, 3, 10],
		]),
	writingdesk: () =>
		fromRects(30, 22, [
			['#2f9e6e', 3, 3, 6, 3],
			['#65627a', 5, 6, 1, 6],
			['#d94f4f', 15, 7, 3, 3],
			['#f4f1e8', 10, 10, 9, 2],
			['#22202e', 20, 6, 8, 6],
			['#f4f1e8', 21, 7, 6, 3],
			['#6b4a2b', 0, 12, 30, 3],
			['#4f3620', 2, 15, 2, 7],
			['#4f3620', 26, 15, 2, 7],
			['#8a3b32', 10, 16, 10, 6],
		]),
	townhouse: () =>
		fromRects(36, 30, [
			['#8a3b32', 0, 3, 36, 6],
			['#a6483c', 0, 3, 36, 2],
			['#e6d5b8', 0, 8, 36, 22],
			['#c9b79a', 17, 8, 2, 22],
			['#bfe6f5', 4, 11, 8, 6],
			['#bfe6f5', 24, 11, 8, 6],
			['#3a506b', 5, 20, 6, 10],
			['#3a506b', 25, 20, 6, 10],
			['#c8935a', 13, 21, 4, 4],
			['#c8935a', 12, 25, 5, 5],
			['#c8935a', 19, 24, 5, 6],
		]),
	classroom: () =>
		fromRects(34, 24, [
			['#0f1730', 0, 0, 34, 20],
			['#3b82f6', 2, 2, 9, 7],
			['#a78bfa', 12, 2, 10, 7],
			['#34d399', 23, 2, 9, 7],
			['#f472b6', 2, 11, 9, 7],
			['#fbbf24', 12, 11, 10, 7],
			['#22d3ee', 23, 11, 9, 7],
			['#f4d7b8', 5, 4, 3, 3],
			['#f4d7b8', 16, 4, 3, 3],
			['#f4d7b8', 26, 4, 3, 3],
			['#f4d7b8', 5, 13, 3, 3],
			['#f4d7b8', 16, 13, 3, 3],
			['#f4d7b8', 26, 13, 3, 3],
			['#65627a', 15, 20, 4, 3],
			['#65627a', 10, 23, 14, 1],
		]),
	handoff: () =>
		fromRects(22, 14, [
			['#b5b2c2', 2, 3, 8, 5],
			['#73eff7', 3, 4, 6, 3],
			['#8d8a99', 1, 8, 10, 1],
			['#2f9e6e', 14, 4, 7, 2],
			['#2f9e6e', 13, 6, 7, 3],
			['#7ddc7a', 15, 7, 3, 1],
			['#8a5a2b', 0, 9, 22, 2],
			['#6b4a2b', 2, 11, 2, 3],
			['#6b4a2b', 18, 11, 2, 3],
		]),
	redacted: () =>
		fromRects(34, 32, [
			['#8d8a99', 0, 0, 34, 32],
			['#b5b2c2', 0, 0, 34, 2],
			['#bfe6f5', 4, 5, 6, 4],
			['#bfe6f5', 14, 5, 6, 4],
			['#bfe6f5', 24, 5, 6, 4],
			['#bfe6f5', 4, 12, 6, 4],
			['#bfe6f5', 14, 12, 6, 4],
			['#bfe6f5', 24, 12, 6, 4],
			['#bfe6f5', 4, 19, 6, 4],
			['#bfe6f5', 14, 19, 6, 4],
			['#bfe6f5', 24, 19, 6, 4],
			['#0d0c16', 2, 5, 30, 4],
			['#0d0c16', 12, 12, 20, 4],
			['#0d0c16', 2, 19, 22, 4],
			['#0d0c16', 14, 25, 6, 7],
		]),
};

function schoolFront(wall: string, trim: string): Sprite {
	return fromRects(40, 26, [
		[wall, 14, 0, 12, 6],
		[trim, 14, 0, 12, 1],
		[wall, 0, 6, 40, 20],
		[trim, 0, 5, 40, 2],
		['#f4f1e8', 16, 8, 8, 3],
		['#bfe6f5', 3, 10, 5, 5],
		['#bfe6f5', 10, 10, 5, 5],
		['#bfe6f5', 25, 10, 5, 5],
		['#bfe6f5', 32, 10, 5, 5],
		[trim, 16, 15, 8, 1],
		['#2a2742', 17, 16, 6, 10],
		['#d8d2c4', 14, 25, 12, 1],
	]);
}

/**
 * Stand-in sprites are drawn small and shown chunky: one stand-in pixel covers
 * this many art pixels, so they match the scale of the real character.
 */
const STANDIN = 3;
const cache = new Map<string, Sprite>();

export function sprite(id: string, variant?: string): Sprite {
	const key = `${id}:${variant ?? ''}`;
	let s = cache.get(key);
	if (!s) {
		const real = ART_FILES[key] ?? ART_FILES[id];
		if (real) s = real;
		else {
			const drawn = (builders[id] ?? builders.mystery)(variant);
			s = { ...drawn, w: drawn.w * STANDIN, h: drawn.h * STANDIN };
		}
		cache.set(key, s);
	}
	return s;
}

/* ---------- ground ---------- */

/** Small deterministic random generator so the world looks the same on every visit. */
export function rng(seed: string) {
	let h = 1779033703 ^ seed.length;
	for (let i = 0; i < seed.length; i++) {
		h = Math.imul(h ^ seed.charCodeAt(i), 3432918353);
		h = (h << 13) | (h >>> 19);
	}
	return () => {
		h = Math.imul(h ^ (h >>> 16), 2246822507);
		h = Math.imul(h ^ (h >>> 13), 3266489909);
		h ^= h >>> 16;
		return (h >>> 0) / 4294967296;
	};
}

export const TILE = 32;

export function groundTile(theme: Theme, seed: string): string {
	const { c, ctx } = makeCanvas(TILE, TILE);
	const rand = rng(seed);
	ctx.fillStyle = theme.ground;
	ctx.fillRect(0, 0, TILE, TILE);
	const dot = (color: string, n: number) => {
		ctx.fillStyle = color;
		for (let i = 0; i < n; i++) ctx.fillRect(Math.floor(rand() * TILE), Math.floor(rand() * TILE), 1, 1);
	};
	const line = (color: string, x: number, y: number, w: number, h: number) => {
		ctx.fillStyle = color;
		ctx.fillRect(x, y, w, h);
	};
	const pattern = theme.pattern ?? 'speck';
	if (pattern !== 'speck') {
		if (pattern === 'tiles' || pattern === 'grid') {
			const color = pattern === 'grid' ? theme.speck : theme.speck2;
			for (const at of [0, 16]) {
				line(color, 0, at, TILE, 1);
				line(color, at, 0, 1, TILE);
			}
			if (pattern === 'tiles') dot(theme.speck, 18);
		} else if (pattern === 'planks') {
			for (const y of [0, 8, 16, 24]) line(theme.speck2, 0, y, TILE, 1);
			[10, 26, 4, 20].forEach((x, i) => line(theme.speck2, x, i * 8, 1, 8));
			dot(theme.speck, 26);
		} else if (pattern === 'carpet') {
			for (let y = 0; y < TILE; y += 2) {
				for (let x = (y / 2) % 2 ? 2 : 0; x < TILE; x += 4) line((x + y) % 8 ? theme.speck : theme.speck2, x, y, 1, 1);
			}
		} else if (pattern === 'brick') {
			for (let row = 0; row < 4; row++) {
				line(theme.speck2, 0, row * 8, TILE, 1);
				for (let x = row % 2 ? 8 : 0; x < TILE; x += 16) line(theme.speck2, x, row * 8, 1, 8);
			}
			dot(theme.speck, 20);
		} else {
			// asphalt: dense grit, no tufts
			dot(theme.speck, 90);
			dot(theme.speck2, 70);
		}
		return c.toDataURL();
	}
	dot(theme.speck, 44);
	dot(theme.speck2, 30);
	ctx.fillStyle = theme.speck;
	for (let i = 0; i < 5; i++) {
		const x = Math.floor(rand() * (TILE - 3));
		const y = 1 + Math.floor(rand() * (TILE - 2));
		ctx.fillRect(x, y, 3, 1);
		ctx.fillRect(x + 1, y - 1, 1, 1);
	}
	return c.toDataURL();
}

export const EDGE_H = 6;

/** A jagged strip in the colour of the stage above, so stages blend in ragged pixel steps. */
export function edgeTile(colorAbove: string, seed: string): string {
	const { c, ctx } = makeCanvas(TILE, EDGE_H);
	const rand = rng(seed);
	ctx.fillStyle = colorAbove;
	for (let x = 0; x < TILE; x += 2) {
		ctx.fillRect(x, 0, 2, 1 + Math.floor(rand() * (EDGE_H - 1)));
	}
	return c.toDataURL();
}

/* ---------- character ---------- */

/** One frame of the character sheet, in art pixels. Real sheets must use the same grid. */
export const FRAME_W = 32;
export const FRAME_H = 64;
export const SHEET_COLS = 4; // walk cycle: stand, step, stand, other step
export const SHEET_ROWS = 4; // facing: down, left, right, up
export const FACING = { down: 0, left: 1, right: 2, up: 3 } as const;

/**
 * The base character: one front-facing pose (public/art/me.png, 25×63 art pixels).
 * Until real sheets exist, every outfit is this image recoloured, the walk is
 * the same pose with a bob and a lifted foot, and "up" hides the face.
 */
let base: ImageData | null = null;

export async function loadCharacter(url = '/art/me.png') {
	const img = new Image();
	img.src = url;
	await img.decode();
	const { ctx } = makeCanvas(img.naturalWidth, img.naturalHeight);
	ctx.drawImage(img, 0, 0);
	base = ctx.getImageData(0, 0, img.naturalWidth, img.naturalHeight);
}

// Rows of the base image, top to bottom.
const HEAD_END = 17;
const TOP_END = 39;
const LEGS_END = 56;
const LEG_SPLIT = 44; // where the walk cycle cuts the legs from the body

function dress(outfit: Outfit, back: boolean): HTMLCanvasElement {
	const src = base!;
	const W = src.width;
	const H = src.height;
	const { c, ctx } = makeCanvas(W, H);
	const out = new ImageData(new Uint8ClampedArray(src.data), W, H);
	const d = out.data;
	const look = outfit.look ?? {};
	const put = (x: number, y: number, r: number, g: number, b: number) => {
		const i = (y * W + x) * 4;
		d[i] = r;
		d[i + 1] = g;
		d[i + 2] = b;
		d[i + 3] = 255;
	};
	/** Keeps the shading of the original pixel while swapping its colour. */
	const tint = (x: number, y: number, hex: string, lum: number, baseLum: number) => {
		const f = Math.min(1.5, Math.max(0.42, lum / baseLum));
		const [r, g, b] = rgb(hex);
		put(x, y, r * f, g * f, b * f);
	};
	const flat = (x: number, y: number, hex: string, f = 1) => {
		const [r, g, b] = rgb(hex);
		put(x, y, r * f, g * f, b * f);
	};

	for (let y = 0; y < H; y++) {
		for (let x = 0; x < W; x++) {
			const i = (y * W + x) * 4;
			if (d[i + 3] === 0) continue;
			const r = d[i];
			const g = d[i + 1];
			const b = d[i + 2];
			const lum = (r * 3 + g * 6 + b) / 10;
			const skin = r > 190 && r - b > 60;
			const white = lum > 200;

			if (y <= HEAD_END) {
				if (back && y >= 9 && (skin || white || (x > 5 && x < 19))) flat(x, y, '#40301f', (x * 3 + y) % 5 ? 1 : 0.86);
				if (look.hat && y <= 7) tint(x, y, look.hat, lum, 40);
				if (look.shades && !back && (y === 13 || y === 14) && x >= 6 && x <= 18) flat(x, y, '#0d0d12');
				continue;
			}
			if (skin) continue; // hands and neck
			const cuff = (y === 40 || y === 41) && (x < 5 || x > 19);
			if (y <= TOP_END || cuff) {
				if (white) continue; // the T-shirt hem
				const arm = (x <= 5 || x >= 19) && y >= 23;
				if (look.stole && !back && [8, 9, 15, 16].includes(x) && y >= 19 && y <= 35) {
					flat(x, y, look.stole);
					continue;
				}
				let color = look.top;
				if (arm && look.sleeves) color = look.sleeves;
				if (!arm && look.vest && x >= 7 && x <= 17 && y >= 21 && y <= 37) color = look.vest;
				if (color) tint(x, y, color, lum, 32);
				continue;
			}
			if (y <= LEGS_END) {
				const color = look.gown ? look.top : look.bottom;
				if (color) tint(x, y, color, lum, 96);
				continue;
			}
			if (look.shoes && !white) tint(x, y, look.shoes, lum, 32);
		}
	}

	if (look.gown && look.top) for (let y = 46; y <= LEGS_END; y++) flat(12, y, look.top, 0.6);
	if (look.hat && look.hatStyle === 'mortar') {
		for (let x = 0; x < W; x++) {
			flat(x, 1, look.hat, 0.7);
			flat(x, 2, look.hat, 0.55);
		}
		if (look.stole) for (let y = 3; y <= 8; y++) flat(W - 4, y, look.stole);
	}
	if (look.stains) {
		const rand = rng(outfit.id + 'stains');
		for (let n = 0; n < 22; n++) {
			const x = 6 + Math.floor(rand() * 13);
			const y = 21 + Math.floor(rand() * 34);
			if (d[(y * W + x) * 4 + 3] && d[(y * W + x) * 4] < 190) flat(x, y, '#2a1c14');
		}
	}

	ctx.putImageData(out, 0, 0);
	return c;
}

/** Draws the stand-in character sheet for an outfit. */
export function characterSheet(outfit: Outfit): Sprite {
	const w = FRAME_W * SHEET_COLS;
	const h = FRAME_H * SHEET_ROWS;
	const { c, ctx } = makeCanvas(w, h);
	if (!base) {
		// The base image failed to load: a plain block figure, so the world still works.
		ctx.fillStyle = INK;
		for (let row = 0; row < SHEET_ROWS; row++) {
			for (let f = 0; f < SHEET_COLS; f++) ctx.fillRect(f * FRAME_W + 8, row * FRAME_H + 6 - (f % 2), 16, 58);
		}
		return { w, h, url: c.toDataURL() };
	}
	const front = dress(outfit, false);
	const backView = dress(outfit, true);
	const W = front.width;
	const H = front.height;
	const half = Math.ceil(W / 2);
	const legs = H - LEG_SPLIT;

	(['down', 'left', 'right', 'up'] as const).forEach((dir, row) => {
		const src = dir === 'up' ? backView : front;
		for (let f = 0; f < SHEET_COLS; f++) {
			const ox = f * FRAME_W + Math.floor((FRAME_W - W) / 2);
			const oy = row * FRAME_H + (FRAME_H - H);
			const bob = f % 2 ? -1 : 0;
			const liftL = f === 1 ? -2 : 0;
			const liftR = f === 3 ? -2 : 0;
			ctx.drawImage(src, 0, LEG_SPLIT, half, legs, ox, oy + LEG_SPLIT + liftL, half, legs);
			ctx.drawImage(src, half, LEG_SPLIT, W - half, legs, ox + half, oy + LEG_SPLIT + liftR, W - half, legs);
			ctx.clearRect(ox, oy + bob, W, LEG_SPLIT + 2);
			ctx.drawImage(src, 0, 0, W, LEG_SPLIT + 2, ox, oy + bob, W, LEG_SPLIT + 2);
		}
	});
	return { w, h, url: c.toDataURL() };
}
