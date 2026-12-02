# Beyond the build

What could not be done in this build, where it is rough, and what would make it better. Slade asked for this list so the designer can take it further.

Nothing here is approved by Slade unless it says so. They are suggestions.

## 1. What could not be done here

The site was built by a coding assistant that cannot draw. Everything visual is a stand-in.

| Area | What exists | What it needs |
|---|---|---|
| Buildings and props | Flat blocks made of rectangles | Real pixel art with the detail Slade described for each stop |
| Character | One front pose, recoloured per outfit | A proper sheet per outfit: four directions, real walk frames, real silhouettes |
| Walking | The front pose bobbing, with one foot lifted | A walk cycle. The back view matters most, because visitors scroll up |
| Back view | The front pose with the face painted over in hair colour | A drawn back view |
| Side views | None: he faces the viewer while walking sideways | Left and right profiles |
| Outfits | Colour swaps on the same hoodie shape | Different clothes: shorts, coveralls, gown, beanie, vest, sunglasses, carried props |
| Stop actions | A small hop | A drawn action per stop |
| Rooms | A floor colour with a simple pattern, plus scattered props | A room that reads as that place at a glance |
| Walls | A flat coloured band with a gap for the path | Drawn walls, doorways, windows, side walls |
| Ambient life | One animation: coins popping out of the crypto monitors | People, vehicles and machines doing things in every world |
| Lanes | Thin coloured lines | A designed treatment: see section 4 |
| Title cards | Text on a dark panel | Illustration, icons, a layout with character |
| Lettering | A web font for "Slade Mendoza" | Custom pixel lettering |
| The start | Grass and a signpost | A real first scene |

## 2. Rough edges in the current build

Known problems, so nobody mistakes them for decisions.

1. **Side quests sit on the wrong floor.** A film set and a concert are standing on conference-room carpet, because side quests live inside whichever world was running then. Giving each its own base fixes most of it. A better structural idea is in section 3.
2. **The Conference Room is three screens of carpet** with one hero piece. It is long because four side quests happened during that job.
3. **Two pixel sizes are mixed.** The character is drawn at one art pixel per pixel; the stand-in props are three times chunkier. Real art at the sizes in `01-art-direction.md` removes this.
4. **Hero stand-ins are slightly too wide for a phone**, so the site shrinks them by an uneven factor and their pixels go soft. Real art that respects the 96-pixel maximum will not be shrunk.
5. **Room edges are abrupt.** Outdoor worlds meet with a ragged line; indoor ones with a flat wall band. Nothing suggests how one place leads to the next.
6. **The character cannot go behind anything.** He is always drawn on top of the scenery, so scenes have to keep his route clear. Foreground layers would fix this: see `06-how-art-plugs-in.md`.
7. **Branch lines cross the path.** The dotted line from a side quest to its lane sometimes runs across the trail to reach a lane on the far side.
8. **Time is not to scale.** Stops are spaced by what fits, not by how long things lasted, so a one-month gig and a four-year gig can look similar until you follow their lanes.
9. **The path is a translucent dark stripe.** It works on every floor and belongs to none of them.
10. **The colour key is the only place a lane gets a name.** With world labels removed, a visitor learns what a colour means from the small legend in the corner or by opening the card.
11. **Card copy is draft.** Slade is writing the real text after the build.
12. **Contact links are empty** and the contact form is not connected to anything yet.

## 3. Rethinking how the world is put together

Bigger ideas. Any of these would mean layout changes in the code, which is fine.

1. **A hallway with rooms off it.** Treat the path as a corridor through a building. Main quests are the rooms it passes through. Side quests are smaller rooms seen through doorways or windows along the corridor wall. That solves the wrong-floor problem and matches "not all outdoors".
2. **Side quests as pocket worlds.** Each side quest as a snow globe, a shipping container diorama, a stage set on wheels, a framed painting you can step into, or a monitor showing the scene. One repeated device would make side quests instantly recognisable.
3. **Thresholds between worlds.** A roll-up door from the stockroom onto the driveway, school gates, a lift from the conference floor to the office, a campus arch, a screen you walk into for the virtual classroom, a ladder into the clouds for the top.
4. **Let the long jobs change the room over time.** The notary years could move through several signings: a conference room, a kitchen table, a title office, his car between appointments. He chose "conference room signing", so check before widening it.
5. **Time of day as the years pass.** Dawn at the start, midday through college, night for the writing desk, sunrise at the top. Lighting would give the long scroll a rhythm.
6. **Make scale tell the story.** The stockroom can be cramped and overfull, the townhouse absurdly outgrown by its boxes, the confidential building vast and blank.
7. **A different layout on wide screens.** On a laptop there is unused width either side of the 253-art-pixel band. It could carry the room's side walls, a second layer of scenery, or a timeline rail.

## 4. The path and the lanes

Slade asked for overlapping gigs to be colour coded and shown on the pathway. The current answer is thin parallel lines. Options:

1. **Materials instead of lines.** Each lane as coloured floor tape, a painted stripe, a cable, a garden hose, a strip of carpet, a ribbon. The material could change with the world.
2. **A start and an end for each lane.** A small object where a gig begins (a key, a stamp, a clapperboard) and a flag, a tied knot or a full stop where it ends.
3. **Lanes that braid.** When a gig starts, its lane peels off the stop and joins the bundle; when it ends, it peels away and stops at a marker. Like tracks in a rail yard.
4. **Footprints or tyre tracks** for some gigs: tyre tracks for car flipping, pallet-jack lines for SAM Fulfillment.
5. **Icons instead of a text legend.** A tiny icon per gig, shown on its lane cap and in the corner key, would keep the world free of words.
6. **A year rail.** A slim strip at the edge of the screen showing the years, with a dot for where he is. This would replace the small date chip.
7. **The trail surface.** Worn carpet, scuffed concrete, a painted walkway, a red carpet on the film set: let each floor show the path in its own material.

## 5. Character and animation

1. A real idle: breathing, a blink, looking around, checking his phone after a few seconds.
2. A turn frame so stopping and starting do not snap.
3. Walking pace that matches scroll speed: a jog when the visitor flicks fast.
4. Outfit changes with a moment of their own: a spin, a puff, stepping behind a locker or through a doorway and coming out changed.
5. He reacts to what he passes: glances at the cars, ducks under the stage lights, shields his eyes in the clouds.
6. A younger sprite for the first world or two, if Slade wants it.
7. Other people: customers, borrowers, students, a film crew, a concert crowd, neighbours, an auctioneer. The current world has no one else in it.
8. Things that respond to a tap without opening a card: a car's headlights flash, a box falls off a stack, the bear statue gets a party hat. No sound, so every reaction is visual.

## 6. Title cards

The card is where the resume content lives. Today it is a heading, a date line and paragraphs on a dark panel.

1. A header illustration per stop, or a close-up crop of its scene.
2. A frame that changes with the kind of stop: a quest scroll for main quests, a sticky note or ticket stub for side quests, a diploma for schools, a redacted memo for the confidential one.
3. The gig's colour used with intent: a tab, a wax seal, a ribbon.
4. "Loot" (skills learned) as small item icons, like an inventory.
5. A stat line: dates, role, one number that matters.
6. A place for photos that looks deliberate when empty, since Slade has not decided on photos.
7. How the card opens: unrolls, drops in, slides up like a game dialogue box.
8. The school cards show benchmarks only. Design those as a short checklist or a row of badges.

## 7. Interface

1. The top bar (name, Writings, Resume, Contact) is three plain chips. It could look like a game menu.
2. The quest counter ("Quests 3/20") could be a row of pips, a stamp card, or a strip of collected items.
3. The scroll hint at the start is a text panel. A hand-drawn arrow or a short animation would do the job without words.
4. A finish at the top: something happens when he reaches the flag, or when all 20 cards have been opened.
5. A way to jump to a year or a stop for a recruiter in a hurry. A plain resume page already exists for that reader; a mini-map would be the playful version.
6. The Writings and Resume pages are plain reading pages. They should feel like part of the same world without getting harder to read.
7. Loading: a short pixel loading state so the first paint is not an empty floor.

## 8. The two ends of the page

1. **The start** needs a real scene and a reason to scroll up. See the questions in `README.md`.
2. **The top** carries his name, the tagline and the contact links. The links must stay small and subtle, which is Slade's rule. The name can be as big and as designed as you like.
3. The flag at the end of the path could be something more personal.

## 9. Guardrails

Whatever changes, keep these working.

1. **Phones first.** 187 art pixels across. Test every scene at that width.
2. **Weight.** Aim for under 2 MB of art in total. Pixel art PNGs are small; long animation strips are what add up.
3. **Reduced motion.** Visitors who ask their device for less motion get no animation. Every scene has to read from its first frame alone.
4. **Readable without the art.** Screen readers get each stop's kind, name and dates, and the title cards. Do not put resume content only in a picture.
5. **Contrast.** Lanes, markers and the character have to stay visible on every floor.
6. **No sound.** Slade's rule.
