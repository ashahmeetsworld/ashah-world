# Notes for Claude — Ashah Meets World site

Astro 5 static site, deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`.
Content is edited by Ashah through GitHub, Pages CMS (`.pages.yml`) and Claude, so keep the content
schema (`src/content.config.ts`), `.pages.yml` and the markdown files in sync whenever fields change.

## Structure
- `src/content/work/*.md` — portfolio case studies (frontmatter schema in `src/content.config.ts`; markdown body = the case study).
- `src/content/offers/*.md` — sales pages, rendered by `src/pages/[offer].astro` at `/<file-name>/`.
- `src/content/notes/*.md` — Field Notes covers for the home page strip.
- `src/data/site.json` — global settings (email, socials, Tally/Brevo/Discord/booking links). Empty strings are hidden.
- `src/styles/global.css` — design tokens (The Codes). `src/components/Sky.astro` — the night/dawn scenes.
- Always build internal links/images with `u()` from `src/lib/url.ts` (handles the GitHub Pages base path).

## The Codes (art direction — follow on every change)
- Night is the canvas: midnight #070B18, sapphire #16367A, indigo #22175A, violet #3A1F66, mauve #8A4C8E, dusk rose #E08C7E, peach gold #F2B48C, aqua #7FD8F0.
- One accent per skill: Creative Direction #4202E8, Ecosystem Design #03A2FF, Cultural Leadership #D82A99, Campaign Marketing #45E992.
- One light source per scene with a halo; small figure, big world; grain, not gloss.
- Type: Cormorant Garamond italic for headlines and lines to be felt; DM Sans for labels, captions, facts. Spaced caps for labels.
- Voice: speak in images. Short sentences, plain words, conviction over hype. No hype buttons, no emoji, no all-caps shouting.
- Feeling sequence: wonder → desire → energy → possibility → courage.

## Checks before committing
`npm run build` must pass (the content schema validates every file).

## Archived (15 Oct 2026): offer off the site, nothing deleted
The site is currently a personal brand and portfolio. The paid offer is archived while it's validated through prospecting.
- `/ubiquity/` sales page: `src/content/offers/ubiquity.md` has `draft: true`. Set it to `false` to republish.
- Home page thesis, opportunity and offer sections: `SHOW_OFFER = false` in `src/pages/index.astro`. Set it to `true` to restore them (section numbers adjust automatically).
- Nav and footer links to Ubiquity are commented out in `Header.astro` and `Footer.astro`.
- Booking link: moved to `archivedBookingUrl` in `src/data/site.json` (`bookingUrl` is empty, so it's hidden).
- CTA rule ("give first"): the main ask is the newsletter; the second is "say hello" or a question. No "book a call" until the offer relaunches.
- Community page: hidden 17 Oct 2026. The page is kept as `src/pages/_community.astro` (the underscore stops Astro building it). Rename it back to `community.astro` and restore the footer link to republish.

## Home page (17 Oct 2026)
- No section numbers ("01", "1 of 4") anywhere.
- After the hero: a "Hello" section (intro from `about.json`, mission quote). Then the skill stack, with the prism visual (`Prism.astro`) beside "Four lights, one beam."
- Hero CTAs: "See the work" → /work/, "Work with me" → /contact/.

## Glow language (button rule, in global.css)
- **Aurora** (`.btn.aurora`) = working together: the contact form's send button.
- **Embers** (`.btn.ember`, warm peach glow) = community: "Letters from the world" newsletter sign-ups.
- Revisit when the offer and community pages come back.

- Contact page "Letters from the world": same layout as before, plus two faint dusk halos (mauve and a muted orange-red) behind it, in the vein of the fireflies. Keep them subtle; no bright peach.
- Prism visual: built, currently off (`SHOW_PRISM` in index.astro).
- Page loads: a small script in `Base.astro` opens every new page at the top (back/forward and #anchors behave normally).
- Home page relay (`Relay.astro`, 17 Oct 2026): below the skill cards, each card's light flows down into one prism, which sends a single white beam toward Selected work. Desktop only (hidden under 860px).
- Home "Hello" section: the mission sits beside the intro in the quote style; only the background borrows the About page's MissionSky stars and ripples (faded edges, soft violet glow).
- Prism relay: built, currently off (`SHOW_RELAY` in index.astro). Ashah's note: the beams read as wires, not light.
- Home hero: elevated layered scene in `HeroScene.astro` (switch `ELEVATED_HERO` in index.astro; false = the original `Sky` night scene). Details in DESIGN.md.

## Orbit (live 25 Oct 2026)
- Free lead magnet page `/orbit/` (`src/pages/orbit.astro`), linked from the footer's second row (magnets, offers, ventures) and, since 31 Oct 2026, the header nav (Passage, Orbit, then Work, About, Contact). Aurora look; never mixed with ember/firefly.
- Sign-ups: `OrbitSignup.astro` (page, redirects home after 8 s) and `OsNudge.astro` (site pop-up, confirms in place). Both post to the Brevo form in `site.json` → `orbitFormUrl`; empty = preview mode (confirms without sending).
- The download is `public/os/Orbit.zip` (from 2 Nov 2026): the only real zip, overwritten on every release; the file name never changes. Old addresses in emails already sent (`os/Orbit-v0.4.zip`, `os/Orbit-v0.3.3.zip`) are copies made at build by `scripts/orbit-links.mjs` (prebuild), so every button anyone ever got serves the newest Orbit. Never commit a versioned zip; add old names to that script instead.

## Orbit v0.4 page (30 Oct 2026)
- `/orbit/` now runs the v0.4 sections built as a mock-up: `src/orbit/sections-a.html` / `sections-b.html` (markup, split around the bottom `OrbitSignup`), `sections.js` (inline scripts) and `src/styles/orbit-v04.css` (scoped under `.nx`). Images and the sample hub (`hub-demo.html`, the real hub on made-up data) are in `public/orbit/`; `__BASE__` in the markup becomes the base path.
- Problem headline: "Spread thin across everything. Deep in nothing." The door in `AnklesScene.astro` sits lower, on its own horizon line; the lights are a faint algae blue.
- The version tag reads from `public/os/latest.json`. The download is `public/os/Orbit.zip` (see above).
- Never use people's names in sample content (Ashah's standing rule).

## Passage (taken down 14 Nov 2026, nothing deleted)
- Ashah, 14 Nov 2026: Passage is a temporary name and concept, so the page is off the site. The page is kept at `archive/passage/index.html` (outside `public/`, so it isn't built). `/passage/` now redirects home (`src/pages/passage.astro`). The Home door is off (`SHOW_PASSAGE = false` in `src/pages/index.astro`).
- To bring it back: move the file back to `public/passage/index.html`, delete `src/pages/passage.astro`, set `SHOW_PASSAGE = true`.
- What it was:
- The offer's landing page is a standalone file: `public/passage/index.html` (served at /passage/). No site header, footer or mobile nav; the A·M·W mark is the only way back. It's generated outside this repo (Business Development project, `passage/source/build_final.py`), so edit the generator, not the HTML, when you can.
- Links: header nav (first, then Orbit, then the white links) and footer second row, left of Orbit. Look: nocturnal blue-violet text gradient (`.passage-link`), a counterpoint to Orbit's aurora.
- Applications post to Formspree (`https://formspree.io/f/xqpeqoab`, same as the contact form; emails Ashah, subject "Passage application: <brand>") and, in parallel, to the Google Apps Script relay ("Passage relay", bound to the Sheet "Passage applications (from ashah.world)"), which appends a row. A scheduled Claude task copies new rows into the Notion board "Passage applications" in NEW Central Hub.

## Field Notes (31 Oct 2026)
- Field Notes images load live from Instagram (`src/lib/feed.ts`, `src/lib/live.ts`): carousel posts, newest first. The series ends on 8 November 2026, so carousels posted from 9 Nov 2026 (Melbourne) are never counted (`FIELD_NOTES_END`).

## Orbit v1.1 page (31 Oct 2026)
- Customer Experience (was Client Success) has a Customer / Community / Client switch under its hub image (`.cxsw` in `sections-a.html`, script at the end of `sections.js`). Images: `public/orbit/c768620e99.jpg` (Customer), `cx-community.jpg`, `cx-client.jpg`.
- "Your rhythm" section (book, collection, single) sits just above "You stay in charge".
- Copy rule: "launch" is used sparingly in body copy, never in headers. Label sets keep one rhythm ("Your brand, Your mission, Your offer...").
- Interaction rule (Ashah): hover or reveal text must not push the content below down. Reserve the space and fade it in. Exceptions are allowed, but that's the default.

## Lucid (coming soon, 1 Nov 2026)
- `/lucid/` (`src/pages/lucid.astro`) is the coming-soon page for Lucid, Ashah's creative-sanctuary product (his personal workstation, separate from Orbit). Doors open Mon 4 January 2027; teasers from about 21 December 2026. The page shows a nights-to-go count that hides itself on the day.
- Linked from the footer's second row only (right of Orbit), never the header. Hovering the footer link pops a tiny "Coming soon" (smaller than the link) just above it with a little spark burst (no layout shift), held about 1.8 s, then it drifts off.
- Nav colours match the Lucid deck: Orbit is aurora green to violet (#5CFFB0, #2EE6C8, #4FB8FF, #A98CFF) in header and footer; Lucid is opal (#FFD6EC, #E2B8FF, #9FE6F5, #FFF6EC, #F2A8D8), slowly shifting.
- Under the hero: three small looping videos in arched door frames (`public/lucid/door-*.mp4` + poster jpgs, cut from the December launch reels). Door shapes are Lucid's framing device.
- Pre-sign-up (1 Nov 2026): `LucidSignup.astro` at the bottom of /lucid/ (#list; hero link "Save me a door"). Posts to the Brevo form in `site.json` → `lucidFormUrl`; empty = preview mode (confirms without sending). Sign-ups get Lucid by email on launch day.
- Lucid app (v0.3): runs locally like the Orbit hub. `public/lucid/app/lucid-server.py` is the engine's update copy (Start Lucid pulls it); `public/lucid/latest.json` drives the studio's update card. The Orbit hub (`public/os/hub.html`) shows an opal "Studio" door in its nav when Lucid answers at 127.0.0.1:4778/api/door.
- Look: opal (pearl, lilac, aqua, blush) in a dream where the rules bend: floating doors, a stair of light, still water, no moon. Never aurora (Orbit) or ember. Phases: Dream, Conjure, Unfold, Awaken. Rooms: optional Content plus five rooms for any craft.
- Workstations section (1 Nov 2026): "Every room has its own flow." on /lucid/, a tab switch (Content, Music, Fashion, Your craft) showing a mini project desk: the four phases across, the room's own steps down as lanes, one sample card per lane: Content = Worksheet, Macro, Micro, Approved; Music = Beat, Lyrics, Vocals; Fashion = References, Vision, Artboard, Tech pack. Ashah: this is one of the main parts of the workstation, so keep it in every Lucid build.

## Orbit v0.5 hub (4 Nov 2026)
- `public/os/hub.html` Home is Ashah's own Personal Assistant home (last script block, "Orbit v0.5"): ranked stack left (Today, This week, Running), wheel centred, tabs Work / Money / Health / People, a clear Recos link bottom left, no scroll. Nav: Home, Council, Foundations (Foundations is Orbit-only).
- Money lives in `world.money`, seasons in `world.seasons` (off until the user turns them on from the Seasons button), Health reads the Coach (`window.ORBIT_COACH`, `world.coach` / `world.coachLog`). Orbit never has Gigs and Jobs, Studio or Ventures.
- The zip's `04 Hub demo.html` is a copy of `hub.html`: refresh it on every hub release.

## New home page (17 Nov 2026)
- Home is now one long page with no header, footer or nav (Ashah: people scroll the page and click through from each section). Order: see Home refresh below.
- Source: `src/home/home.html` (standalone page; `__BASE__` = base path, `__SITE__` = site origin), rendered by `src/pages/index.astro`. Assets in `public/home/` (`door.js` is a port of `Door.astro`; `scenes.js` draws the lighthouse and the pop-up sky). Mock-up source and renders: Claude project files `website-v2/mockups-v1.1/`.
- Old home kept as `src/pages/_home-v1.astro`. To restore: delete `index.astro`, rename `_home-v1.astro` back.
- Letters sign-up (18 Nov 2026): the door box and the pop-up (`[data-signup]` in `home.html`) post to the Brevo form "Letters sign-up (home page)" (double opt-in, confirm email "Open the door", list "Letters from the world"). Confirming lands on `/?joined=1`, which sets `amw-letters` joined. The confirmed contact starts the Brevo automation "A·M·W Welcome flow". Email hero images live in `public/email/welcome/` (sent emails point at them: never rename or delete).
- Letters pop-up rules (`amw-letters` in localStorage): never after sign-up; once a visit at most, about halfway down; after a close it waits 3 visits; after 2 closes it stops.
- Button gradient (Ashah's): #8FB3F6 > #9EA1FB > #A498FE > #B49AE9, static, never cycling through peach. No small spaced-caps eyebrow labels.
- Session "Free" bubble above the Lighthouse headline: Ashah's one exception to the no-eyebrow rule, styled like the Orbit page's `.free` pill.

## The work (20 Nov 2026)
- Home "The work." sits between "Fresh from the world." and the Session. It's built from the work collection by `src/lib/workfeature.ts` and dropped in by `src/pages/index.astro` (no edit to `home.html`). Tabs: New (the first three by `order`, so the lowest `order` = newest), then Brand Identity, Art Direction, Creative Strategy. 3+ pieces = one big + two beside; 1 piece = cover whole on the left, words on the right. The panel keeps one height on every tab so the page never jumps.
- `/work/` (`src/pages/work/index.astro`): Ashah's pick "The reel": no subtitle (his rule), tabs All + the three categories, one piece per row, sides swap.
- Each work entry has `category` (its tab) and `glow` (its card's glow colour; empty = skill colour), also in `.pages.yml`.
- `wip: true` on a work entry shows the "Work in Progress" pill (FREE-pill style): home card (large desktop card = "Work in Progress", small desktop cards and every phone card = "WIP"), the /work/ reel cover, and the package page hero (`.wip` in `src/work/<house>.html`, also added by gen.py). Set it to `false` when a package is finished.
- Lucid and Sol Mafia package pages end with a small `.refnote` line under Next / All work: "Some images on this page are Pinterest references for art direction, not official brand assets." (Ashah, 20 Nov 2026; RLTVMNDS has no reference photos, so none there.)
- Home "The work." tabs turn on their own every 10 s (Ashah, 20 Nov) while the panel is on screen; a tap, click, key or sideways swipe stops it for good.
- Field Notes card thumbnail (home + /work/) is a wall of the 12 posted Field Notes covers, edge to edge (`public/images/work/field-notes/collage.webp`, 16:9; `collage-panel.webp` for the home panel when it is the only piece on a tab), set in `src/lib/cards.ts` (`CARD_COVER`, `CARD_PANEL`). Only posted covers (`public/images/field-notes/posts/*-1.webp`); the old drafts in `public/images/notes/` are never used, so the cards no longer load the live Instagram cover. The Field Notes entry's own `cover` is untouched.
- Work pages (`/work/` and `/work/<slug>/`) use `<Base bare>`: no Work / Contact nav at the top and no floating phone nav (the A·M·W mark is the way home); the footer shows The Work, then a Book A Session button (/session/, his button gradient), plus the social icons. Other pages keep the normal header and footer.

## Field Notes page (20 Nov 2026, Ashah's pick: mock-up A "The wall")
- `/work/field-notes/` renders `src/components/FieldNotesWall.astro` (switched in `src/pages/work/[slug].astro`): same header as `/work/`, tabs All / Instagram / LinkedIn, every post as a sneak peek (hover fades through the first slides), each linking out to the full post. The case-study words below come from `src/content/work/field-notes.md`.
- Posts: `src/data/field-notes.json`, newest first (date, caption = the post's first line, slides, glow, images, instagram and/or linkedin link).
- Tabs (Ashah, 20 Nov 2026): Instagram tab = only Instagram posts with Instagram links; LinkedIn tab = only LinkedIn posts with their own LinkedIn covers and links. A post on both carries `linkedinVersion` (its LinkedIn date, caption, glow, images); All shows it once (Instagram cover, both links). Images are saved copies in `public/images/field-notes/posts/` because Instagram image links expire. Add a new post by adding an entry and its 2-3 images. Never link X.

## Session forms (23 Nov 2026)
- `/session/prep/` is the prep form (Ashah's pick: B, one question a screen; generated by `src/session/prep.py`). Linked from nowhere: Cal.com sends people there after they book, adding `?startTime=&attendeeName=&email=`, so the form says the booked day ("See you Friday") and skips the email step. Answers go to the Apply form's inbox endpoint only, never the Control Room `/apply` route (that one is for applications).
- `/session/prep-b/` and `/session/prep-c/` are the two looks he tried. They send nothing.
- `/session/apply/` is the Apply form v2.0 (live 23 Nov 2026, Ashah's rework), generated by `src/session/apply_v2.py`. It writes `apply.html` and keeps sending where the live form already sends (read back from `apply.html`; `APPLY_ENDPOINTS` overrides). The head and base styles come from `src/session/apply-head.html` (the v1.1 form's, snapshot), shared with `prep.py`. The Control Room `/apply` route keeps only its own field list, so its copy folds kind into oneline, walk into ready and sentby into src; the inbox email gets every answer as it is. `/session/apply-v2/` redirects to `/session/apply/`.
- `src/session/build.py` now writes only `session.html`: `python3 src/session/build.py src/session __BASE__`. Never run its old `F()` into `apply.html`.
- Sessions (Ashah, 23 Nov 2026): free Brand Strategy Session, ten a month, one per brand, "All I ask back is honest feedback." The Season offer is retired: after the Session they walk it on their own with the pack, or with him, month by month.
- Letters are monthly (the weekly A·M·W letter ended 22 Nov 2026): the home door box and pop-up and the email sources in `public/email/src/` say "a month". Brevo keeps its own copies of those emails (loaded from these files by htmlUrl), so a wording change needs a refresh in Brevo too, with his OK.

## Orbit page removed (23 Nov 2026)
Ashah: "/orbit page should be removed altogether." `/orbit/` now redirects home (`src/pages/orbit.astro`, like Passage). The old page source, its built HTML and the sample hub (`hub-demo.html`) are kept in `archive/orbit/`. The Orbit pairing section on `/lucid/` is gone too. `public/os/` downloads stay, because links in emails already sent still point at them.

## Home refresh (4 Dec 2026, Ashah)
- Order: hero > "Step into the world." ventures > Fresh from the world > The work > the Session. The work is injected before `#session` by `index.astro`.
- The door section no longer has the Letters sign-up: three small venture tabs (Relative Minds, Sol Mafia, Lucid Studios, `.vts` in `home.html`) link to each venture's site. Call them ventures, never houses.
- The nav floats (fixed, dark glass after 40px of scroll). The Work and Book A Session scroll to `#work`, `#session`; each section links on to its page (All work →, See how the Session works →).

## No Resources on the site (16 Dec 2026, Ashah)
No free resources or lead magnet on the site for now; he will decide later. `/resources/` and `/resources/<workbook>/` only send people home (links in emails already sent still land). The workbook PDFs in `public/resources/*.pdf` and the email images in `public/email/resources/` stay, because the Brevo emails link to them.

## Home v3 (live 21 Dec 2026, Ashah)
- Order: hero (Ashah Meets World above the glowing A·M·W, UVP) > Step into the worlds (doors: Lucid Studios, Relative Minds, Sol Mafia) > Fresh from the world (live Behold feed) > The work (work collection, injected before `#offers` by `index.astro`) > offers (Session, Sprint, Retainer) > close > footer (ventures in their brand colours, socials in orbs).
- `src/home/home.html` is GENERATED: edit the working page in the Claude project files (`venture-sites-2027/amw-mockups-v3.0/src/gen.py`), then run `src/golive.py <this repo>`; don't hand-edit home.html.
- Aurora streams: canvases inside each section (scroll with the page), drawn only on screen; they lean toward whatever is hovered. Never a full-screen fixed canvas (it jumped on scroll).
- Every outbound link carries a UTM (`utm_source=ashah.world&utm_medium=referral&utm_campaign=home&utm_content=<place>`).
- Work pages v3 skin (21 Dec 2026, Ashah: reskin only, content unchanged): `Base bare` pages (/work/, /work/field-notes/) wear the home's nav, footer, colours, stars and aurora. The shell lives in `src/v3/` and is GENERATED by golive.py from the live home, so it never drifts; don't hand-edit. Brand Package pages keep their own venture looks.
- Page changes fade across (cross-document view transition, `@view-transition`) on the home, work, Session and Apply pages; Apply first swells the aurora. No "Opening the door" text (Ashah, 21 Dec).

## Old Session pages taken down (21 Dec 2026, Ashah)
- `/session/apply/` and `/session/prep/` only send people home (`/session/` is the new Session page since 23 Dec) (`src/pages/session.astro`, `src/pages/session/*.astro`). The old sources and pages are kept in `archive/session-old/` (not built); full-page screenshots are in the Claude project files (`venture-sites-2027/old-session-reference/`). New Session, Sprint, Retainer and one Apply page are being rebuilt from scratch.
- Until the new Apply page is live, every Apply button points to `/contact/` (golive.py `APPLY`).

## Offer pages (live 23 Dec 2026, Ashah)
- `/session/`, `/sprint/`, `/retainer/` are GENERATED into `src/offers/*.html` by the Claude project files' `venture-sites-2027/amw-mockups-v3.0/src/offers.py --live <this repo>` and rendered raw by `src/pages/<offer>.astro` (link previews `public/og/<offer>.jpg`). Don't hand-edit the html.
- Each page's aurora runs only in its home card colour (Session aqua, Sprint lavender, Retainer green). The home offer cards each have a button to their page.
- Apply goes to `/contact/` until the one Apply form is reviewed.
- Name (Ashah, 23 Dec 2026): "Session", never "The Session" (cards, titles, pills, buttons say "See the Session", "Session opens the loop."). The old `/session/apply/` and `/session/prep/` still redirect home.
