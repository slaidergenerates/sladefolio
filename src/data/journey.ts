/**
 * The journey: the single source of truth for the world AND the plain resume.
 *
 * Stages are listed from the PAST (bottom of the page) to the PRESENT (top).
 * Positions inside a stage are relative to that stage:
 *   x: 0 = left edge of the path band, 1 = right edge
 *   y: 0 = bottom of the stage (older), 1 = top of the stage (newer)
 *
 * Stops must sit in date order going up the page: the engine maps dates to
 * heights from them, and that is what the coloured overlap lanes are drawn from.
 */

/**
 * "Today", for gigs that are still running. Format: YYYY-MM. It follows the
 * visitor's calendar, so the date at the top of the world keeps up, and never
 * reads earlier than the month this file was last brought up to date.
 */
const UPDATED = '2026-12';
const today = new Date();
const thisMonth = `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}`;
export const NOW = thisMonth > UPDATED ? thisMonth : UPDATED;

export interface Outfit {
	id: string;
	label: string;
	/**
	 * Stand-in recolour of the base character (public/art/me.png), used until a
	 * real sprite sheet is supplied. Leave out to wear the base image as drawn.
	 */
	look?: {
		top?: string;
		/** Arms only, when they differ from the body of the top. */
		sleeves?: string;
		/** Chest panel: a vest, a polo body, a shirt front. */
		vest?: string;
		bottom?: string;
		shoes?: string;
		hat?: string;
		hatStyle?: 'beanie' | 'mortar';
		stole?: string;
		shades?: boolean;
		stains?: boolean;
		/** Closes the gap between the legs, so it reads as a gown or long coat. */
		gown?: boolean;
	};
	/** Path to a real sprite sheet in /public (4 rows: down, left, right, up × 4 walk frames). */
	sheet?: string;
}

export interface Point {
	x: number;
	y: number;
}

export interface Photo {
	src: string;
	alt: string;
}

export interface Quest {
	id: string;
	/** main = a full world on the path. side = a small scene on a branch. school = a checkpoint on the path. */
	kind: 'main' | 'side' | 'school';
	title: string;
	/** Short name for the colour legend. */
	short: string;
	/** Dates as shown on the card and the resume. */
	when: string;
	/** YYYY-MM. Places the stop on the timeline. */
	start: string;
	/** YYYY-MM. Where its coloured lane ends. Leave out for a single moment. */
	end?: string;
	/** The gig's colour: its lane on the path, its marker, its legend chip. */
	color: string;
	/** One line, shown on the resume and at the top of the card. */
	summary: string;
	/** Paragraphs for the title card. For schools: one benchmark per line. */
	body: string[];
	/** Skills or lessons picked up. */
	loot?: string[];
	photos?: Photo[];
	/** Main and school: a point ON the path. Side: where the scene sits, off the path. */
	pos: Point;
	/** Main and school: which side of the path the landmark stands on. */
	side?: 'left' | 'right';
	/** Sprite id for the landmark (see src/scripts/pixelart.ts). */
	landmark: string;
	/** Side quests: the outfit worn only while standing at this stop. */
	outfit?: string;
	/**
	 * Real art: what the character does on arriving here. A horizontal strip in
	 * /public, `frames` frames of `frameW` × 64 art pixels (default 48 wide), feet
	 * on the bottom row and centred. It loops while the title card is open.
	 */
	action?: { sheet: string; frames: number; fps: number; frameW?: number };
	/** Copy is a rough draft that still needs Slade's real words. */
	draft?: boolean;
}

export interface Decor {
	sprite: string;
	variant?: string;
	x: number;
	y: number;
}

export interface Theme {
	ground: string;
	speck: string;
	speck2: string;
	pattern?: 'speck' | 'planks' | 'tiles' | 'carpet' | 'grid' | 'asphalt' | 'brick';
	/** Indoor rooms: the colour of the wall at the top of the room. */
	wall?: string;
	/** Real art: path to a seamless floor tile in /public. Replaces the generated pattern. */
	tile?: string;
	/** Size of that tile in art pixels (it must be square). Default 32. */
	tileSize?: number;
}

export interface Stage {
	id: string;
	kind: 'spawn' | 'zone' | 'summit';
	name: string;
	era: string;
	outfit: string;
	/** Height in screens. */
	length: number;
	theme: Theme;
	/** Extra bends in the path, on top of the main-quest points. */
	path: Point[];
	quests: Quest[];
	decor: Decor[];
	/** Randomly scattered scenery: sprite id -> how many per phone-sized screen. */
	scatter: Record<string, number>;
}

const DARK = '#22232b';
const JEANS = '#3f4f6b';

export const outfits: Record<string, Outfit> = {
	me: { id: 'me', label: 'Black hoodie' },
	retail: {
		id: 'retail',
		label: 'Oversized hoodie and joggers',
		look: { top: '#c8372d', bottom: '#4a4e5a' },
	},
	cars: {
		id: 'cars',
		label: 'Coveralls with oil stains',
		look: { top: '#2f4b7c', bottom: '#2f4b7c', shoes: '#3a2a1a', stains: true },
	},
	donkey: {
		id: 'donkey',
		label: 'Dusty T-shirt, work jeans, boots',
		look: { top: '#a39884', bottom: JEANS, shoes: '#6b4a2b', stains: true },
	},
	crypto: {
		id: 'crypto',
		label: 'Hoodie and pajama pants',
		look: { top: '#5b4b8a', bottom: '#6f9fd0' },
	},
	xmas: {
		id: 'xmas',
		label: 'Flannel, beanie, work gloves',
		look: { top: '#b8323a', bottom: JEANS, hat: '#2f7d3b', hatStyle: 'beanie' },
	},
	highschool: {
		id: 'highschool',
		label: 'Burgundy cap and gown, gold stole',
		look: { top: '#7b1e2b', bottom: '#7b1e2b', gown: true, stole: '#e0b03a', hat: '#7b1e2b', hatStyle: 'mortar' },
	},
	auction: {
		id: 'auction',
		label: 'Polo and hi-vis vest',
		look: { top: '#f4f1e8', vest: '#d8f032', bottom: '#b89b6a' },
	},
	notary: {
		id: 'notary',
		label: 'Blazer, button-up, slacks',
		look: { top: '#27324a', vest: '#f4f1e8', bottom: '#3a3f4b', shoes: '#2a1c14' },
	},
	prompts: {
		id: 'prompts',
		label: 'T-shirt, sweats, socks',
		look: { top: '#8fb7c9', bottom: '#8a8f99', shoes: '#f4f1e8' },
	},
	tutor: {
		id: 'tutor',
		label: 'Crewneck and lanyard',
		look: { top: '#3f7d6a', bottom: JEANS, stole: '#f4f1e8' },
	},
	actor: {
		id: 'actor',
		label: 'Trench-coat detective costume',
		look: { top: '#b08a57', bottom: '#b08a57', gown: true, hat: '#6b4a2b', hatStyle: 'beanie' },
	},
	csc: {
		id: 'csc',
		label: 'Yellow polo with navy sleeves',
		look: { top: '#1f2a52', vest: '#f6d32d', bottom: '#15151c' },
	},
	mtsac: {
		id: 'mtsac',
		label: 'Mt. SAC shirt and backpack',
		look: { top: '#9aa0ad', bottom: JEANS },
	},
	paratus: {
		id: 'paratus',
		label: 'Dress shirt, fleece vest, slacks',
		look: { top: '#dfe6f0', vest: '#2c3a55', bottom: '#4b5563', shoes: '#2a1c14' },
	},
	ucla: {
		id: 'ucla',
		label: 'Blue and gold hoodie',
		look: { top: '#2774ae', bottom: JEANS, stole: '#ffd100' },
	},
	writer: {
		id: 'writer',
		label: 'Knit sweater',
		look: { top: '#a8744f', bottom: DARK },
	},
	sam: {
		id: 'sam',
		label: 'T-shirt, shorts, tape gun',
		look: { top: '#e8e3d6', bottom: '#5a6b4f' },
	},
	apex: {
		id: 'apex',
		label: 'Polo and headset',
		look: { top: '#2aa198', bottom: DARK },
	},
	confidential: {
		id: 'confidential',
		label: 'All black, sunglasses',
		look: { top: '#0d0d12', bottom: '#0d0d12', shoes: '#0d0d12', shades: true },
	},
};

const STORY = 'The real story goes here.';
const SUMMARY = 'A brief summary goes here.';

/** Stand-in sentences that mark copy still to be written. Shown while developing, left off the live site. */
export const PLACEHOLDER_LINES = [STORY, SUMMARY];

export const stages: Stage[] = [
	{
		id: 'spawn',
		kind: 'spawn',
		name: 'The Start',
		era: 'Before 2018',
		outfit: 'me',
		length: 0.8,
		theme: { ground: '#4f8a4b', speck: '#63a05c', speck2: '#3f7440' },
		path: [{ x: 0.5, y: 0.45 }],
		quests: [],
		decor: [{ sprite: 'sign', x: 0.74, y: 0.5 }],
		scatter: { bush: 2, flower: 5 },
	},
	{
		id: 'stockroom',
		kind: 'zone',
		name: 'The Stockroom',
		era: '2018',
		outfit: 'retail',
		length: 1.4,
		theme: { ground: '#8b8d98', speck: '#9a9ca7', speck2: '#787a86', pattern: 'tiles', wall: '#4a4d5c' },
		path: [],
		quests: [
			{
				id: 'retail-arbitrage',
				kind: 'main',
				title: 'Retail Arbitrage',
				short: 'Retail arbitrage',
				when: '2018 – 2022',
				start: '2018-01',
				end: '2022-05',
				color: '#ff5d5d',
				summary: 'Bought and resold shoes, streetwear, trading cards and electronics.',
				body: ['Retail arbitrage from 2018 to 2022.', STORY],
				pos: { x: 0.3, y: 0.5 },
				side: 'right',
				landmark: 'stockroom',
				draft: true,
			},
		],
		decor: [
			{ sprite: 'box', variant: 'pool', x: 0.2, y: 0.82 },
			{ sprite: 'box', variant: 'red', x: 0.78, y: 0.2 },
		],
		scatter: { box: 3, shelf: 1.2 },
	},
	{
		id: 'driveway',
		kind: 'zone',
		name: 'The Driveway',
		era: '2020',
		outfit: 'cars',
		length: 2.6,
		theme: { ground: '#5b5d68', speck: '#686a76', speck2: '#4d4f59', pattern: 'asphalt' },
		path: [
			{ x: 0.32, y: 0.36 },
			{ x: 0.68, y: 0.58 },
			{ x: 0.32, y: 0.82 },
		],
		quests: [
			{
				id: 'car-flipping',
				kind: 'main',
				title: 'Car Flipping',
				short: 'Car flipping',
				when: '2020 – Sep 2023',
				start: '2020-01',
				end: '2023-09',
				color: '#ff9f43',
				summary: 'Bought, fixed and resold cars, starting at 16.',
				body: ['Flipped cars from 2020 to September 2023.', STORY],
				pos: { x: 0.7, y: 0.14 },
				side: 'left',
				landmark: 'garage',
				draft: true,
			},
			{
				id: 'donkey-duty',
				kind: 'side',
				title: 'Donkey Duty',
				short: 'Donkey duty',
				when: '2020',
				start: '2020-06',
				end: '2020-09', // approximate: only the year is known
				color: '#c3c5d4',
				summary:
					'Labor for a concrete company: breaking up concrete, hauling it out by wheelbarrow, smoothing new pours.',
				body: ['Donkey duty for a concrete company, working in backyards.', STORY],
				pos: { x: 0.77, y: 0.36 },
				landmark: 'concrete',
				outfit: 'donkey',
				draft: true,
			},
			{
				id: 'crypto-nft',
				kind: 'side',
				title: 'Crypto / NFT Trading',
				short: 'Crypto / NFTs',
				when: '2021',
				start: '2021-01',
				end: '2021-11', // approximate: only the year is known
				color: '#f7c948',
				summary: 'Traded crypto and NFTs.',
				body: ['Crypto and NFT trading in 2021.', STORY],
				pos: { x: 0.23, y: 0.58 },
				landmark: 'monitors',
				outfit: 'crypto',
				draft: true,
			},
			{
				id: 'christmas-trees',
				kind: 'side',
				title: 'Christmas Tree Place',
				short: 'Christmas trees',
				when: 'Nov – Dec 2021',
				start: '2021-11',
				end: '2021-12',
				color: '#3ecf6e',
				summary: 'Hauled Christmas trees onto customers’ cars and tied them down.',
				body: ['Seasonal work at an outdoor Christmas tree lot.', STORY],
				pos: { x: 0.77, y: 0.82 },
				landmark: 'treelot',
				outfit: 'xmas',
				draft: true,
			},
		],
		decor: [
			{ sprite: 'car', variant: 'orange', x: 0.2, y: 0.25 },
			{ sprite: 'car', variant: 'white', x: 0.8, y: 0.47 },
			{ sprite: 'car', variant: 'red', x: 0.18, y: 0.7 },
			{ sprite: 'cone', x: 0.56, y: 0.93 },
		],
		scatter: { cone: 1.2, bush: 1.2 },
	},
	{
		id: 'highschool',
		kind: 'zone',
		name: 'Glen A. Wilson High School',
		era: 'May 2022',
		outfit: 'highschool',
		length: 1.5,
		theme: { ground: '#b9ab93', speck: '#c7baa3', speck2: '#a59781', pattern: 'tiles' },
		path: [{ x: 0.66, y: 0.7 }],
		quests: [
			{
				id: 'high-school',
				kind: 'school',
				title: 'Glen A. Wilson High School',
				short: 'High school',
				when: 'May 2022',
				start: '2022-05',
				color: '#e0b03a',
				summary: 'Graduated May 2022.',
				body: ['Graduated May 2022'],
				pos: { x: 0.68, y: 0.28 },
				side: 'left',
				landmark: 'school',
				draft: true,
			},
			{
				id: 'auction-lane-driver',
				kind: 'side',
				title: 'Auction Lane Driver',
				short: 'Auction driver',
				when: 'May – Sep 2022',
				start: '2022-05',
				end: '2022-09',
				color: '#ff7eb6',
				summary: 'Drove cars through the lanes at a car auction.',
				body: ['Car auction lane driver, May to September 2022.', STORY],
				pos: { x: 0.23, y: 0.7 },
				landmark: 'auction',
				outfit: 'auction',
				draft: true,
			},
		],
		decor: [],
		scatter: { tree: 1.2, bush: 1.5 },
	},
	{
		id: 'conference',
		kind: 'zone',
		name: 'The Conference Room',
		era: 'Aug 2022',
		outfit: 'notary',
		length: 3,
		theme: { ground: '#2f4f66', speck: '#385a73', speck2: '#284559', pattern: 'carpet', wall: '#d9d2c0' },
		path: [
			{ x: 0.68, y: 0.28 },
			{ x: 0.32, y: 0.45 },
			{ x: 0.68, y: 0.62 },
			{ x: 0.32, y: 0.8 },
		],
		quests: [
			{
				id: 'notary',
				kind: 'main',
				title: 'Notary Public & Loan Signing Agent',
				short: 'Notary',
				when: 'Aug 2022 – Nov 2026',
				start: '2022-08',
				end: '2026-11',
				color: '#4da3ff',
				summary: 'Commissioned notary public and loan signing agent.',
				body: ['Notary public and loan signing agent from August 2022 to November 2026.', STORY],
				pos: { x: 0.3, y: 0.1 },
				side: 'right',
				landmark: 'conference',
				draft: true,
			},
			{
				id: 'prompt-templates',
				kind: 'side',
				title: 'Prompt Template Selling',
				short: 'Prompt templates',
				when: 'Nov 2022 – May 2023',
				start: '2022-11',
				end: '2023-05',
				color: '#c084fc',
				summary: 'Sold prompt templates online for six months.',
				body: ['Sold prompt templates for six months.', STORY],
				pos: { x: 0.23, y: 0.28 },
				landmark: 'lounge',
				outfit: 'prompts',
				draft: true,
			},
			{
				id: 'tutor',
				kind: 'side',
				title: 'English & Economics Tutor',
				short: 'Tutor',
				when: 'Jan 2023 – Apr 2024',
				start: '2023-01',
				end: '2024-04',
				color: '#5eead4',
				summary: 'Tutored English and economics at Mt. San Antonio College.',
				body: ['English and economics tutor at Mt. San Antonio College.', STORY],
				pos: { x: 0.77, y: 0.45 },
				landmark: 'whiteboard',
				outfit: 'tutor',
				draft: true,
			},
			{
				id: 'background-actor',
				kind: 'side',
				title: 'Background Actor',
				short: 'Background actor',
				when: 'Feb 2023 – May 2026',
				start: '2023-02',
				end: '2026-05',
				color: '#e879f9',
				summary: 'Background actor on film sets, booked through Central Casting.',
				body: ['Background actor via Central Casting.', STORY],
				pos: { x: 0.23, y: 0.62 },
				landmark: 'filmset',
				outfit: 'actor',
				draft: true,
			},
			{
				id: 'csc-security',
				kind: 'side',
				title: 'Event Security Guard',
				short: 'CSC security',
				when: 'Aug 2023 – Apr 2024',
				start: '2023-08',
				end: '2024-04',
				color: '#fde047',
				summary: 'Security guard at concerts for Contemporary Services Corporation (CSC).',
				body: ['Security guard with Contemporary Services Corporation.', STORY],
				pos: { x: 0.77, y: 0.8 },
				landmark: 'concert',
				outfit: 'csc',
				draft: true,
			},
		],
		decor: [],
		scatter: { chair: 1.6, plant: 1.2 },
	},
	{
		id: 'mtsac',
		kind: 'zone',
		name: 'Mt. San Antonio College',
		era: 'June 2024',
		outfit: 'mtsac',
		length: 1.1,
		theme: { ground: '#a8876b', speck: '#b6957a', speck2: '#93745a', pattern: 'brick' },
		path: [],
		quests: [
			{
				id: 'mt-sac',
				kind: 'school',
				title: 'Mt. San Antonio College',
				short: 'Mt. SAC',
				when: 'June 2024',
				start: '2024-06',
				color: '#f4f1e8',
				summary: 'Graduated and transferred June 2024.',
				body: ['Graduated and transferred June 2024'],
				pos: { x: 0.68, y: 0.5 },
				side: 'left',
				landmark: 'college',
				draft: true,
			},
		],
		decor: [],
		scatter: { tree: 1.4, bush: 1.4 },
	},
	{
		id: 'office',
		kind: 'zone',
		name: 'The Office',
		era: 'June 2024',
		outfit: 'paratus',
		length: 1.3,
		theme: { ground: '#6f7b8c', speck: '#7b8798', speck2: '#626d7d', pattern: 'carpet', wall: '#e7e9ee' },
		path: [],
		quests: [
			{
				id: 'paratus-capital',
				kind: 'main',
				title: 'Analyst, Paratus Capital',
				short: 'Paratus Capital',
				when: 'June – Sep 2024',
				start: '2024-06',
				end: '2024-09',
				color: '#ff8a65',
				summary: 'Analyst at Paratus Capital.',
				body: ['Analyst at Paratus Capital, June to September 2024.', STORY],
				pos: { x: 0.3, y: 0.5 },
				side: 'right',
				landmark: 'office',
				draft: true,
			},
		],
		decor: [],
		scatter: { desk: 1.4, plant: 1.2 },
	},
	{
		id: 'ucla',
		kind: 'zone',
		name: 'UCLA',
		era: 'Sep 2024',
		outfit: 'ucla',
		length: 1.3,
		theme: { ground: '#c39a78', speck: '#cfa887', speck2: '#ae8766', pattern: 'brick' },
		path: [],
		quests: [
			{
				id: 'ucla',
				kind: 'school',
				title: 'UCLA',
				short: 'UCLA',
				when: 'Sep 2024 – June 2026',
				start: '2024-09',
				color: '#ffd100',
				summary: 'Started September 2024, graduated June 2026.',
				body: ['Started September 2024', 'Graduated June 2026'],
				pos: { x: 0.68, y: 0.42 },
				side: 'left',
				landmark: 'royce',
				draft: true,
			},
		],
		decor: [{ sprite: 'bear', x: 0.24, y: 0.8 }],
		scatter: { tree: 1.2, bush: 1.2 },
	},
	{
		id: 'desk',
		kind: 'zone',
		name: 'The Writing Desk',
		era: 'Sep 2024',
		outfit: 'writer',
		length: 1.2,
		theme: { ground: '#8a6242', speck: '#97704f', speck2: '#775336', pattern: 'planks', wall: '#3b4a3f' },
		path: [],
		quests: [
			{
				id: 'private-client-writer',
				kind: 'main',
				title: 'Private Client Writer',
				short: 'Client writing',
				when: 'Sep 2024 – Aug 2026',
				start: '2024-09',
				end: '2026-08',
				color: '#fbbf24',
				summary: 'Wrote for private clients.',
				body: ['Private client writer from September 2024 to August 2026.', STORY],
				pos: { x: 0.3, y: 0.5 },
				side: 'right',
				landmark: 'writingdesk',
				draft: true,
			},
		],
		decor: [],
		scatter: { books: 1.6, plant: 1 },
	},
	{
		id: 'townhouse',
		kind: 'zone',
		name: 'The Townhouse',
		era: 'Oct 2024',
		outfit: 'sam',
		length: 1.4,
		theme: { ground: '#5b5d68', speck: '#686a76', speck2: '#4d4f59', pattern: 'asphalt' },
		path: [],
		quests: [
			{
				id: 'sam-fulfillment',
				kind: 'main',
				title: 'SAM Fulfillment',
				short: 'SAM Fulfillment',
				when: 'Oct 2024 – Mar 2026',
				start: '2024-10',
				end: '2026-03',
				color: '#34d399',
				summary: 'My own Amazon FBM business, run out of a townhouse.',
				body: ['My own business: an Amazon FBM operation, October 2024 to March 2026.', STORY],
				pos: { x: 0.7, y: 0.45 },
				side: 'left',
				landmark: 'townhouse',
				draft: true,
			},
		],
		decor: [{ sprite: 'truck', x: 0.24, y: 0.14 }],
		scatter: { box: 3, pallet: 1.2 },
	},
	{
		id: 'classroom',
		kind: 'zone',
		name: 'The Virtual Classroom',
		era: 'June 2026',
		outfit: 'apex',
		length: 1.8,
		theme: { ground: '#1d2547', speck: '#2c3a73', speck2: '#2c3a73', pattern: 'grid' },
		path: [{ x: 0.68, y: 0.68 }],
		quests: [
			{
				id: 'apex-academy',
				kind: 'main',
				title: 'AI Education Curriculum Development',
				short: 'Apex Academy',
				when: 'June – Aug 2026',
				start: '2026-06',
				end: '2026-08',
				color: '#22d3ee',
				summary: 'Developed AI education curriculum for Apex Academy.',
				body: ['AI education curriculum development for Apex Academy, June to August 2026.', STORY],
				pos: { x: 0.3, y: 0.25 },
				side: 'right',
				landmark: 'classroom',
				draft: true,
			},
			{
				id: 'relaysyn',
				kind: 'side',
				title: 'Relaysyn',
				short: 'Relaysyn',
				when: 'Aug – Sep 2026',
				start: '2026-08',
				end: '2026-09',
				color: '#a3e635',
				summary: 'Ran for a month and was micro-acquired for $10,000.',
				body: ['Micro-acquired for $10,000.', STORY],
				pos: { x: 0.23, y: 0.68 },
				landmark: 'handoff',
				outfit: 'me',
				draft: true,
			},
		],
		decor: [],
		scatter: { screen: 2 },
	},
	{
		id: 'summit',
		kind: 'summit',
		name: 'Now',
		era: 'Present day',
		outfit: 'confidential',
		length: 1.6,
		theme: { ground: '#63b7ea', speck: '#7cc6f2', speck2: '#56a8dc' },
		path: [{ x: 0.5, y: 0.55 }],
		quests: [
			{
				id: 'confidential',
				kind: 'main',
				title: 'Confidential Engagement',
				short: 'Confidential',
				when: 'Sep 2026 – Present',
				start: '2026-09',
				end: NOW,
				color: '#f4f1e8',
				summary: 'Confidential engagement. Details withheld.',
				body: ['Confidential engagement, September 2026 to present.', SUMMARY],
				pos: { x: 0.3, y: 0.16 },
				side: 'right',
				landmark: 'redacted',
				draft: true,
			},
		],
		decor: [{ sprite: 'flag', x: 0.66, y: 0.58 }],
		scatter: { cloud: 4 },
	},
];

export const allQuests: Quest[] = stages.flatMap((s) => s.quests);
