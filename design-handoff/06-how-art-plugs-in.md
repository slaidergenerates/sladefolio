# How art plugs into the code

For whoever wires the finished files in. If you are only drawing, you can skip this; the sizes and names in `04-asset-checklist.md` are all you need.

## Where things live

| File | What it holds |
|---|---|
| `src/data/journey.ts` | All the content: the worlds, the stops, dates, colours, positions, outfits. The world and the resume page are both built from it. |
| `src/scripts/world.ts` | The engine: the path, the lanes, the character, tapping a stop, the HUD. |
| `src/scripts/pixelart.ts` | The stand-in art drawn by code, and `ART_FILES`, the list of real art that replaces it. |
| `src/styles/world.css` | How the world is laid out and animated. |
| `src/pages/index.astro` | The page markup for the world. |
| `src/components/QuestCard.astro` | The title card. |
| `src/components/Hud.astro`, `src/styles/global.css` | The top bar, the date chip, the colour key, dialogs. |
| `public/art/` | Where finished art goes. `public/art/me.png` is the character base. |
| `tools/snap-to-grid.py` | Cleans an upscaled image down to true pixels. |

Check your work with:

```bash
npx astro check
```

```bash
npm run build
```

## Hooks that work today

Each of these was tested with a real file.

### A sprite: hero pieces, side quest scenes, props

Add an entry to `ART_FILES` in `src/scripts/pixelart.ts`. The key is the sprite id the stop or prop already uses. Sizes are in art pixels.

```ts
export const ART_FILES: Record<string, Sprite> = {
	stockroom: { url: '/art/worlds/stockroom/hero.png', w: 96, h: 120 },
	'car:orange': { url: '/art/worlds/driveway/large/vw-bug-1972-orange.png', w: 84, h: 40 },
};
```

A key with a colon is a variant: `'car:orange'` is the `car` sprite with `variant: 'orange'`.

### An animated sprite

Same entry, with the frame count and speed. `w` is the width of **one** frame; the PNG is `w × frames` wide.

```ts
monitors: { url: '/art/side/crypto-nft.png', w: 80, h: 72, frames: 6, fps: 8 },
```

### A floor tile

In `src/data/journey.ts`, on the world's `theme`:

```ts
theme: { ground: '#8b8d98', speck: '#9a9ca7', speck2: '#787a86', tile: '/art/worlds/stockroom/floor.png', tileSize: 64 },
```

Keep `ground` set to the tile's average colour: it shows before the image loads and fills the doorway gap in the wall.

### A character walk sheet

In `src/data/journey.ts`, on the outfit:

```ts
retail: { id: 'retail', label: 'Oversized hoodie and joggers', sheet: '/art/character/retail.png' },
```

The sheet must be 4 columns × 4 rows of 32 × 64 frames. To change the frame size or the number of walk frames, edit `FRAME_W`, `FRAME_H` and `SHEET_COLS` in `src/scripts/pixelart.ts`; they apply to every sheet.

### A stop's action

In `src/data/journey.ts`, on the stop:

```ts
action: { sheet: '/art/actions/notary.png', frames: 8, fps: 10, frameW: 48 },
```

`frameW` defaults to 48. The strip plays once when he arrives (clamped to between 0.45 and 1.8 seconds), then the card opens and the strip keeps looping behind it.

### Moving things

All positions are in `src/data/journey.ts`, as fractions of the world they are in:

- `pos: { x, y }` on a stop. `x` runs 0 to 1 across the band, `y` runs 0 (bottom of the world) to 1 (top).
- `side: 'left' | 'right'` puts a main stop's hero piece on that side of the path.
- `path: [...]` adds bends to the path.
- `decor: [...]` places large props by hand.
- `scatter: { spriteId: count }` sprinkles props, count per phone-sized screen.
- `length` is the world's height in screens.

Stops must stay in date order going up the page. The lanes are drawn from that.

## Sprite ids in use

To replace a stand-in, use its id as the `ART_FILES` key.

| Used for | Sprite id |
|---|---|
| Retail Arbitrage | `stockroom` |
| Car Flipping | `garage` |
| Donkey Duty | `concrete` |
| Crypto / NFT Trading | `monitors` |
| Christmas Tree Place | `treelot` |
| Glen A. Wilson High School | `school` |
| Auction Lane Driver | `auction` |
| Notary | `conference` |
| Prompt Template Selling | `lounge` |
| Tutor | `whiteboard` |
| Background Actor | `filmset` |
| CSC Security Guard | `concert` |
| Mt. San Antonio College | `college` |
| Paratus Capital | `office` |
| UCLA | `royce` |
| Private Client Writer | `writingdesk` |
| SAM Fulfillment | `townhouse` |
| Apex Academy | `classroom` |
| Relaysyn | `handoff` |
| Confidential Engagement | `redacted` |
| Large props | `car:orange`, `car:white`, `car:red`, `box:pool`, `box:red`, `truck`, `bear`, `flag`, `sign` |
| Scatter props | `box`, `shelf`, `cone`, `bush`, `flower`, `tree`, `chair`, `plant`, `desk`, `books`, `pallet`, `screen`, `cloud` |

New props need no code beyond an `ART_FILES` entry: pick an id, add the entry, and name the id in a world's `decor` or `scatter`.

## Hooks that are not built yet

The formats are agreed in `04-asset-checklist.md`, so the art can be drawn now. Each needs a small code change before it shows.

| Wanted | Today | What it needs |
|---|---|---|
| Drawn walls and doorways | A flat band in the `wall` colour, with a gap at the path (`.stage[data-walled]::before` in `world.css`) | Use `wall.png` as a repeating background and place `door.png` at the path |
| The character walking behind things | He is always on top | A second image per scene (for example `hero-front.png`) drawn above him, or sorting by vertical position |
| Stop markers as images | A coloured box with "!" or "★" as text (`.quest__marker`) | Swap for the PNG, tinted with the gig's colour |
| Custom lettering for the name | An `<h1>` in a web font | An image with the name kept as its text alternative |
| Card header illustrations | None | An image slot at the top of `QuestCard.astro` |
| Designed lanes | Plain strokes drawn in `drawTrail()` in `world.ts` | Depends on the design: patterns, caps, icons |
| A second floor tile in one world | One tile per world | A way to mark regions of a world |
| People and vehicles that move around | Only in-place animation strips | A small path system for moving sprites |
| An outfit change part-way through a world (UCLA's cap and gown) | One outfit per world | A trigger height inside the world |
| A drawn idle and outfit-change animation | A one-pixel bob and a white flash, in CSS | Extra rows or strips in the sheet format |
| More than four walk frames | Fixed at four | Change `SHEET_COLS`; all sheets must match |

## Things that will trip you up

1. **Art pixels, not screen pixels.** The site multiplies everything by 2 on phones and 3 on wide screens. `w` and `h` in `ART_FILES` are the PNG's own size.
2. **Hero pieces wider than 96 or side scenes wider than 80** get shrunk on phones by an uneven factor, which softens the pixels.
3. **The corridor.** Nothing but floor within 25 art pixels of the path centre, or it will sit under the lanes.
4. **Stand-in sprites report three times their drawn size**, because they are drawn small and shown chunky. Real entries in `ART_FILES` are never scaled.
5. **Reduced motion** switches off every animation, so the first frame of a strip must work as a still.
