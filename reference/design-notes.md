# folkloris.ch — design notes

Measured 2026-12-12 from the rendered DOM (`raw/styles-*.json`, `raw/blocks-*.json`)
and pixel samples of the screenshots. Desktop = 1440×900 viewport. Mobile = iPhone 13
emulation; **Wix's mobile layout is a fixed 320px-wide design scaled to the device**,
so mobile numbers below are in 320px units.

Screenshots: `original-desktop.png`, `original-mobile.png` (3× pixel density).

## Colours

| Role | Value |
|---|---|
| Page / white sections | `#FFFFFF` |
| Grey bands (tagline, Über uns, Auftritte) | `#F5F5F5` |
| Closing-photo band | `#F7F7F7` (very slightly lighter than the other greys) |
| All text, links, list markers | `#000000` |
| Links | black, no underline, same weight as body |

No accent colour anywhere. The audio player's progress bar is grey/black (Wix default).

## Fonts

| Wix font | Where | Licence |
|---|---|---|
| `helvetica-w01-bold` (Helvetica W01 Bold, Monotype) | **every piece of text** — headings, body, list, captions, footer | Licensed to Wix, served from `static.parastorage.com`. Not self-hostable. |
| `proxima-n-w01-reg` (Proxima Nova Regular) | only the title overlaid on the two video posters | Licensed to Wix. Not self-hostable. |
| system `"Helvetica Neue"` light | audio player time display (`00:00 / 03:05`) | system font |

Weight is reported as 400 because the bold is baked into the font file; visually it is
**Helvetica Bold throughout**. No Google Fonts are used.

## Type scale

| Element | Desktop | Mobile (320 layout) |
|---|---|---|
| Tagline "... die Folkband vom Orisufer!" | 56px, ls −0.56px, centred | 28px, ls −0.28px, left |
| Section headings (Über uns, Reinhören, Auftritte, Kontakt) | 56px, lh 1.0, ls −0.04em (−2.24px), centred; Auftritte lh 1.1, ls −0.03em | 29–31px, ls −0.04em, centred |
| Nav items | 18px, lh 23.4px | (hidden) |
| Body / Über-uns paragraph | 18px, lh 27px (1.5), ls −0.01em | 18px, lh 27px |
| Member list | 18px, lh normal, disc bullets, ~9px gap between items | 18px |
| Reinhören sub-headings | 18px; "(Aufnahmen: …)" 12px | 17px; 12px |
| Audio titles | 16px, lh 24px | 16px |
| Gig lines | 18px, lh 23.4px (1.3), ls −0.01em | 17px, lh 22.1px |
| Kontakt line | 20px, centred | 17px, centred |
| Photo captions | 12px, lh 18px, left-aligned under the photo | 14px |
| Footer | 14px, lh 18.2px, centred | 14px |

## Layout & section order (desktop, 1440 wide)

Section geometry (top / height, px):

| # | Section | Top | Height | Background | Contents |
|---|---|---|---|---|---|
| 1 | Header | 0 | 326 | white | Logo 413×310, centred (crop of the 500×500 PNG: y 50–426) |
| 2 | Tagline | 326 | 120 | `#F5F5F5` | Text centred vertically |
| 3 | Nav | 446 | 159 | white | Vertical list, block starts at x 649 (≈ centre), hollow circle markers |
| 4 | Hero | 605 | 499 | white | Photo 791×464 at x 324 (centred), `object-fit: cover`, caption below at photo's left edge |
| 5 | Über uns | 1104 | 446 | `#F5F5F5` | Heading; text column 629 wide (x 405); list indented to x 437 |
| 6 | Reinhören | 1550 | 519 | white | Heading; content column 980 wide (x 230); 2 videos 480×270 at x 230 / 730 (20px gap) |
| 6b | (Open Mic) | 2069 | 145 | white | Sub-heading; 2 audio players, 70×70 cover art at x 230 / ~735 |
| 7 | Auftritte | 2214 | 576 | `#F5F5F5` | Heading; text column 577 wide (x 422), left-aligned |
| 8 | Kontakt | 2790 | 226 | white | Heading; one centred line |
| 9 | Closing photo | 3016 | 547 | `#F7F7F7` | Photo 742×500 at x 349, caption below at photo's left edge |
| 10 | Footer | 3563 | 62 | white | One centred line |

Total page height 3625px. The content is centred around a ~980px column; the photos
and text blocks are not all the same width (Wix freeform layout).

## Mobile layout (320 design, scaled)

- Order is identical **except the nav is removed**.
- 20px side margins; logo ~270 wide centred; tagline left-aligned, two lines.
- Hero photo full content width (280), caption below.
- Über uns text and list in a narrower column (x 40 / list x 72).
- Videos stacked vertically, each full width; audio players stacked.
- Gig lines wrap; left-aligned at 20px.
- Total height 3089 (320 units).
- Wix auto-links the dates "23.08.2025" and "13.11.2026" on mobile (calendar detection) — a Wix artefact, not authored content.

## Navigation behaviour

Anchor links (`data-anchor`) with JS smooth-scroll to the section. Not sticky; no
hamburger menu on mobile (nav simply absent). Reproducible with plain `#anchors` and
CSS `scroll-behavior: smooth` — no JavaScript needed.

## Images (`images-original/`)

| File | Size | Used as | Notes |
|---|---|---|---|
| `1f1eb5_53b3fab7…~mv2.png` | 500×500 RGBA | Logo | displayed cropped (y 50–426) |
| `1f1eb5_559b06a6…~mv2.jpg` | 6016×4016, 10 MB | Hero photo (Laufwerk Liestal 2024) | displayed cropped (Wix crop y 60, ~5555×3255 region). **Contains GPS EXIF — strip before publishing.** |
| `581a82_9d23669e…~mv2.jpg` | 4602×3076, 9 MB | Closing photo (Foyer Public 2025) | |
| `581a82_ff9d27a6…f000.jpg` | 1920×1080 | Poster frame, video "Ugrós" | |
| `581a82_ed91bb69…f000.jpg` | 1920×1080 | Poster frame, video "In Hell I'll Be In Good Company" | |
| `f9a47e_e7631916…~mv2.png` | 400×400 | Audio player cover art (grey gradient) | Wix stock placeholder (different account prefix `f9a47e`) |

## Video & audio (not downloaded)

| Item | Hosted at | Size |
|---|---|---|
| Video "Ugrós" | `video.wixstatic.com/video/581a82_ff9d27a6…/1080p/mp4/file.mp4` | 25.0 MB (720p: 12.8 MB) |
| Video "In Hell I'll Be In Good Company" | `video.wixstatic.com/video/581a82_ed91bb69…/1080p/mp4/file.mp4` | 26.1 MB (720p: 13.2 MB) |
| Audio "Balamouk" | `music.wixstatic.com/mp3/581a82_31c0730b….mp3` | 3.0 MB |
| Audio "Kolomeyke" | unknown until played | — |

All four will vanish when the Wix plan ends. Originals should come from the Wix
Media Manager (or the band's own files).

## Third-party requests made by the Wix page

`static.parastorage.com`, `siteassets.parastorage.com`, `static.wixstatic.com`,
`video.wixstatic.com`, `music.wixstatic.com`, `frog.wix.com` (analytics pings),
`panorama.wixapps.net` (monitoring), `browser.sentry-cdn.com` (error tracking).
~130 requests, 75 of them scripts.

## DNS (read-only lookup, 2026-12-12)

- NS: `ns8.wixdns.net`, `ns9.wixdns.net` — **DNS is hosted at Wix**
- A: Wix (185.230.63.x); `www` → `cdn3.wixdns.net`
- **MX: `mx1/mx2.mail.hostpoint.ch`**, TXT SPF `redirect=spf-permissive.mail.hostpoint.ch` —
  there is @folkloris.ch mail at Hostpoint, and these records must be recreated
  wherever DNS moves to.
- Registrar not visible via public whois (.ch hides it).
