# Pre-launch review: what was fixed, and what a redesign has to keep

On 1 December 2026 the version of the site that is live at slademendoza.com was reviewed before launch. Four reviewers each took one angle (engine logic, phones and browsers, accessibility and search, content and exposure). A second reviewer then tried to disprove every finding. Thirteen findings survived and two were thrown out.

All thirteen are fixed in the live version, in the commit titled "Fix what the pre-launch review found".

## Read this if you are rewriting the engine

That commit changed six files:

- `src/scripts/world.ts`
- `src/data/journey.ts`
- `src/pages/index.astro`
- `src/pages/resume.astro`
- `src/styles/world.css`
- `src/styles/global.css`

When it was made, five of those six had large uncommitted rewrites sitting in the project folder (everything except `resume.astro`). The fixes were committed without touching those working copies, so **the rewritten copies do not contain them**. Committing a rewritten file as it stands removes its fixes from the site.

Each row below says what went wrong, so the same behaviour can be checked in any rewrite, whatever the code looks like.

## The thirteen findings

| # | What a visitor saw | What fixed it | Check this in a rewrite |
|---|---|---|---|
| 1 | Close a card and scroll on straight away: the character was left off-screen for seconds (3.3 s measured after a hard flick), then trudged back | The walk back to the trail closes most of the gap every frame, and is skipped if he is more than a screen behind | Tap a stop, close the card, flick hard at once. He should never leave the screen |
| 2 | After that walk back he could be wearing the previous world's outfit for the whole next world | When the walk back ends he is dressed again for the world he is now in | Tap a stop that sits in the next world up, close, scroll up gently. His outfit should match the world he ends in |
| 3 | The colour key listed gigs that were not beside him. Paratus Capital stayed listed for about four and a half screens | The key goes by position: it lists the gigs whose lane is beside the character | Scroll slowly through Mt. SAC, the Office, UCLA and the Writing Desk and compare the key with the lanes |
| 4 | On short phones (about 550 px tall) the journey ended below the bottom of the screen: he and the flag were out of view at the top of the page | The path ends higher in the top world, and he is kept on screen at both ends of the page | Open the top of the page at 375 × 548 and in landscape at 740 × 340 |
| 5 | A link straight to a stop (`/#ucla`) could put the stop off-screen on short screens | The linked stop is placed a little below the middle of the screen | Follow "See it in the world" from the resume page on a short screen |
| 6 | Opening a card from such a link, then closing it, left keyboard focus nowhere | The stop is focused before its card opens, so focus returns to it | Open `/#ucla` from the resume page, press Escape, check which element has focus |
| 7 | Tabbing through the stops jumped up and down the page | Stops are in the page's own order, top to bottom | Tab through all 20 stops and watch the view |
| 8 | The gold focus ring was close to invisible on light floors (1.5:1 on the sky and the school plaza) | A dark band on both sides of the gold ring | Tab to a stop on the lightest floor |
| 9 | With a classic scrollbar (Windows, or a mouse on a Mac), opening a card made the page wider, and the whole world was laid out again: a sideways jump and reshuffled scenery | `scrollbar-gutter: stable` on the world page | Open and close a card with scroll bars set to "Always" |
| 10 | If the pixel font loaded after the engine started, clouds could sit on top of the name | The name, tagline and links sit above the scenery, and scenery is placed again once fonts are in | Load the top of the page on a wide screen with the font throttled |
| 11 | "Present" was a typed-in month, so the date at the top would have read "Dec 2026" forever | It follows the visitor's calendar, and never reads earlier than the month the data was last updated | Set the clock forward a few months |
| 12 | "Save as PDF" did nothing inside the browsers built into apps such as Instagram and LinkedIn | There the button says to open the page in Safari or Chrome | Open the resume page from inside one of those apps |
| 13 | "Labour" on the resume page, on a site otherwise in American English | "Labor" | Search the data for the old spelling |

## Thrown out, and why

- **Draft sentences are readable in the page source.** True, but nothing a visitor sees: they never reach the screen on the live site.
- **The 404 page names `/404/` as its canonical address.** True, but harmless while the server answers with a real 404 status.

## Not covered by the review

- Each reviewer reported at most four findings, most severe first. Anything beyond that was not captured.
- Nothing was tested on a physical phone or in Safari or Firefox. Browser claims were reasoned from the code. Fixes 1 to 8 were then checked in one desktop browser at phone, short-phone, landscape and laptop sizes, with fix 1 and 2 compared against the unfixed live site. Fixes 9 to 12 were checked only by their logic or by the styles the browser reports, because they need a classic scrollbar, a slow font, a later date or an in-app browser to see.
