# The character

## The base

Slade supplied one image of himself as a pixel character. It is in this folder:

- `reference/character-base-25x63.png`: at native size, 25 × 63 art pixels.
- `reference/character-base-x12.png`: enlarged, to look at.

What it shows: spiky dark-brown hair, tan skin, dot eyes, an open smile, a black hoodie with a front pocket, grey jeans, black and white sneakers, a 1-pixel black outline. Facing the viewer, arms at his sides.

This is the only pose that exists. It was lifted from a phone screenshot of a generated image, so its pixel grid is slightly uneven. **Redrawing it cleanly on a true grid is the first job**, keeping the proportions and the face, because every other sheet is built from it.

## What the site does with him

- He follows the scroll along the path. Scrolling up walks him up the screen, so the **back view is the one visitors see most**.
- When the visitor stops, he turns to face them and idles.
- The path bends, so he also walks left and right.
- Crossing into a new world, his outfit swaps with a quick flash.
- When a stop is tapped he walks to it, plays that stop's action, and the title card opens. The action keeps looping behind the card. When the card closes he walks back to the path.

## Walk sheet format

One PNG per outfit.

- **128 × 256 art pixels**: 4 columns × 4 rows of 32 × 64 frames.
- Rows, top to bottom: **facing down** (toward the viewer), **facing left**, **facing right**, **facing up** (back to the viewer).
- Columns, left to right: stand, step with one foot, stand, step with the other foot. The site cycles through them as he moves, one frame per 9 art pixels walked.
- In every frame: feet on the bottom row of the frame, body centred left to right, nothing outside the frame.
- Column 1 of the "facing down" row is also the idle pose.
- Transparent background.

Keep his height and head size identical across all 20 sheets, so the outfit swap does not make him jump.

If four walk frames feel stiff, six or eight are possible, but say so first: the frame count is a setting in the code (`SHEET_COLS` in `src/scripts/pixelart.ts`) and it applies to every sheet.

## The 20 outfits

Rows 2 and 12 are Slade's own words. The rest were proposed to him and he did not ask for changes. The colours are the ones the stand-in uses; treat them as a starting point.

| # | Outfit id | Worn at | Outfit | Stand-in colours |
|---|---|---|---|---|
| 0 | `me` | The start of the path, and Relaysyn | The base look: plain black hoodie, grey jeans. At Relaysyn, with a laptop under one arm | as drawn |
| 1 | `retail` | Retail Arbitrage | Oversized hoodie, joggers, clean sneakers, shoebox under one arm | top `#c8372d`, bottom `#4a4e5a` |
| 2 | `cars` | Car Flipping | Coveralls with oil stains | `#2f4b7c` |
| 3 | `donkey` | Donkey Duty | Dusty T-shirt, work jeans, boots, gloves, ear protection | top `#a39884`, bottom `#3f4f6b`, boots `#6b4a2b` |
| 4 | `crypto` | Crypto / NFT Trading | Hoodie, pajama pants, headset | top `#5b4b8a`, bottom `#6f9fd0` |
| 5 | `xmas` | Christmas Tree Place | Flannel, beanie, work gloves | top `#b8323a`, beanie `#2f7d3b` |
| 6 | `highschool` | Glen A. Wilson High School | Burgundy cap and gown, gold stole | gown `#7b1e2b`, stole `#e0b03a` |
| 7 | `auction` | Auction Lane Driver | Polo, hi-vis vest, lanyard badge | polo `#f4f1e8`, vest `#d8f032`, bottom `#b89b6a` |
| 8 | `notary` | Notary and Loan Signing | Button-up, slacks, blazer, notary stamp in hand | blazer `#27324a`, shirt `#f4f1e8`, bottom `#3a3f4b` |
| 9 | `prompts` | Prompt Template Selling | T-shirt, sweats, socks | top `#8fb7c9`, bottom `#8a8f99` |
| 10 | `tutor` | English and Economics Tutor | Crewneck, tutor lanyard, marker in hand | top `#3f7d6a` |
| 11 | `actor` | Background Actor | Street clothes going into the tent, a costume coming out. First proposal: a trench-coat detective | coat `#b08a57` |
| 12 | `csc` | CSC Security Guard | Yellow polo with navy sleeves, black pants, radio | body `#f6d32d`, sleeves `#1f2a52`, bottom `#15151c` |
| 13 | `mtsac` | Mt. San Antonio College | Mt. SAC shirt, backpack | school colours not confirmed |
| 14 | `paratus` | Paratus Capital | Dress shirt, fleece vest, slacks | shirt `#dfe6f0`, vest `#2c3a55`, bottom `#4b5563` |
| 15 | `ucla` | UCLA | Blue and gold hoodie, backpack. Then cap and gown at graduation | hoodie `#2774ae`, gold `#ffd100` |
| 16 | `writer` | Private Client Writer | Knit sweater, pen behind the ear, coffee mug | top `#a8744f` |
| 17 | `sam` | SAM Fulfillment | T-shirt, shorts, tape gun on the belt | top `#e8e3d6`, bottom `#5a6b4f` |
| 18 | `apex` | Apex Academy | Polo, headset | top `#2aa198` |
| 19 | `confidential` | Confidential Engagement | All black, sunglasses, a redaction bar where a name tag would be | `#0d0d12` |

That is 20 sheets. Two optional extras: a `ucla-grad` sheet in cap and gown for the top half of the UCLA world, and more costumes for the Background Actor wardrobe change.

Things the stand-in cannot show and the real sheets should:

- Props that belong to the outfit and are carried while walking: the shoebox, the notary stamp, the marker, the backpack, the mug, the laptop.
- Real silhouette changes: shorts, coveralls, a gown that hides the legs, a beanie, a mortarboard, a hi-vis vest, sunglasses.
- Oil stains, concrete dust, and other wear that tells the job.

## Actions: one per stop

When he arrives at a stop he plays its action once, then it loops while the card is open.

**Format:** one PNG per stop, a single row of frames.

- Frames are **48 × 64** art pixels by default. A wider frame is fine when the action needs a prop or a partner (say so, the width is a setting per stop).
- His feet are on the bottom row and he is centred, the same as in the walk sheet, so he does not jump when the action starts.
- 4 to 12 frames. Give the speed in frames per second. One pass should take between half a second and two seconds.
- Draw him in that stop's outfit.
- If the action moves him into the scene (into a chair, behind a table), draw the scene parts he overlaps into the frames, or deliver the scene as two layers. See `06-how-art-plugs-in.md`.

Where Slade described the action himself, his words are quoted. The rest are suggestions.

| Stop | Action |
|---|---|
| Retail Arbitrage | Scans a shoebox with his phone, then adds it to a stack that wobbles |
| Car Flipping | Slides out from under a car on a creeper, wipes his hands on a rag |
| Donkey Duty | Slade: "use drillhammer to break apart concrete, shovel away on wheel barrels, smooth out concrete as well." Three beats: jackhammer shaking, shovel into the wheelbarrow, trowel across wet concrete |
| Crypto / NFT Trading | Sits and types; a green candle makes him pump a fist, a red one drops his head |
| Christmas Tree Place | Slade: "haul trees on top of cars and tie them." Lifts a tree overhead onto a car roof, loops twine, pulls it tight |
| Glen A. Wilson High School | Throws the cap |
| Auction Lane Driver | Gets in a car and rolls it through a lane while the price on the screen ticks up |
| Notary | Flips a page, points at the signature line, brings the stamp down |
| Prompt Template Selling | Slade: "me walking to go lounge in chair on my laptop when the side quest is clicked." Walks to the chair, leans back, opens the laptop |
| Tutor | Draws a supply and demand cross on the whiteboard, then underlines a sentence |
| Background Actor | Slade: "holding tent, wardrobe change." Walks into the tent in street clothes, comes out in costume, takes a mark in the background of the shot |
| CSC Security Guard | Stands at the barricade with arms crossed, scans left and right |
| Mt. San Antonio College | Holds up a transfer letter |
| Paratus Capital | Types; cells in the spreadsheet light up in a cascade |
| UCLA | Throws the cap in front of Royce Hall |
| Private Client Writer | Types, tears out a page, lobs the paper ball at the bin |
| SAM Fulfillment | Tapes a box shut, slaps on a label, tosses it onto the outgoing stack |
| Apex Academy | Presents to the video grid; a slide advances and hands go up |
| Relaysyn | Slade: "the sale of just handing a laptop in exchange for cash." Hands over the laptop, takes the stack of cash |
| Confidential Engagement | Puts on the sunglasses; a black bar slides across him |

## Smaller touches worth drawing

- An idle animation of two to four frames (breathing, a blink) for the "facing down" stand pose. Today the idle is the whole sprite moving one pixel.
- A turn frame between facing up and facing down, so stopping does not snap.
- A one-frame "outfit change" puff or spin to replace the white flash.
