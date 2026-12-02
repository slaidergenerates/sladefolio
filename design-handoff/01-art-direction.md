# Art direction and technical limits

## Style

- **Modern pixel art.** Clean shapes, a controlled palette, readable silhouettes. Not a strict console-era look: no forced palette limit, no scanlines.
- **Match the character.** `reference/character-base-x12.png` is the style anchor. It has a 1-pixel near-black outline, flat colour with one shade and one highlight per material, dot eyes, and no dithering. Everything else should look like it was drawn by the same hand.
- **Outline:** 1 art pixel, near-black (`#101010` to `#1a1626`), around every separate object. Inner lines may use a darker shade of the local colour.
- **Light** comes from the top left. Shadows are flat shapes, not gradients.
- **No anti-aliasing, no blur, no gradients, no glow effects baked into the PNG.** If something should glow or flicker, deliver it as animation frames.
- **Text in the art:** none that acts as a label for a world or a stop (see the rules in `README.md`). Small text that would really be there is fine: a school's name on its own building, numbers on auction lanes, a price on a screen.

## Viewpoint

The classic top-down RPG view, sometimes called three-quarter or oblique:

- The ground is seen from above.
- People, furniture and buildings are drawn from the front, with a little of their top showing.
- No vanishing point. Parallel lines stay parallel.
- "Up" the screen is forward in time and also "further away".

The character is drawn full height from the front (see the base image), so objects need to be tall enough to stand next to him. A desk comes to about his waist. A doorway clears his head.

## Pixel scale

There are two kinds of pixel in this project:

- An **art pixel** is one pixel of your PNG.
- A **screen pixel** is a CSS pixel on the visitor's device.

The site draws every art pixel as a square of 2 screen pixels on screens narrower than 900, and 3 screen pixels on wider screens. Nothing is ever scaled by a fraction, so your pixels stay crisp, as long as the art fits the sizes below.

| | Screen size | In art pixels |
|---|---|---|
| Phone | 375 × 812 | about 187 wide × 406 tall |
| Laptop | 1440 × 900 | 480 wide × 300 tall |

**Design for the phone first.** 187 art pixels across is all there is.

On wide screens the path and the stops stay inside a centred band 760 screen pixels wide, which is 253 art pixels. Outside the band there is only floor and scattered props, so each world needs enough of both to fill a wide screen without looking empty.

## The character's size

- The character is 25 × 63 art pixels.
- Each animation frame is 32 × 64, with the feet on the bottom row.
- On a phone he is 126 screen pixels tall, about 15% of the screen height.

Scale everything from him. If a car is 80 art pixels long, it is a bit longer than he is tall, which reads fine in this view. A real car would be about 150, which is most of a phone screen: too big. Shrink large things to keep them on screen, and keep small hand-held things true to size so they read.

## The space the path needs

The path is not just a line. It carries the coloured lanes for every gig running at that point in time, up to three on each side.

```
   25 art px      25 art px
 <----------->|<----------->
 lanes  lanes | lanes  lanes        the corridor: 50 art pixels wide
 . . .  trail bed (22 wide)  . . .
              ^ character walks the centre
```

- Keep a corridor **50 art pixels wide** clear of anything but floor, centred on the path.
- The path weaves between about 30% and 70% of the band's width, so a main stop always has room on one side.

## Canvas sizes

These are maximums. Smaller is fine. Bigger will not fit a phone.

| Piece | Max size (art px) | Notes |
|---|---|---|
| Main quest hero piece | 96 wide × 128 tall | Stands beside the path. Its near edge sits 28 art pixels from the centre of the path. |
| Side quest scene | 80 × 80 | Sits off the path on a short branch. Must carry its own ground: see below. |
| School front | 96 wide × 128 tall | Same slot as a main hero piece. |
| Large prop (car, truck, statue) | 90 wide × 48 tall | Placed by hand, a few per world. |
| Scatter prop (box, chair, plant) | 48 × 66 | Sprinkled around the floor by the engine. |
| Floor tile | 32 × 32 or 64 × 64 | Must repeat seamlessly in both directions. Opaque. |
| Wall strip | 32 wide × 16 tall | Repeats sideways. Sits on the boundary between two worlds. |
| Doorway | 40 wide × 16 tall | The gap in the wall where the path passes through. |
| Stop marker | 13 × 14 | The "!" (quest) and "★" (school) tags that float over a stop. |

### Side quests need their own ground

Side quests sit inside whatever world was running at the time, so a film set ends up beside a conference room and a tree lot beside a driveway. Draw each side quest as a small **self-contained diorama on its own base**: a patch of asphalt, a rug, a stage deck, a slab of backyard. That way it reads as its own little place wherever it lands. This is also what Slade asked for: a side quest does not take over the environment.

### Walking room

When a stop is tapped, the character walks over and stands next to it:

- At a main stop or a school, he stands 10 art pixels to that side of the path, level with the middle of the hero piece.
- At a side quest, he stands just outside the edge of the scene nearest the path, with his feet level with the bottom of the scene.

Leave that spot visually open. If the action needs him inside the scene (sitting in the chair, standing at the whiteboard), draw the action strip so he ends up there: see `02-character.md`.

## Colour

Each gig has a fixed colour, used for its lane, its marker and its title card. These lanes have to read on every floor.

| Gig | Colour | | Gig | Colour |
|---|---|---|---|---|
| Retail Arbitrage | `#ff5d5d` | | Background Actor | `#e879f9` |
| Car Flipping | `#ff9f43` | | CSC Security | `#fde047` |
| Donkey Duty | `#c3c5d4` | | Paratus Capital | `#ff8a65` |
| Crypto / NFT | `#f7c948` | | Private Client Writer | `#fbbf24` |
| Christmas Tree Place | `#3ecf6e` | | SAM Fulfillment | `#34d399` |
| Auction Lane Driver | `#ff7eb6` | | Apex Academy | `#22d3ee` |
| Notary | `#4da3ff` | | Relaysyn | `#a3e635` |
| Prompt Template Selling | `#c084fc` | | Confidential Engagement | `#f4f1e8` |
| Tutor | `#5eead4` | | Schools (markers only) | `#e0b03a`, `#f4f1e8`, `#ffd100` |

What that means for the art:

- **Floors should be mid to dark and low in saturation**, so bright lanes stand out. A bright yellow floor would swallow three of these.
- You may change the gig colours. If you do, keep any two gigs that run at the same time clearly different, and send the new list.
- The busiest stretch is August to September 2023, with five lanes at once: Car Flipping, Notary, Tutor, Background Actor, CSC Security.

UI colours, for anything that should sit comfortably beside the HUD and the cards: panel `#1d1b2e`, panel edge `#0d0c16`, text `#f4f1e8`, muted text `#b3afc9`, gold `#ffcd75`.

## File format

- PNG, 32-bit, transparent background (floor tiles are opaque).
- **Native size: one image pixel per art pixel.** A 96 × 128 hero piece is a 96 × 128 PNG.
- Animation is a single PNG with the frames side by side in one row, all the same size. Give the frame count and the speed in frames per second.
- No padding around the art beyond what the frame needs.

### If your tool cannot export true pixels

Image generators produce pixel-art-looking pictures at high resolution, often with pixels of slightly uneven size and soft edges. Those cannot be used as they are. Either redraw them on a real grid, or clean them up:

```bash
python3 tools/snap-to-grid.py big.png out.png --size 96x128
```

That resamples to the native size, removes the flat background, and writes an enlarged preview to check by eye. It is exact when the source is a clean whole-number upscale. With uneven generator output it needs `--size` or `--cell` and a careful look at the preview, and it will still lose detail that was never on a grid. Run `python3 tools/snap-to-grid.py --help` for the options.

Check every final file at native size before sending it: no stray semi-transparent pixels, no half-pixels, no colours that differ by one shade for no reason.
