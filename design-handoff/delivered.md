# Continue the illustrated world

The site has 12 worlds, 20 interactive stops, an action for every stop and 21 outfits including UCLA graduation. Use this guide for the implemented version. The [original handoff](README.md) preserves Slade’s brief and sketches from the earlier prototype.

## Slade’s art direction

Build the environments into one continuous, flat RPG map. Align floors, thresholds and furniture with the scrolling path. Show the front and a little of the top of each object, with parallel edges, consistent pixel scale and light from the upper left. Slade’s supplied [character](reference/character-base-x12.png) anchors the proportions and detail. Keep the face and hair recognizable across outfits. Draw each job’s silhouette and equipment, including mechanic’s coveralls, graduation robes, SAM shorts and its belt-mounted tape gun.

- Start in Slade’s bedroom with stacks of Nike and Jordan shoeboxes and Pokémon cards. A central runner lines up with the path into the stockroom.
- The driveway features E30 and E36 BMWs, an E28 from the original brief, and the **orange 1974 VW Bug** Slade confirmed. The car PNGs live in `public/art/worlds/driveway/large/`.
- At the present-day stop, Slade stands on a paved plaza beside a low brick-and-stucco office with frosted doors and a redacted plaque. The blue sky and distant foothills sit above the trail. The clouds stay overhead because he is still reaching for the sky.
- Build life into each place through its people, tools and movements. Keep side quests compact, on their own ground. The route runs from the past at the bottom to the present at the top. Coloured lanes show which jobs overlap.
- Keep world titles inside their cards. School cards show benchmarks. Preserve the silent map, the small contact links and the exact summit tagline in `src/data/site.ts`.

## Chronology and school eras

Use the dates in `src/data/journey.ts` for map stops, active work, cards and the résumé. A job gets one interactive landmark at its start. Its coloured lane ends on the timeline when the job ends. School attendance paints a continuous campus path through the work scenes, with a school name beside the HUD date. A school has one interactive landmark, at graduation.

| School setting | Entry | Graduation checkpoint |
| --- | --- | --- |
| Glen A. Wilson | August 2018, with Retail Arbitrage | May 2022, burgundy cap and gown |
| Mt. SAC | August 2022, with Notary | June 2024, graduation and transfer |
| UCLA | September 2024, when Paratus ends and Private Client Writer starts | June 2026, black cap and gown with a blue and yellow sash |

SAM Fulfillment starts during UCLA in October 2024 and ends in March 2026. At commencement, Notary and Private Client Writer are active. Apex Academy opens at the next June landmark. Concrete Demolition has only a documented year, 2020. Keep its card and path date at year precision.

## Where to edit

| Change | Source |
| --- | --- |
| World order, dates, copy, colour, outfit, path and stop position | `src/data/journey.ts`. A stage’s `y` increases from bottom to top. Main stops and schools bend the trail. Side stops sit off it. |
| Start room | Edit the furniture PNGs in `public/art/worlds/spawn/large/` and their footpoints, frame dimensions and responsive placement in `src/components/Bedroom.astro`. |
| Present-day horizon | `src/components/SummitSky.astro` places the overhead cloud banks and foothills drawn by `tools/art/summit_sky.py`. The endpoint sets `--summit-feet` so the skyline clears Slade at each viewport size. Keep clouds out of the floor texture and ground-level prop scatter. |
| Main landmarks and schools | `src/data/hero-art.ts` maps each landmark’s sprite ID to `public/art/worlds/<world>/hero.png`, including frame height and speed. Edit the base painting in `tools/art/sources/landmarks/` and its four-frame motion in `tools/art/landmarks.py`. |
| Side scenes | `tools/art/side.py` paints the animated dioramas and their clean performance backdrops. `src/data/side-art.ts` maps each landmark’s sprite ID to `public/art/side/<stop>.png`. |
| Furniture, people, floors, walls and doors | `tools/art/scenery.py` paints the sprites and writes `src/data/scenery-art.ts`. Change `LAYOUT` for preferred decor positions and scatter counts per phone screen. |
| Quest actions | `tools/art/actions.py` writes the performance strips and `src/data/action-art.ts`, keyed by **stop ID**. `tools/art/side_actions.py` positions side-quest performances against their dioramas. |
| Path materials and coloured lanes | `src/scripts/trail-art.ts` selects the surface by world ID. `src/scripts/world.ts` draws the path geometry, lane lengths and branches. |
| HUD, title cards and page chrome | `src/components/Hud.astro`, `src/components/QuestCard.astro`, `src/styles/world.css`, `src/styles/global.css`, and `public/art/ui/`. |
| Messages preview | `render_share_card()` in `tools/art/ui.py` paints `public/og-image.png` at 1200 × 630. Keep Slade, his name and “resumes are boring af so I made this” inside the central square. `src/layouts/Base.astro` supplies the production Open Graph tags. The in-world tagline is in `src/data/site.ts`. |

## Pixel and animation contracts

PNG dimensions below are native art pixels. A horizontal strip’s full width equals the frame width times its frame count. Use hard-edged RGBA pixels, with opaque floor tiles and transparent scenery. Keep the default frame readable by itself for visitors using reduced motion.

| Art | On-disk layout | Playback |
| --- | --- | --- |
| Walk | `public/art/character/<outfit>.png`, **256 × 256**, eight columns by four rows of 32 × 64. Rows are down, left, right and up. Centre the body and anchor stance feet to the bottom. | Gait advances with travel distance. The up row shows Slade from behind, with alternating heel lift and visible sole tread. |
| Idle | `public/art/character/idle/<outfit>.png`, **96 × 64**, three front-facing frames. | The engine times the relaxed pose, breath and blink separately. |
| Action | `public/art/actions/<stop>.png`, 64 high. The garage has twelve frames and the other stops have ten. Read `frameW`, `frames` and `fps` from `action-art.ts`. | Each plays once on arrival. Loops continue behind the card unless `holdLast` is set. The garage holds the mechanic's standing pose until departure. |
| Landmark | Main and school pieces are 96 wide per frame. Side scenes are 80 wide per frame. | Four frames at 3–4 fps for landmarks, six frames at 5 fps for side scenes. Exact dimensions and timing are in their manifests. |
| Scenery | `public/art/worlds/<world>/` holds 64 × 64 floors, 32 × 16 wall strips and 40 × 16 doorways where applicable. Furniture lives in `props/` and `large/`. | `sceneryArt` provides dimensions and optional frame count and speed for each piece. |

`src/pages/index.astro` mounts the stage sections, quest buttons, trail and player. `src/scripts/pixelart.ts` combines the sprite manifests and defines the walk-sheet grid. `world.ts` reads the markup, sizes and snaps sprites, places furnishings around the trail and keeps a 25-art-pixel clearance on either side. Nearby stages preload their wardrobe and actions. A stop tap follows the trail, takes the branch, plays the action and opens the card. Closing the card walks Slade back. Reduced motion opens the card immediately. Side-quest clothing appears at the stop and the world outfit returns on departure. The UCLA student outfit appears between work scenes during enrollment. The `ucla-grad` outfit begins at the June 2026 graduation pin and is used in the cap-toss action.

For a seated action or a character working at a counter, set `action.anchor` to the footpoint in native pixels measured from the landmark’s top left. Use `action.approachScale` when Slade enters a smaller diorama. The walk interpolates to the scale of the drawn performance. An optional `action.scene` supplies a single same-size backdrop while he performs. This lets an action supply the moving prop or person once. Side quest backdrops live in `public/art/side/active/`.

At the garage the approach and departure use the mechanic’s walking cadence. The performance begins and ends with the left-facing walk pose on the same sole mark. The creeper rolls as Slade lowers onto it, works below the bumper and gets up. Keep the bumper mask registered to the BMW when changing the garage or action art.

On a phone, a tap brings the performance area into view. A direct quest link shows the performance before opening its card when motion is enabled. The player counts visible animation time so a stalled frame cannot skip the performance. Scrolling the station out of view cancels a visit. The **Motion** control above the quest counter follows the device setting until the visitor chooses a preference for this site. Every quest card has a **Replay animation** button that plays the action once, including for visitors who prefer reduced motion.

Card header art is 160 × 64 per stop at `public/art/ui/card/<stop>.png`. The summit flag is a six-frame 36 × 50 strip at 5 fps in `src/data/ui-art.ts`. The map renders native art at 2 CSS pixels per art pixel below 900 px, and 3 at 900 px and up, with whole-number sizing for tight spaces.

## Make and verify a change

Astro serves the PNGs in `public/art/` directly. To change Slade’s gait or outfit construction, edit `tools/art/character.py`. Re-render the character and actions together so the performances inherit changes to Slade’s face, clothes and limbs. The authoring commands use Python 3 and Pillow. Rebuild in dependency order after editing any source art you need.

```sh
python3 tools/art/character.py
python3 tools/art/scenery.py
python3 tools/art/summit_sky.py
python3 tools/art/landmarks.py
python3 tools/art/side.py
python3 tools/art/actions.py
python3 tools/art/ui.py
```

Shared pose and prop drawing for the stop animations lives in `tools/art/action_drawing.py`. The side-scene pass also writes foreground masks under `tools/art/sources/side-front/`. The UI pass uses the latest scenes and outfits to regenerate the card headers, summit lettering, interface icons, flag and share image. Include updated manifests with their PNGs. Then check and preview the site.

```sh
npx astro check
npm run build
npm run dev -- --background
```

On a phone-width viewport, scroll up from the bedroom and inspect the rear shoes through a turn. Reverse direction, pause for an idle, cross an outfit boundary, and open and close a side quest. Check that the prop, Slade’s feet and the landmark share the same floor, and that the lanes remain visible. Repeat on desktop and with reduced motion enabled.
