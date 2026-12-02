# Sladefolio

Slade Mendoza's resume as a pixel-art world. A visitor lands at the bottom of the page (the past) and scrolls up to the present while a pixel-art Slade walks the path. Every job, business and school is a stop; tapping one opens its title card.

Built with [Astro](https://astro.build). The site will live at slademendoza.com.

## Run it

```bash
npm install
```

```bash
npm run dev
```

Then open http://localhost:4321.

## Where things are

| Path | What it is |
|---|---|
| `design-handoff/` | **The brief for illustrating and redesigning the world. Start with its README.** |
| `src/data/journey.ts` | Every world and stop: dates, colours, positions, outfits. The world and the resume are both built from it. |
| `src/data/site.ts` | Name, tagline, contact links. |
| `src/scripts/world.ts` | The engine: path, colour-coded lanes, character, tapping a stop. |
| `src/scripts/pixelart.ts` | Stand-in art drawn by code, and the list of real art that replaces it. |
| `src/content/writings/` | Writings, as Markdown files. |
| `public/art/` | Finished art. |
| `tools/snap-to-grid.py` | Turns an upscaled pixel-art image into true pixels. |

## Status

The world works end to end with stand-in art. Real illustration, the character's walk sheets and the title card copy are still to come.
