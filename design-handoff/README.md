# Sladefolio: design handoff

For work on the running site, read [the implementation handoff](delivered.md) alongside this original design brief. It records the final bedroom, driveway, artwork, eight-frame walk cycles and scene-specific quest actions.

This folder is the brief for whoever illustrates and redesigns the world. Read this file first; the others go deeper.

## What the site is

Slade Mendoza's resume as a pixel-art world, meant to replace his LinkedIn resume at slademendoza.com. A visitor lands at the bottom of a tall page (the past) and scrolls up to the present. A pixel-art Slade walks a path as they scroll. Every job, business and school is a stop on that path. Tapping a stop makes him walk over, do something, and open a title card.

Slade's brief, in his words: "a journey but act as a resume that still shows a fun side of me, as i have worked a lot of random jobs throughout my life." And: "this needs to be the best possible site."

## What exists today

The site works end to end, with stand-in art:

- 12 worlds stacked top to bottom, holding 20 stops: 8 main quests, 9 side quests, 3 school checkpoints.
- The character follows the scroll, changes outfit in each world, and walks over to a stop when it is tapped.
- Overlapping gigs are colour coded: each one draws a coloured lane beside the path from its start date to its end date.
- Title cards, a plain resume page, a writings page and a contact dialog.

What is **not** real yet is everything you can see:

- Every building, prop and floor is a block shape drawn by code.
- The character is one front-facing pose (the image Slade supplied), recoloured per outfit. The walk is that pose bobbing. There are no side or back views.
- Each stop's "action" is a small hop.

Look at `reference/` for screenshots of the current build at phone size, and at `reference/character-base-x12.png` for the character.

To run it:

```bash
npm install
npm run dev
```

Then open http://localhost:4321. It lands at the bottom; scroll up.

## What you are being asked to do

1. **Illustrate the world.** All 20 stops, the floors, walls and props of each world, and the start and top of the page. See `03-worlds.md`.
2. **Animate the character.** A full walk sheet for each of the 20 outfits, and an action for each stop. See `02-character.md`.
3. **Bring the detail and the redesign.** Slade expects you to do better than this build on detail and design. `05-beyond-the-build.md` lists everything that could not be done here and every idea worth trying. Treat the current layout as a working draft.

## Rules Slade has set

These are his decisions. Change one only if he tells you to.

1. Scroll runs bottom to top. The bottom is the past, the top is the present.
2. The top of the page says "Slade Mendoza" in big pixel letters. Under it, exactly: "resumes are boring as fuck so i made this".
3. Modern pixel art. Not strict retro 8-bit.
4. **No labels in the world.** No room names, no captions next to landmarks. Titles appear only on the title cards.
5. The world is not mostly outdoors or nature. In his words: "We are going to avoid the world environment being totally outside and naturey, it can be anywhere."
6. Every world gets its own outfit.
7. Side quests are small. "Side quests dont need to induldge the entire environment."
8. Overlapping gigs are colour coded and shown on the pathway.
9. Tapping any stop makes the character walk over and do a short action before the card opens. A side quest's outfit is worn only while he is standing at that side quest.
10. School stops get title cards with benchmarks only.
11. No sound.
12. Contact links (email, LinkedIn, GitHub, X, YouTube) and the contact form stay small and subtle.
13. He asked for real brands and real places, not look-alikes: Supreme box logos, Pokémon cards, BMW E30 / E36 / E28, a 1972 orange VW Bug, Glen A. Wilson High School, Mt. San Antonio College, UCLA's Royce Hall and Bruin statue. If your image tool refuses one, draw the closest thing you can and tell him which ones you changed.
14. Photos inside title cards are undecided. Keep room for them; do not depend on them.

## Where you have freedom

Everything else: composition, palette, how rooms connect, how side quests sit beside the path, how the lanes look, the title card design, the HUD, the lettering. If a rule above blocks a better idea, raise it with Slade instead of working around it.

## The files in this folder

| File | What it covers |
|---|---|
| `01-art-direction.md` | Style, viewpoint, pixel scale, canvas sizes, the space the path needs |
| `02-character.md` | The character, the walk sheet format, all 20 outfits, the action for each stop |
| `03-worlds.md` | Every world and stop: Slade's own description, suggested detail, animation |
| `04-asset-checklist.md` | Every file to produce, with name, size and frame count |
| `05-beyond-the-build.md` | What could not be done here, known rough edges, redesign ideas |
| `06-how-art-plugs-in.md` | How the code picks up each kind of file, and which hooks are not built yet |
| `reference/` | Screenshots of the current build and the character base image |

## How to deliver

- True pixel art: one image pixel per art pixel, PNG, transparent background, no anti-aliasing. `01-art-direction.md` has the detail and a helper script for cleaning up generator output.
- Put files in `public/art/` using the names in `04-asset-checklist.md`. If you cannot write to the project, send a zip with the same folder layout.
- Send work in this order so it can be checked early: one world end to end (floor, hero piece, props, the outfit sheet, the action), then the rest.

## Questions to take to Slade

Things only he can answer, which would change the art:

1. What should the very start of the path show? Today it is a patch of grass with a signpost. He has not described it.
2. Does he look different at the start? Retail arbitrage began in 2018, roughly age 14 if he was 16 when car flipping started in 2020. A younger, shorter sprite for the first world or two is an option.
3. Reference photos: the cars he actually flipped, the townhouse, his desk setups, the tree lot, any set photos. The more real detail, the better the scenes.
4. Background Actor: which costumes should the wardrobe change cycle through?
5. Relaysyn: what was it, and who is on the other side of the laptop-for-cash handoff?
6. Confidential Engagement: is there anything at all the building may hint at?
7. Mt. San Antonio College: which building or sign should stand for "the school front", and which school colours to use.
8. What "SAM" in SAM Fulfillment stands for, if it should show on a box or a truck.
9. Whether Relaysyn should be promoted from side quest to main quest. He labelled it a side quest; it ended in a $10,000 acquisition.
