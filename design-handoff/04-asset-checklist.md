# Asset checklist

Every file to produce, where it goes, and its size in art pixels (one image pixel per art pixel). All PNG with a transparent background unless noted. Sizes marked "max" may be smaller.

Animated files are one row of equal frames. Record the frame count and frames per second for each in `design-handoff/delivered.md` when you deliver, like this:

```
side/crypto-nft.png      frames 6   fps 8
actions/notary.png       frames 8   fps 10   frame width 48
```

## 1. Character walk sheets: 20 files

`public/art/character/<outfit-id>.png`, each **128 × 256** (4 × 4 frames of 32 × 64).

- [ ] `me.png`
- [ ] `retail.png`
- [ ] `cars.png`
- [ ] `donkey.png`
- [ ] `crypto.png`
- [ ] `xmas.png`
- [ ] `highschool.png`
- [ ] `auction.png`
- [ ] `notary.png`
- [ ] `prompts.png`
- [ ] `tutor.png`
- [ ] `actor.png`
- [ ] `csc.png`
- [ ] `mtsac.png`
- [ ] `paratus.png`
- [ ] `ucla.png`
- [ ] `writer.png`
- [ ] `sam.png`
- [ ] `apex.png`
- [ ] `confidential.png`
- [ ] Optional: `ucla-grad.png`

## 2. Actions: 20 files

`public/art/actions/<stop-id>.png`, one row of 4 to 12 frames, each **48 × 64** unless a wider frame is agreed.

- [ ] `retail-arbitrage.png`
- [ ] `car-flipping.png`
- [ ] `donkey-duty.png`
- [ ] `crypto-nft.png`
- [ ] `christmas-trees.png`
- [ ] `high-school.png`
- [ ] `auction-lane-driver.png`
- [ ] `notary.png`
- [ ] `prompt-templates.png`
- [ ] `tutor.png`
- [ ] `background-actor.png`
- [ ] `csc-security.png`
- [ ] `mt-sac.png`
- [ ] `paratus-capital.png`
- [ ] `ucla.png`
- [ ] `private-client-writer.png`
- [ ] `sam-fulfillment.png`
- [ ] `apex-academy.png`
- [ ] `relaysyn.png`
- [ ] `confidential.png`

## 3. Hero pieces: 11 files

`public/art/worlds/<world-id>/hero.png`, max **96 × 128**. A row of frames if animated.

- [ ] `stockroom/hero.png`: the shelving bay (Retail Arbitrage)
- [ ] `driveway/hero.png`: the open garage (Car Flipping)
- [ ] `highschool/hero.png`: Glen A. Wilson High School front
- [ ] `conference/hero.png`: the signing table (Notary)
- [ ] `mtsac/hero.png`: Mt. San Antonio College front
- [ ] `office/hero.png`: the analyst's desk (Paratus Capital)
- [ ] `ucla/hero.png`: Royce Hall
- [ ] `desk/hero.png`: the writing desk (Private Client Writer)
- [ ] `townhouse/hero.png`: the townhouse (SAM Fulfillment)
- [ ] `classroom/hero.png`: the video grid (Apex Academy)
- [ ] `summit/hero.png`: the redacted building (Confidential Engagement)

## 4. Side quest dioramas: 9 files

`public/art/side/<stop-id>.png`, max **80 × 80**, each on its own ground. A row of frames if animated.

- [ ] `donkey-duty.png`
- [ ] `crypto-nft.png` (animated: coins popping out of the three screens)
- [ ] `christmas-trees.png` (animated: lights)
- [ ] `auction-lane-driver.png` (animated: price ticking, auctioneer)
- [ ] `prompt-templates.png`
- [ ] `tutor.png`
- [ ] `background-actor.png`
- [ ] `csc-security.png` (animated: stage lights)
- [ ] `relaysyn.png`

## 5. Floors: 12 files

`public/art/worlds/<world-id>/floor.png`, **32 × 32** or **64 × 64**, opaque, seamless.

- [ ] `spawn/floor.png`
- [ ] `stockroom/floor.png`: sealed concrete
- [ ] `driveway/floor.png`: driveway concrete
- [ ] `highschool/floor.png`: plaza pavers
- [ ] `conference/floor.png`: office carpet
- [ ] `mtsac/floor.png`: campus brick
- [ ] `office/floor.png`: office carpet, different from the conference room
- [ ] `ucla/floor.png`: brick paving
- [ ] `desk/floor.png`: wooden boards
- [ ] `townhouse/floor.png`: residential street
- [ ] `classroom/floor.png`: dark grid
- [ ] `summit/floor.png`: sky

A second floor tile per world for variety (a rug, a painted line, a patch of oil stains) is welcome. Name it `floor-2.png` and say where it should appear.

## 6. Walls and doorways: 4 rooms

For the four indoor rooms: `stockroom`, `conference`, `office`, `desk`.

- [ ] `public/art/worlds/<world-id>/wall.png`: **32 × 16**, repeats sideways. The far wall of the room, seen face on.
- [ ] `public/art/worlds/<world-id>/door.png`: **40 × 16**. The opening the path passes through.
- [ ] Optional `wall-near.png`: **32 × 6**. The near wall of the room, seen from behind as a thin cap.

## 7. Large props, placed by hand

`public/art/worlds/<world-id>/large/<name>.png`, max **90 × 48** (a tall one may go to 48 × 90).

- [ ] `stockroom/large/pool-box.png`: the above-ground pool in its box
- [ ] `stockroom/large/hand-truck.png`
- [ ] `driveway/large/vw-bug-1972-orange.png`
- [ ] `driveway/large/bmw-e30.png`
- [ ] `driveway/large/bmw-e36.png`
- [ ] `driveway/large/bmw-e28.png`
- [ ] `conference/large/credenza.png`
- [ ] `office/large/meeting-room.png`
- [ ] `ucla/large/bruin-statue.png`
- [ ] `desk/large/bookshelf.png`
- [ ] `townhouse/large/truck.png` (animated: liftgate lowering a pallet)
- [ ] `townhouse/large/pallet-jack.png`
- [ ] `classroom/large/lesson-cards.png`
- [ ] `summit/large/flag.png`: where the path ends
- [ ] `spawn/large/`: whatever the start scene needs, once Slade has described it

## 8. Scatter props: 6 to 10 per world

`public/art/worlds/<world-id>/props/<name>.png`, max **48 × 66**. The engine sprinkles these around the floor and keeps them off the path. Suggestions per world are in `03-worlds.md`.

- [ ] `spawn/props/`
- [ ] `stockroom/props/`
- [ ] `driveway/props/`
- [ ] `highschool/props/`
- [ ] `conference/props/`
- [ ] `mtsac/props/`
- [ ] `office/props/`
- [ ] `ucla/props/`
- [ ] `desk/props/`
- [ ] `townhouse/props/`
- [ ] `classroom/props/`
- [ ] `summit/props/`: clouds, three or four shapes

## 9. Interface pieces

`public/art/ui/`

- [ ] `marker-quest.png`: **13 × 14**, the "!" tag over a quest. Drawn in white or light grey so the site can tint it to the gig's colour, or send one per colour.
- [ ] `marker-school.png`: **13 × 14**, the "★" tag over a school.
- [ ] `marker-done.png`: **13 × 14**, the same tag once its card has been opened.
- [ ] `title.png`: "SLADE MENDOZA" as custom pixel lettering. Two versions: stacked on two lines for phones (max **170** wide), one line for wide screens (max **400** wide).
- [ ] `scroll-hint.png`: the "scroll up" cue at the start. Animated.
- [ ] `lane-cap.png`: **5 × 5**, the end cap of a gig's lane. Optional.
- [ ] `card/<stop-id>.png`: a header illustration for each title card, **160 × 64**. Optional, 20 files.
- [ ] `loot/<name>.png`: **12 × 12** icons for the skills listed on a card. Optional, list to come from Slade's copy.

## 10. Launch pieces

- [ ] `public/og-image.png`: **1200 × 630** real pixels (not art pixels). The picture shown when the link is shared. Pixel art scaled up cleanly.
- [ ] `public/favicon.svg` or a set of PNG icons. Today it is a gold pixel "S" on a dark square.
- [ ] `public/apple-touch-icon.png`: **180 × 180** real pixels.
