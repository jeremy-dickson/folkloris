# folkloris.ch

Static site for Folkloris, the folk band from Liestal, built with Jekyll and
hosted on GitHub Pages. Content, section order and layout follow the former
Wix page; the styling was refreshed in December 2026 (Inter / Inter Tight,
white with thin dividers, rounded photos, one orange accent, the redrawn
vector logo).
Editors use [INSTRUCTIONS.md](INSTRUCTIONS.md). The visible site is German;
all editor instructions are English. The move from Wix is in
[MIGRATION.md](MIGRATION.md).

## How it works

GitHub Pages builds the site from this repository with its built-in Jekyll
(3.10, `github-pages` gem): no build step, no plugins beyond `jekyll-sitemap`,
no JavaScript. Every commit to the publishing branch triggers a rebuild and
deploy, which takes about 1–2 minutes.

## Where things are

| Path | What | Who edits it |
|---|---|---|
| `content/` | **Everything an editor touches.** Jekyll's `data_dir`, so `content/*.yml` are `site.data.*`. A `README.md` there is shown by GitHub under the file list | editor |
| `content/settings.yml` | Site title, description, tagline, contact email, footer text | editor |
| `content/gigs.yml` | Gigs: `date`, optional `time`, `title`, optional `place` | editor |
| `content/members.yml` | Band members and instruments | editor |
| `content/photos.yml` | Top and bottom photo: file, alt text, credit | editor |
| `content/listen.yml` | Videos and audio tracks in the "Reinhören" section | editor |
| `content/texts.yml` | "Über uns" and "Kontakt" text (`about`, `contact`; Markdown) | editor |
| `content/uploads/{photos,videos,audio}/` | Editor uploads, published as-is | editor |
| `_config.yml` | Technical settings only | maintainer |
| `_layouts/default.html` | `<head>`, meta and Open Graph tags | maintainer |
| `_includes/` | One template per section, plus `picture.html` and `email.html` helpers | maintainer |
| `assets/css/style.css` | All styling | maintainer |
| `assets/images/` | Optimised original images (WebP + JPEG, 1× and 2×), logo, icons | maintainer |
| `reference/` | Phase 1 capture of the Wix site and Phase 3 comparisons (not published) | — |
| `tools/` | Capture, image and comparison scripts (not published) | — |

Every editor-facing file starts with instructions in English (the site text itself is German).

### Behaviour worth knowing

- **Gigs split by build date.** `_includes/gigs.html` compares each date with
  `site.time`; a gig on the build day still counts as upcoming. Both lists run
  oldest first, like the original. If nothing is upcoming, "In Planung" is shown.
  **GitHub Pages only rebuilds on a commit**, so a gig stays under "Kommende"
  until the next commit after its date. See "Daily rebuild" below.
- **Email obfuscation.** Wherever the address from `content/settings.yml` `email` appears
  in `texts.yml` `contact` or `footer`, it is replaced by a `mailto:` link whose
  `@`, `.` and `mailto:` are HTML entities. It works without JavaScript and
  hides the plain address from simple harvesters.
- **Photos.** `content/photos.yml` `file:` takes either a stem with generated
  variants in `assets/images` (`band-laufwerk-2024` → `-800/-1600 .webp/.jpg`)
  or a plain file name with an extension (`band-2027.jpg`), served from
  `content/uploads/photos/` as-is. The second form is what an editor uploads.
- **Video and audio.** With `file:` empty, a video shows its poster with the
  title overlaid and a track shows its cover, title and length. With a file
  name (in `content/uploads/videos|audio/`), the native player appears. A
  video with a poster uses `preload="none"`; without one it uses
  `preload="metadata"` and `#t=0.1`, so the browser shows the first frame
  (a few hundred KB per visit). `poster:` may be a generated stem or an
  uploaded file name. Keep videos at 720p (~13 MB for 3 min): GitHub's web
  upload limit is 25 MB per file. To shrink one on the command line:
  `ffmpeg -i in.mov -vf scale=-2:720 -c:v libx264 -crf 26 -preset slow -c:a aac -b:a 128k -movflags +faststart out.mp4`
- **Data folder names.** Jekyll also reads sub-folders of `data_dir` as data,
  so a folder there must never share a name with a `.yml` (a `photos/` folder
  would replace `photos.yml`). That's why uploads sit under `uploads/`.
- **Fonts.** Inter (body, 400–500) and Inter Tight (headings, 600), self-hosted
  in `assets/fonts/` under the SIL Open Font Licence (licence files alongside).
  No request goes to Google. Colours, the accent and the photo radius are
  CSS variables at the top of `assets/css/style.css`.
- **Paired rows.** Gigs and band members render as left | orange dot | right,
  the dot centred under the heading (`.pair-*` in the CSS). The original
  " - " stays in the HTML, visually hidden, for copy-paste and screen readers.
  Phones stack the two parts instead.
- **Logo.** `assets/images/logo.svg` is a cleaned copy of the redrawn logo
  (background and metadata removed, cropped). The favicons are made from the
  PNG version by `tools/optimise_images.py`.
- **Mobile layout.** Wix's mobile site is a fixed 320px design scaled to the
  phone. Below 750px the CSS writes every size as `N × --u`, where
  `--u = 100vw / 320`, so phones match at any width.

## Paths and the custom domain

Templates write every local path as `{{ site.baseurl }}/…`. `_config.yml`
leaves `baseurl` unset, so GitHub Pages fills it in: `/folkloris` on
`jeremy-dickson.github.io/folkloris`, empty once the custom domain is set. There is
no `CNAME` file until the switch-over (see MIGRATION.md step 5).

## Preview locally

Requires Ruby 3.3 (Homebrew `ruby@3.3`; Ruby 4 is too new for `github-pages`).

```bash
export PATH=/opt/homebrew/opt/ruby@3.3/bin:$PATH
bundle config set --local path vendor/bundle
# eventmachine needs the SDK's C++ headers with Command Line Tools only:
SDKROOT=$(xcrun --show-sdk-path) CPLUS_INCLUDE_PATH="$(xcrun --show-sdk-path)/usr/include/c++/v1" bundle install
bundle exec jekyll serve      # http://localhost:4000
```

## Scripts (`tools/`, use the Python venv with Playwright and Pillow)

- `capture.py`: renders the live Wix site at 1440px and as an iPhone 13, and
  saves screenshots, DOM, text, styles and network requests to `reference/`.
- `optimise_images.py`: builds `assets/images/` from `reference/images-original/`
  (git-ignored: 20 MB, and one file contains GPS EXIF). The output has no
  metadata.
- `compare.py [prefix]`: screenshots `localhost:4000` the same way as
  `reference/<prefix>-{desktop,mobile}.png` (default prefix `rebuild`, which
  also writes side-by-side `reference/compare-*.png`). It also reports third-party requests
  and console errors.

## Verification (2026-12-12)

| Check | Result |
|---|---|
| Lighthouse desktop | Performance 100 · Accessibility 100 · Best Practices 100 · SEO 100 |
| Lighthouse mobile | 99 · 100 · 100 · 100 (the self-hosted fonts cost the last point) |
| Third-party requests | none |
| Console errors | none |

The first rebuild matched the Wix page to within a few pixels (desktop 3628
vs 3625 px). That version is the commit before the restyle in git history.

## Daily rebuild (not added; proposed)

A scheduled workflow could trigger a Pages build every night, so past gigs move
to "Vergangene" without a commit. It would call
`POST /repos/{owner}/{repo}/pages/builds` with the workflow token and
`permissions: pages: write`. Note that GitHub disables scheduled workflows in
public repos after 60 days without repository activity.

## Search engines and statistics

- `_includes/structured-data.html` adds a hidden schema.org `MusicGroup`
  description (name, description, logo, Liestal, members from
  `content/members.yml`). The email address is left out on purpose: it would
  be plain text there and undo the spam protection.
- Visitor statistics are GoatCounter, off until `goatcounter:` in `_config.yml`
  has a code. `assets/js/count.js` is GoatCounter's script (ISC licence),
  self-hosted so the only outside request is the count itself to
  `<code>.goatcounter.com`. No cookies; it ignores localhost. The footer note
  (`stats_note` in `content/settings.yml`) shows only while it's on.

## Pages CMS

`.pages.yml` describes the editing forms at app.pagescms.org (one form per
file in `content/`, three media libraries in `content/uploads/`, with size
limits of 3 MB per photo, 25 MB per video and 15 MB per MP3). It needs the
Pages CMS GitHub App installed on the repository. Things the templates
handle because of how Pages CMS saves:

- Media fields store a full path (`/content/uploads/videos/x.mp4`); the
  templates keep only the file name (`split: "/" | last`), so bare names,
  paths and the original image stems (`band-laufwerk-2024`) all work.
- Optional fields may be saved as `""`, so checks are `x and x != ""`.
- Dates may be saved as text while older ones are YAML dates; `gigs.html`
  sorts on a `YYYYMMDD-index` text key so the two never get compared.
- `settings.content.merge: true` keeps any key the forms don't describe.
  Saving through Pages CMS probably drops the comment boxes at the top of
  the files; the same help is in the forms' field descriptions.

