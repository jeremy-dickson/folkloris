# Instructions: editing the Folkloris website

This guide explains, step by step, how to change the **folkloris.ch**
website yourself. All you need is a web browser and your GitHub account: no
programs to install, no programming.

> **Don't worry:** every change is saved. If something goes wrong, the
> previous version can always be restored (see "Undo a change" below).

The website itself is in German, so everything you type (gig titles, texts,
photo credits) should be in German, just as it should appear on the site.

---

## How it works

- The website's texts, photos, videos and music are stored on **GitHub** (a
  website for storing files), in the project
  **https://github.com/jeremy-dickson/folkloris**.
- You edit them in **Pages CMS**, a simple editing page with forms:
  **https://app.pagescms.org**. Best to bookmark it.
- When you save, GitHub rebuilds the website. The change shows on
  folkloris.ch **after about 1–2 minutes**.

### The first time

1. Open **https://app.pagescms.org** and click **Sign in with GitHub**.
2. Allow Pages CMS to use your GitHub account when GitHub asks.
3. Choose the project **jeremy-dickson / folkloris**, branch **main**.

After that, Pages CMS remembers you, and the project opens straight away.

---

## What's where

On the left of Pages CMS you see:

| Menu item | What it changes |
|---|---|
| **Gigs (Auftritte)** | The list of gigs |
| **Videos and music (Reinhören)** | The videos and recordings |
| **Photos (top and bottom)** | The two large photos, with their credits |
| **Band members (Über uns)** | Names and instruments |
| **Texts (Über uns, Kontakt)** | The two short texts |
| **Settings** | Band name, email, sentence under the logo, footer |
| **Photos / Videos / Music** | The uploaded files themselves |

Every field has a short explanation underneath it. When you're done in a
form, click **Save** at the top right.

---

## Gigs

Open **Gigs**.

- **Add a gig:** click the **Add** button (**+**) at the bottom of the list, pick the **Date**,
  fill in **What** (e.g. `Konzert`) and, if you like, **Time** (`20h`) and
  **Where** (`Liestal`). Save.
- **Change** a gig: change its fields and save.
- **Delete** a gig: use the bin icon next to it and save.

On the website it appears as: **20. März 2027, 20h • Konzert, Liestal**

**The order doesn't matter**: the website sorts the gigs itself and splits
them into "Kommende" (upcoming) and "Vergangene" (past). If nothing is
upcoming, it shows "In Planung".

> **Good to know:** the website only checks the date when it's rebuilt, that
> is, when someone saves a change. So a gig only moves from "Kommende" to
> "Vergangene" after the next change.

---

## Band members

Open **Band members**. It works like the gigs, but here **the order
matters**: the order in the list is the order on the website. To change
the order, move an entry up or down in the list.

---

## The "Über uns" and "Kontakt" texts

Open **Texts**. Change the text and save.

- New paragraph: leave an empty line in between.
- Just write the email address normally (folkloris@bluewin.ch): it becomes
  a link by itself.

---

## Replace a photo

There are two large photos: **top** and **bottom** (at the very end).

### Step 1: make the photo smaller

The photo should be a **JPG** about **1600 pixels wide** and under
**3 MB**. The huge original from a camera makes the website slow, and Pages
CMS won't accept it.

- **Mac:** open the photo in *Preview* → *Tools* menu → *Adjust Size…* →
  width 1600 pixels → *OK* → *File* → *Export…* → format JPEG.
- **Windows:** open the photo in *Photos* → *…* → *Resize image*.

### Step 2: put it on the site

1. Open **Photos (top and bottom)**.
2. Under **Top photo** (or **Bottom photo**), click the photo field and
   **upload** your photo (or pick one you uploaded before).
3. Update **Description**: one sentence in German about what the photo
   shows (important for blind visitors and for Google).
4. Update **Photo credit**: who took the photo? Where and when? Example:
   `Foto: Patrick Vogt, Foyer Public Basel, 2025`.
   **Always include it**: we owe the credit to the photographers.
5. **Save**.

The two original band photos show no preview in Pages CMS. That's normal:
they're stored elsewhere in several sizes.

---

## Add a video

### Step 1: make the video smaller

Pages CMS accepts videos up to **25 MB**. A phone video is almost always
bigger, so shrink it first, to **720p**. That's plenty for the website; a
30-second clip comes to about 8 MB, three minutes to about 15 MB.

- **Mac:** in the Finder, right-click the video → *Quick Actions* (or
  *Services*) → *Encode Selected Video Files* → setting **720p** →
  *Continue*. If it offers a choice between **H.264** and **HEVC**, choose
  **H.264** ("greater compatibility"): HEVC videos don't play in every
  browser. A smaller file (ending in `.m4v`) appears next to the original.
- If it's still bigger than 25 MB: ask Jeremy.

### Step 2: put it on the site

1. Open **Videos and music**.
2. To add it to an existing occasion (e.g. "Integra Festival"), open that
   entry. For a new occasion, click **Add** (**+**) at the bottom and
   fill in the **Heading**, e.g. `Frühlingsmarkt Liestal, 18.04.2027`.
3. Under **Videos**, click **Add** (**+**), then fill in:
   - **Title**: shown on the video.
   - **Video file**: upload the video (or pick one you uploaded before).
   - **Description**: one sentence in German about the video.
   - **Preview image**: leave it empty. The website then shows the video's
     first frame.
4. **Save**.

---

## Add music

As for a video: open **Videos and music**, the right occasion, then under
**Music** click **Add** (**+**). Fill in the **Title**, upload the **MP3
file**, and save. **Length** (e.g. `03:05`) is only shown while there's no
file yet.

---

## How long until I see the change?

Usually **1–2 minutes**. Then reload the page. If you still see the old
version, hold **Shift** and click *Reload* (on a Mac: **Cmd + Shift + R**).

You can see whether GitHub is done under the **Actions** tab at the top of
the project on GitHub:

- 🟡 yellow dot = being built
- ✅ green tick = done, the website is up to date
- ❌ red cross = something's wrong (see the next section)

---

## If something looks broken

Don't panic: the old version is still there. While something is wrong,
folkloris.ch simply keeps showing the **last working version**.

### Undo a change

Every save is kept on GitHub. To go back:

1. On GitHub, open the folder **`content`** and the file you changed:

   | Pages CMS | File |
   |---|---|
   | Gigs | `gigs.yml` |
   | Videos and music | `listen.yml` |
   | Photos | `photos.yml` |
   | Band members | `members.yml` |
   | Texts | `texts.yml` |
   | Settings | `settings.yml` |

2. Click **History** (clock icon) at the top right. You see a list of all
   changes, newest first.
3. For the change **before** yours, click the **`<>`** icon on the right
   ("Browse repository at this point") and open the same file there. That's
   how the file looked when it still worked.
4. Click **Raw**, select everything (**Cmd + A** or **Ctrl + A**) and copy it
   (**Cmd + C** or **Ctrl + C**).
5. Go back to the current file, click the pencil ✏️ ("Edit this file"),
   select everything and paste the copied text (**Cmd + V** or **Ctrl + V**).
6. Click **Commit changes** (GitHub's word for saving): done, the old
   version is restored.

If you're unsure, ask Jeremy. Nothing you do here is beyond repair.

---

## Without Pages CMS

Everything can also be changed directly on GitHub, in the folder
`content`: open a file, click the pencil ✏️, change it and click **Commit
changes**. Each file starts with a short explanation of how it's laid out.
New photos, videos and music go into `content/uploads/photos`, `videos` and
`audio` (**Add file** → **Upload files**). Pages CMS is simply the easier
way.
