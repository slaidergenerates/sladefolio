/** Paint the route in the material of each room, leaving the timeline lanes above it. */
const SVG = 'http://www.w3.org/2000/svg';

type Mark = 'footstep' | 'chevron' | 'tread' | 'joint' | 'stitch' | 'inlay' | 'circuit' | 'stone';

interface Surface {
	base?: string;
	edge?: string;
	edgeDash?: [number, number];
	mark: Mark;
	ink: string;
	spacing: number;
}

const surfaces: Record<string, Surface> = {
	spawn: { mark: 'footstep', ink: '#bd985e', spacing: 21 },
	stockroom: { edge: '#a58f53', edgeDash: [12, 18], mark: 'chevron', ink: '#b6a267', spacing: 49 },
	driveway: { mark: 'tread', ink: '#222c34', spacing: 9 },
	highschool: { base: '#a28e7e', edge: '#78686c', mark: 'joint', ink: '#685e63', spacing: 16 },
	conference: { base: '#282c3b', edge: '#9a8883', edgeDash: [2, 6], mark: 'stitch', ink: '#90989c', spacing: 33 },
	mtsac: { base: '#a49081', edge: '#8f7767', mark: 'joint', ink: '#5a5860', spacing: 21 },
	office: { base: '#444a54', edge: '#87837c', mark: 'inlay', ink: '#b1a383', spacing: 45 },
	ucla: { base: '#a17863', edge: '#bea386', mark: 'joint', ink: '#644f50', spacing: 13 },
	desk: { base: '#493c48', edge: '#9e7c69', edgeDash: [5, 2], mark: 'stitch', ink: '#c19c77', spacing: 35 },
	townhouse: { edge: '#9e8b66', edgeDash: [7, 24], mark: 'footstep', ink: '#897e6d', spacing: 23 },
	classroom: { edge: '#4c8797', edgeDash: [9, 11], mark: 'circuit', ink: '#83aeab', spacing: 36 },
	summit: { mark: 'stone', ink: '#c2bdd3', spacing: 22 },
};

interface Zone {
	id: string;
	top: number;
	bottom: number;
}

export function paintTrail(
	layer: SVGGElement, zones: Zone[], startY: number, endY: number, px: number,
	pathX: (y: number) => number, stair: (from: number, to: number, offset: number) => string,
) {
	layer.replaceChildren();
	for (const zone of zones) {
		const from = Math.min(startY, zone.bottom);
		const to = Math.max(endY, zone.top);
		if (from <= to) continue;
		const surface = surfaces[zone.id];
		if (!surface) continue;

		function stroke(d: string, ink: string, width: number, opacity: number) {
			const path = document.createElementNS(SVG, 'path');
			path.setAttribute('d', d);
			path.setAttribute('stroke', ink);
			path.setAttribute('stroke-width', String(width));
			path.setAttribute('opacity', String(opacity));
			layer.appendChild(path);
			return path;
		}
		if (surface.base) stroke(stair(from, to, 0), surface.base, px * 18, 0.52);
		if (surface.edge) {
			const edges = stroke(stair(from, to, -9 * px) + stair(from, to, 9 * px), surface.edge, px, 0.8);
			if (surface.edgeDash) edges.setAttribute('stroke-dasharray', surface.edgeDash.map(n => n * px).join(' '));
		}

		let marks = '';
		let alternating = false;
		for (let y = from - px * 4; y > to + px * 5; y -= surface.spacing * px) {
			const x = Math.round(pathX(y) / px);
			const row = Math.round(y / px);
			const at = (dx: number, dy: number) => `M${x + dx} ${row + dy}`;
			switch (surface.mark) {
				case 'footstep': {
					const foot = alternating ? 3 : -4;
					marks += at(foot, 0) + 'h2v-2h-2v1' + at(foot, 2) + 'h2';
					break;
				}
				case 'chevron':
					marks += at(-3, 1) + 'h2v-1h2v1h2';
					break;
				case 'tread':
					marks += at(-6, 0) + 'h2v-1h1' + at(4, -1) + 'h1v1h2';
					break;
				case 'joint':
					marks += at(-8, 0) + 'h16' + at(alternating ? 4 : -3, 0) + `v-${Math.floor(surface.spacing / 2)}`;
					break;
				case 'stitch':
					marks += at(-7, 0) + 'h2' + at(5, 0) + 'h2';
					break;
				case 'inlay':
					marks += at(-2, 0) + 'h1v-1h2v1h1v1h-1v1h-2v-1h-1z';
					break;
				case 'circuit':
					marks += at(-6, 1) + 'h4v-2h5' + at(4, -2) + 'h2v2h-2z';
					break;
				case 'stone':
					marks += at(alternating ? -6 : -3, 0) + 'h8v1h-2' + at(alternating ? -4 : -1, -1) + 'h6';
					break;
			}
			alternating = !alternating;
		}
		// A single path for all of a room's marks keeps long rooms inexpensive.
		stroke(marks, surface.ink, 1, zone.id === 'spawn' ? 0.63 : 0.7).setAttribute('transform', `scale(${px})`);
	}
}

/** A narrow campus promenade continues through the work scenes for that school era. */
export function paintCampusTrail(
	layer: SVGGElement, school: string, from: number, to: number, px: number,
	stair: (from: number, to: number, offset: number) => string,
) {
	const colors: Record<string, [string, string, string]> = {
		'high-school': ['#935f55', '#713642', '#d9b56d'],
		'mt-sac': ['#9a7264', '#88474b', '#ead6ba'],
		ucla: ['#a27b68', '#38668a', '#f1c45a'],
	};
	const [stone, border, accent] = colors[school];
	const group = document.createElementNS(SVG, 'g');
	group.setAttribute('data-campus', school);
	const stroke = (d: string, color: string, width: number, dash?: string) => {
		const path = document.createElementNS(SVG, 'path');
		path.setAttribute('d', d);
		path.setAttribute('stroke', color);
		path.setAttribute('stroke-width', String(width * px));
		if (dash) path.setAttribute('stroke-dasharray', dash);
		group.appendChild(path);
	};
	const center = stair(from, to, 0);
	stroke(center, border, 20);
	stroke(center, stone, 16);
	stroke(center, '#89705f', 15, `${px} ${px * 13}`);
	const inlay = stair(from, to, -9 * px) + stair(from, to, 9 * px);
	stroke(inlay, accent, 1, `${px * 4} ${px * 20}`);
	layer.appendChild(group);
}
