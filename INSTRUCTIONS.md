# Instructions: editing the Folkloris website

This guide explains, step by step, how to change the **folkloris.ch**
website yourself. All you need is a web browser and your GitHub account: no
programs to install, no programming.

> **Don't worry:** every change is saved. If something goes wrong, the
> previous version can always be restored (see "Undo a change" below).

The website itself is in German, so everything you type into the files
(gig titles, texts, photo credits) should be in German, just as it should
appear on the site.

---

## How it works

- All the website's texts are in simple text files on **GitHub** (a website
  for storing files).
- You change a file directly in the browser and save it (on GitHub, saving
  is called *Commit changes*).
- GitHub then rebuilds the website. The change shows on folkloris.ch
  **after about 1–2 minutes**.

The project's address on GitHub:

**https://github.com/jeremy-dickson/folkloris**, and in it the folder **`content`**

Best to bookmark it.

---

## Which file is for what?

**Everything you edit is in the folder `content`.** Everything outside it is
technical. Please don't touch it.

| What you want to change | File in the `content` folder |
|---|---|
| Gigs | `gigs.yml` |
| Band members and instruments | `members.yml` |
| "Über uns" text | `about.md` |
| "Kontakt" text | `contact.md` |
| Top and bottom photos, with photo credits | `photos.yml` |
| Videos and music ("Reinhören") | `listen.yml` |
| Email address, sentence under the logo, footer text | `settings.yml` |

New files (photos, videos, music) are uploaded to the folders
`content/uploads/photos`, `content/uploads/videos` and
`content/uploads/audio`.

Each file starts with a short explanation. When you open the `content`
folder, the same overview is shown below the list of files.

---

## Editing a file: the basic steps

It's always the same, whichever file:

1. Open the project address (see above) and sign in.
2. Click the folder **`content`**, then the **file** (e.g. `gigs.yml`).
3. Click the **pencil icon** ✏️ at the top right, above the text
   ("Edit this file").
4. Change the text.
5. Click the green **Commit changes…** button at the top right.
6. In the window that opens, you can briefly describe what you changed
   (e.g. "Added the March gig"). Then click the green **Commit changes**
   button.
7. Wait 1–2 minutes and reload folkloris.ch.

---

## Gigs

File: **`content/gigs.yml`**

### Add a gig

Add a new block at the end of the file, with an empty line before it:

```yaml
- date: 2027-03-20
  time: 20h
  title: Konzert
  place: Liestal
```

On the website this appears as:
**20. März 2027, 20h • Konzert, Liestal**

Things to watch:

- Always write the **date** as year-month-day with hyphens, e.g.
  `2027-03-20`. The site turns it into the German date by itself.
- `time` and `place` are optional: just leave the line out if you don't
  need it.
- The first line starts with `- ` (hyphen and space), the other lines with
  **two spaces**. Easiest: copy an existing block and adapt it.
- If the text contains a colon `:`, put the whole text in quotation marks:
  `title: "Konzert: Folk am Fluss"`
- **The order doesn't matter**: the website sorts the gigs itself.

The website splits the gigs into "Kommende" (upcoming) and "Vergangene"
(past) **by itself**. If nothing is upcoming, it shows "In Planung".

> **Good to know:** the website only checks the date when it's rebuilt, that
> is, when someone saves a change. So a gig only moves from "Kommende" to
> "Vergangene" after the next change.

### Change a gig

Just change the text in that block and save.

### Delete a gig

Delete the whole block (all its lines) and save.

---

## Band members

File: **`content/members.yml`**

Each member is a block:

```yaml
- name: First Last
  instruments: Violine und Viola
```

Appears as: **First Last • Violine und Viola**

Here **the order matters**: the order in the file is the order on the
website. Adding, changing and deleting work as for gigs.

---

## Change the "Über uns" or "Kontakt" text

Files: **`content/about.md`** and **`content/contact.md`**

At the top of the file is a box of explanations that starts with `<!--` and
ends with `-->`. **Don't delete this box.** Only change the text below it.

- New paragraph: leave an empty line in between.
- Just write the email address normally (folkloris@bluewin.ch): it becomes
  a link by itself.

---

## Replace a photo

There are two large photos: **top** and **bottom** (at the very end).

### Step 1: prepare the photo

The photo should be a **JPG** about **1600 pixels wide** (not the huge
original file from the camera, or the website loads slowly).

- **Mac:** open the photo in *Preview* → *Tools* menu → *Adjust Size…* →
  width 1600 pixels → *OK* → *File* → *Export…* → format JPEG.
- **Windows:** open the photo in *Photos* → *…* → *Resize image*.

Give the photo a simple name **without spaces or umlauts**, e.g.
`band-2027.jpg`.

### Step 2: upload the photo

1. On GitHub, open the folder `content`, then `uploads`, then `photos`.
2. Click **Add file** → **Upload files** at the top right.
3. Drag the photo into the window.
4. Click **Commit changes** at the bottom.

### Step 3: put the photo on the site

1. Open `content/photos.yml` and click the pencil ✏️.
2. Under `top` (or `bottom`), replace the text after `file:` with your
   photo's name, e.g. `file: band-2027.jpg`.
3. Update **`alt`**: describe in one sentence what the photo shows, in
   German (important for blind visitors and for Google).
4. Update **`credit`**: who took the photo? Where and when?
   Example: `"Foto: Patrick Vogt, Foyer Public Basel, 2025"`.
   **Always include it**: we owe the credit to the photographers.
5. **Commit changes**.

---

## Add a video

### Step 1: shrink the video

GitHub only accepts files up to **25 MB** in the browser. A phone video is
almost always bigger, so shrink it first, to **720p**. That's plenty for
the website; three minutes come to about 13 MB.

- **Mac:** in the Finder, right-click the video → *Quick Actions* (or
  *Services*) → *Encode Selected Video Files* → setting **720p** →
  *Continue*. A smaller file (ending in `.m4v`) appears next to the
  original.
- If it's still bigger than 25 MB: ask Jeremy.

Give the video a simple name **without spaces or umlauts**, e.g.
`polka-2027.m4v`.

### Step 2: upload the video

As for a photo, but into the folder `content` → `uploads` → **`videos`**.

### Step 3: put the video on the site

Open `content/listen.yml` and click the pencil ✏️. A video looks like this:

```yaml
    - title: "Polka"
      alt: "Folkloris spielt eine Polka, Liestal 2027"
      file: polka-2027.m4v
```

- To add it to an existing group (e.g. "Integra Festival"), put the block
  under `videos:`, indented **exactly as far** as the other videos there.
- For a new occasion, add a new group at the end of the file:

```yaml
- heading: "Frühlingsmarkt Liestal, 18.04.2027"
  videos:
    - title: "Polka"
      alt: "Folkloris spielt eine Polka, Frühlingsmarkt Liestal 2027"
      file: polka-2027.m4v
```

You don't need a preview image: the website shows the video's first frame.
(If you want one, upload an image to `uploads/photos` and add
`poster: image.jpg`.)

**Commit changes**, and you're done.

---

## Add music

1. Upload the MP3 file, with a simple name (e.g. `balamouk.mp3`), to the
   folder `content` → `uploads` → **`audio`**.
2. Add it to `content/listen.yml`, under a group's `audio:`:

```yaml
    - title: "Balamouk"
      duration: "03:05"
      file: balamouk.mp3
```

`duration` is the length of the piece, **in quotation marks**.

---

## How long until I see the change?

Usually **1–2 minutes**. Then reload the page. If you still see the old
version, hold **Shift** and click *Reload* (on a Mac: **Cmd + Shift + R**).

You can see whether GitHub is done under the **Actions** tab at the top of
the project:

- 🟡 yellow dot = being built
- ✅ green tick = done, the website is up to date
- ❌ red cross = something's wrong (see the next section)

---

## If something looks broken

Don't panic: the old version is still there.

**Red cross under Actions:** usually the last change has a small typo, for
example the two spaces at the start of a line are missing, or a text with a
colon has no quotation marks. While the red cross is there, folkloris.ch
simply keeps showing the **last working version**. Open the file, compare
it with a block that works and fix it, or undo the change.

### Undo a change

1. Open the file you changed (e.g. `content/gigs.yml`).
2. Click **History** (clock icon) at the top right. You see a list of all
   changes, newest first.
3. For the change **before** yours, click the **`<>`** icon on the right
   ("Browse repository at this point") and open the same file there. That's
   how the file looked when it still worked.
4. Click **Raw**, select everything (**Cmd + A** or **Ctrl + A**) and copy it
   (**Cmd + C** or **Ctrl + C**).
5. Go back to the current file, click the pencil ✏️, select everything and
   paste the copied text (**Cmd + V** or **Ctrl + V**).
6. **Commit changes**: done, the old version is restored.

If you're unsure, ask Jeremy. Nothing you do here is beyond repair.
