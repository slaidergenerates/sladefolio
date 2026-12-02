# Sladefolio

Slade Mendoza's resume as a pixel-art world. A visitor lands at the bottom of the page (the past) and scrolls up to the present while a pixel-art Slade walks the path. Every job, business and school is a stop; tapping one opens its title card.

Built with [Astro](https://astro.build). The site will live at slademendoza.com.

## Run it

```bash
npm install
```

```bash
npm run dev -- --background
```

Open [the local site](http://localhost:4321/#start) to begin in the bedroom.

## Where things are

| Path | What it is |
|---|---|
| `design-handoff/` | **The brief for illustrating and redesigning the world. Start with its README.** |
| `src/data/journey.ts` | Every world and stop: dates, colours, positions, outfits. The world and the resume are both built from it. |
| `src/data/site.ts` | Name, tagline, contact links. |
| `src/scripts/world.ts` | The engine: path, colour-coded lanes, character, tapping a stop. |
| `src/scripts/pixelart.ts` | Native sprite registry, frame geometry and pixel-grid helpers. |
| `src/content/writings/` | Writings, as Markdown files. |
| `public/art/` | Finished art. |
| `tools/snap-to-grid.py` | Turns an upscaled pixel-art image into true pixels. |

## Status

The illustrated world, wardrobe, walk cycles and stop performances are implemented. For current art locations and editing conventions, read [the implementation handoff](design-handoff/delivered.md). Title-card text and contact details are maintained separately in the journey and site data.
