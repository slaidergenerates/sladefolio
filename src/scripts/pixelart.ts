import { heroArt } from '../data/hero-art';
import { sideArt } from '../data/side-art';
import { sceneryArt } from '../data/scenery-art';
import { uiArt } from '../data/ui-art';

export interface Sprite {
	url: string;
	w: number;
	h: number;
	/** Horizontal strip, sized by a single frame. */
	frames?: number;
	fps?: number;
}

export const ART_FILES: Record<string, Sprite> = { ...heroArt, ...sideArt, ...sceneryArt, ...uiArt };

export function sprite(id: string, variant?: string): Sprite {
	return ART_FILES[`${id}:${variant}`] ?? ART_FILES[id];
}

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

export const FRAME_W = 32;
export const FRAME_H = 64;
export const SHEET_COLS = 8;
export const SHEET_ROWS = 4;
export const FACING = { down: 0, left: 1, right: 2, up: 3 } as const;

/** Stagger the seam between two outdoor floor materials on the same pixel grid. */
export function edgeTile(color: string, seed: string) {
	const tile = document.createElement('canvas');
	tile.width = 32;
	tile.height = 6;
	const ctx = tile.getContext('2d')!;
	const rand = rng(seed);
	ctx.fillStyle = color;
	for (let x = 0; x < tile.width; x += 2) ctx.fillRect(x, 0, 2, 1 + Math.floor(rand() * 5));
	return tile.toDataURL();
}
