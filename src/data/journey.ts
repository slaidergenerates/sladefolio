import { actionArt } from './action-art';
import { worldScenery } from './scenery-art';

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

/** Keep ongoing work current in the visitor's time zone, even with a clock set before the latest update. */
const UPDATED = '2026-12';
const today = new Date();
const thisMonth = `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}`;
export const NOW = thisMonth > UPDATED ? thisMonth : UPDATED;

export interface Outfit {
	id: string;
	label: string;
	/** Eight walking poses, with direction rows ordered down, left, right, up. */
	sheet: string;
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
	/** First month (YYYY-MM), or just YYYY when only the year is known. For a single school benchmark this is the graduation date. */
	start: string;
	/** Final month (YYYY-MM). A school with an enrollment range places its checkpoint here. */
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
	 * on the bottom row and centred. Set holdLast to rest in the final pose when the card opens.
	 */
	action?: (typeof actionArt)[string];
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
	tile: string;
	tileSize: number;
	wallTile?: string;
	doorTile?: string;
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

const wardrobe = {
	'me': 'Black hoodie',
	'retail': 'Oversized hoodie and joggers',
	'cars': 'Coveralls with oil stains',
	'donkey': 'Dusty T-shirt, work jeans, boots',
	'crypto': 'Hoodie and pajama pants',
	'xmas': 'Flannel, beanie, work gloves',
	'highschool': 'Burgundy cap and gown, gold stole',
	'auction': 'Polo and hi-vis vest',
	'notary': 'Blazer, button-up, slacks',
	'prompts': 'T-shirt, sweats, socks',
	'tutor': 'Crewneck and lanyard',
	'actor': 'Trench-coat detective costume',
	'csc': 'Yellow polo with navy sleeves',
	'mtsac': 'Mt. SAC shirt and backpack',
	'paratus': 'Dress shirt, fleece vest, slacks',
	'ucla': 'Blue and gold hoodie',
	'writer': 'Knit sweater',
	'sam': 'T-shirt, shorts, tape gun',
	'apex': 'Polo and headset',
	'confidential': 'All black, sunglasses',
	'ucla-grad': 'Black UCLA cap and gown with a blue and yellow sash',
} as const;

export const outfits: Record<string, Outfit> = Object.fromEntries(
	Object.entries(wardrobe).map(([id, label]) => [id, { id, label, sheet: `/art/character/${id}.png` }]),
);

const STORY = 'The real story goes here.';
const SUMMARY = 'A brief summary goes here.';

/** Stand-in sentences that mark copy still to be written. Shown while developing, left off the live site. */
export const PLACEHOLDER_LINES = [STORY, SUMMARY];

type TimelineStage = Omit<Stage, 'quests' | 'theme' | 'scatter' | 'decor'> & {
	quests: Omit<Quest, 'when' | 'action'>[];
};

const timeline: TimelineStage[] = [
	{
		id: 'spawn',
		kind: 'spawn',
		name: 'The Start',
		era: 'Before Aug 2018',
		outfit: 'me',
		length: 1.04,
		path: [{ x: 0.5, y: 0.3 }, { x: 0.5, y: 0.96 }],
		quests: [],
	},
	{
		id: 'stockroom',
		kind: 'zone',
		name: 'The Stockroom',
		era: 'Aug 2018',
		outfit: 'retail',
		length: 1.4,
		path: [],
		quests: [
			{
				id: 'retail-arbitrage',
				kind: 'main',
				title: 'Retail Arbitrage',
				short: 'Retail arbitrage',
				start: '2018-08',
				end: '2022-05',
				color: '#ff5d5d',
				summary: 'Bought and resold shoes, streetwear, trading cards and electronics.',
				body: ['Retail arbitrage from August 2018 to May 2022.', STORY],
				pos: { x: 0.3, y: 0.5 },
				side: 'right',
				landmark: 'stockroom',
				draft: true,
			},
		],
	},
	{
		id: 'driveway',
		kind: 'zone',
		name: 'The Driveway',
		era: 'Aug 2020',
		outfit: 'cars',
		length: 2.6,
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
				start: '2020-08',
				end: '2023-09',
				color: '#ff9f43',
				summary: 'Bought, fixed and resold cars, starting at 16.',
				body: ['Flipped cars from August 2020 to September 2023.', STORY],
				pos: { x: 0.7, y: 0.14 },
				side: 'left',
				landmark: 'garage',
				draft: true,
			},
			{
				id: 'donkey-duty',
				kind: 'side',
				title: 'Concrete Demolition',
				short: 'Concrete demolition',
				start: '2020',
				color: '#c3c5d4',
				summary:
					'Labor for a concrete company: breaking up concrete, hauling it out by wheelbarrow, smoothing new pours.',
				body: ['Demolished backyard concrete, hauled debris by wheelbarrow and smoothed fresh pours.', STORY],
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
				start: '2021-09',
				end: '2021-11',
				color: '#f7c948',
				summary: 'Traded crypto and NFTs.',
				body: ['Traded crypto and NFTs from September to November 2021.', STORY],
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
	},
	{
		id: 'highschool',
		kind: 'zone',
		name: 'Glen A. Wilson High School',
		era: 'May 2022',
		outfit: 'highschool',
		length: 1.5,
		path: [{ x: 0.66, y: 0.7 }],
		quests: [
			{
				id: 'high-school',
				kind: 'school',
				title: 'Glen A. Wilson High School',
				short: 'Glen A. Wilson',
				start: '2018-08',
				end: '2022-05',
				color: '#e0b03a',
				summary: 'Graduated May 2022.',
				body: ['Started August 2018', 'Graduated May 2022'],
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
				start: '2022-07',
				end: '2022-09',
				color: '#ff7eb6',
				summary: 'Drove cars through the lanes at a car auction.',
				body: ['Car auction lane driver, July to September 2022.', STORY],
				pos: { x: 0.23, y: 0.7 },
				landmark: 'auction',
				outfit: 'auction',
				draft: true,
			},
		],
	},
	{
		id: 'conference',
		kind: 'zone',
		name: 'The Conference Room',
		era: 'Aug 2022',
		outfit: 'notary',
		length: 3,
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
				title: 'CSC Security Guard',
				short: 'CSC security',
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
	},
	{
		id: 'mtsac',
		kind: 'zone',
		name: 'Mt. San Antonio College',
		era: 'June 2024',
		outfit: 'mtsac',
		length: 1.1,
		path: [],
		quests: [
			{
				id: 'mt-sac',
				kind: 'school',
				title: 'Mt. San Antonio College',
				short: 'Mt. SAC',
				start: '2022-08',
				end: '2024-06',
				color: '#f4f1e8',
				summary: 'Graduated and transferred June 2024.',
				body: ['Started August 2022', 'Graduated and transferred June 2024'],
				pos: { x: 0.68, y: 0.5 },
				side: 'left',
				landmark: 'college',
				draft: true,
			},
		],
	},
	{
		id: 'office',
		kind: 'zone',
		name: 'The Office',
		era: 'June 2024',
		outfit: 'paratus',
		length: 1.3,
		path: [],
		quests: [
			{
				id: 'paratus-capital',
				kind: 'main',
				title: 'Analyst, Paratus Capital',
				short: 'Paratus Capital',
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
	},
	{
		id: 'desk',
		kind: 'zone',
		name: 'The Writing Desk',
		era: 'Sep 2024',
		outfit: 'writer',
		length: 1.2,
		path: [],
		quests: [
			{
				id: 'private-client-writer',
				kind: 'main',
				title: 'Private Client Writer',
				short: 'Client writing',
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
	},
	{
		id: 'townhouse',
		kind: 'zone',
		name: 'The Townhouse',
		era: 'Oct 2024',
		outfit: 'sam',
		length: 1.4,
		path: [],
		quests: [
			{
				id: 'sam-fulfillment',
				kind: 'main',
				title: 'SAM Fulfillment',
				short: 'SAM Fulfillment',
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
	},
	{
		id: 'ucla',
		kind: 'zone',
		name: 'UCLA',
		era: 'June 2026',
		outfit: 'ucla',
		length: 1.3,
		path: [],
		quests: [
			{
				id: 'ucla',
				kind: 'school',
				title: 'UCLA',
				short: 'UCLA',
				start: '2024-09',
				end: '2026-06',
				color: '#ffd100',
				summary: 'Started September 2024, graduated June 2026.',
				body: ['Started September 2024', 'Graduated June 2026'],
				pos: { x: 0.68, y: 0.42 },
				side: 'left',
				landmark: 'royce',
				outfit: 'ucla-grad',
				draft: true,
			},
		],
	},
	{
		id: 'classroom',
		kind: 'zone',
		name: 'The Virtual Classroom',
		era: 'June 2026',
		outfit: 'apex',
		length: 1.8,
		path: [{ x: 0.68, y: 0.68 }],
		quests: [
			{
				id: 'apex-academy',
				kind: 'main',
				title: 'AI Education Curriculum Development',
				short: 'Apex Academy',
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
				start: '2026-08',
				end: '2026-09',
				color: '#a3e635',
				summary: 'Ran for a month and was micro-acquired for $10,000.',
				body: ['Relaysyn was acquired for $10,000 in September 2026.', STORY],
				pos: { x: 0.23, y: 0.68 },
				landmark: 'handoff',
				outfit: 'me',
				draft: true,
			},
		],
	},
	{
		id: 'summit',
		kind: 'summit',
		name: 'Now',
		era: 'Present day',
		outfit: 'confidential',
		length: 1.6,
		path: [{ x: 0.5, y: 0.55 }],
		quests: [
			{
				id: 'confidential',
				kind: 'main',
				title: 'Confidential Engagement',
				short: 'Confidential',
				start: '2026-09',
				end: 'present',
				color: '#f4f1e8',
				summary: 'Confidential engagement. Details withheld.',
				body: ['Confidential engagement, September 2026 to present.', SUMMARY],
				pos: { x: 0.3, y: 0.16 },
				side: 'right',
				landmark: 'redacted',
				draft: true,
			},
		],
	},
];

const MONTH_NAMES = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June', 'July', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

export function dateLabel(date: string) {
	if (date === 'present') return 'Present';
	const [year, month] = date.split('-');
	return month ? `${MONTH_NAMES[Number(month) - 1]} ${year}` : year;
}

export const stages: Stage[] = timeline.map((stage) => {
	const { decor, scatter, ...theme } = worldScenery[stage.id];
	return {
		...stage, theme, decor, scatter,
		quests: stage.quests.map((quest) => ({
			...quest,
			when: quest.end ? `${dateLabel(quest.start)} – ${dateLabel(quest.end)}` : dateLabel(quest.start),
			end: quest.end === 'present' ? NOW : quest.end,
			action: actionArt[quest.id],
		})),
	};
});

export const allQuests: Quest[] = stages.flatMap((s) => s.quests);
