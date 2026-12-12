# Anleitung: Die Folkloris-Website bearbeiten

Diese Anleitung erklärt Schritt für Schritt, wie du die Website
**folkloris.ch** selbst änderst. Du brauchst dafür nur einen Webbrowser und
dein GitHub-Konto – keine Programme, kein Programmieren.

> **Keine Angst:** Jede Änderung wird gespeichert. Wenn etwas schiefgeht,
> lässt sich der alte Zustand immer wiederherstellen (siehe unten,
> „Eine Änderung rückgängig machen“).

---

## So funktioniert es

- Alle Texte der Website stehen in einfachen Textdateien auf **GitHub**
  (einer Website, auf der Dateien gespeichert werden).
- Du änderst eine Datei direkt im Browser und klickst auf **Speichern**
  (auf GitHub heisst das *Commit changes*).
- GitHub baut daraufhin die Website neu. **Nach etwa 1–2 Minuten** ist die
  Änderung auf folkloris.ch zu sehen.

Die Adresse des Projekts auf GitHub:

**https://github.com/jeremy-dickson/folkloris** – darin der Ordner **`content`**

Lege dir diese Adresse am besten als Lesezeichen an.

---

## Welche Datei ist wofür?

**Alles, was du bearbeitest, liegt im Ordner `content`.** Was ausserhalb
liegt, ist Technik – bitte nicht anfassen.

| Was du ändern willst | Datei im Ordner `content` |
|---|---|
| Auftritte | `gigs.yml` |
| Bandmitglieder und Instrumente | `members.yml` |
| Text „Über uns“ | `about.md` |
| Text „Kontakt“ | `contact.md` |
| Fotos oben und unten, mit Bildnachweis | `photos.yml` |
| Videos und Musik („Reinhören“) | `listen.yml` |
| E-Mail-Adresse, Satz unter dem Logo, Text ganz unten | `settings.yml` |

Neue Dateien (Fotos, Videos, Musik) lädst du in die Ordner
`content/uploads/photos`, `content/uploads/videos` und
`content/uploads/audio` hoch.

Oben in jeder Datei steht eine kurze Erklärung. Wenn du den Ordner
`content` öffnest, steht unter der Dateiliste dieselbe Übersicht.

---

## Eine Datei bearbeiten – die Grundschritte

Das ist immer gleich, egal welche Datei:

1. Öffne die Projekt-Adresse (siehe oben) und melde dich an.
2. Klicke auf den Ordner **`content`**, dann auf die **Datei**
   (z. B. `gigs.yml`).
3. Klicke oben rechts über dem Text auf das **Stift-Symbol** ✏️
   („Edit this file“).
4. Ändere den Text.
5. Klicke oben rechts auf den grünen Knopf **Commit changes…**
6. Im Fenster, das sich öffnet, kannst du kurz beschreiben, was du geändert
   hast (z. B. „Auftritt im März eingetragen“). Klicke dann auf den grünen
   Knopf **Commit changes**.
7. Warte 1–2 Minuten und lade folkloris.ch neu.

---

## Auftritte

Datei: **`content/gigs.yml`**

### Einen Auftritt hinzufügen

Füge am Ende der Datei einen neuen Block hinzu – mit einer leeren Zeile davor:

```yaml
- date: 2027-03-20
  time: 20h
  title: Konzert
  place: Liestal
```

Das erscheint auf der Website als:
**20. März 2027, 20h • Konzert, Liestal**

Worauf du achten musst:

- **Datum** immer so: Jahr-Monat-Tag mit Bindestrichen, z. B. `2027-03-20`.
- `time` (Uhrzeit) und `place` (Ort) sind freiwillig – die Zeile einfach
  weglassen, wenn du sie nicht brauchst.
- Die erste Zeile beginnt mit `- ` (Bindestrich und Leerzeichen), die
  anderen Zeilen mit **zwei Leerzeichen**. Am einfachsten: einen bestehenden
  Block kopieren und anpassen.
- Kommt im Text ein Doppelpunkt `:` vor, setze den ganzen Text in
  Anführungszeichen: `title: "Konzert: Folk am Fluss"`
- Die **Reihenfolge ist egal** – die Website sortiert selbst.

Die Website teilt die Auftritte **selbst** in „Kommende“ und „Vergangene“
auf. Gibt es keine kommenden, steht dort „In Planung“.

> **Gut zu wissen:** Die Website prüft das Datum nur, wenn sie neu gebaut
> wird – also wenn jemand etwas speichert. Ein Auftritt rutscht deshalb erst
> nach der nächsten Änderung von „Kommende“ zu „Vergangene“.

### Einen Auftritt ändern

Ändere einfach den Text im entsprechenden Block und speichere.

### Einen Auftritt löschen

Lösche den ganzen Block (alle seine Zeilen) und speichere.

---

## Bandmitglieder

Datei: **`content/members.yml`**

Jedes Mitglied ist ein Block:

```yaml
- name: Vorname Nachname
  instruments: Violine und Viola
```

Erscheint als: **Vorname Nachname • Violine und Viola**

Hier ist die **Reihenfolge wichtig**: so wie in der Datei, so auf der Website.
Hinzufügen, ändern und löschen funktioniert wie bei den Auftritten.

---

## Text „Über uns“ oder „Kontakt“ ändern

Dateien: **`content/about.md`** und **`content/contact.md`**

Oben in der Datei ist eine Box mit Erklärungen, die mit `<!--` beginnt und
mit `-->` endet. **Diese Box nicht löschen.** Ändere nur den Text darunter.

- Neuer Absatz: eine leere Zeile dazwischen.
- Die E-Mail-Adresse einfach normal schreiben (folkloris@bluewin.ch) – sie
  wird automatisch zu einem Link.

---

## Ein Foto ersetzen

Es gibt zwei grosse Fotos: **top** (oben) und **bottom** (ganz unten).

### Schritt 1: Foto vorbereiten

Das Foto sollte ein **JPG** und etwa **1600 Pixel breit** sein (nicht die
riesige Originaldatei aus der Kamera – sonst lädt die Website langsam).

- **Mac:** Foto in *Vorschau* öffnen → Menü *Werkzeuge* → *Grösse
  anpassen…* → Breite 1600 Pixel → *OK* → *Ablage* → *Exportieren…* →
  Format JPEG.
- **Windows:** Foto in *Fotos* öffnen → *…* → *Grösse ändern*.

Gib dem Foto einen einfachen Namen **ohne Leerzeichen und Umlaute**, z. B.
`band-2027.jpg`.

### Schritt 2: Foto hochladen

1. Öffne auf GitHub den Ordner `content`, dann `uploads`, dann `photos`.
2. Klicke oben rechts auf **Add file** → **Upload files**.
3. Ziehe das Foto in das Fenster.
4. Klicke unten auf **Commit changes**.

### Schritt 3: Foto eintragen

1. Öffne `content/photos.yml` und klicke auf den Stift ✏️.
2. Ersetze bei `top` (oder `bottom`) den Text nach `file:` durch den Namen
   deines Fotos, z. B. `file: band-2027.jpg`.
3. Passe **`alt`** an: Beschreibe in einem Satz, was auf dem Foto zu sehen
   ist (wichtig für blinde Menschen und für Google).
4. Passe **`credit`** an: Wer hat das Foto gemacht? Wo und wann?
   Beispiel: `"Foto: Patrick Vogt, Foyer Public Basel, 2025"`.
   **Bitte immer angeben** – der Bildnachweis ist eine Pflicht gegenüber
   den Fotografen.
5. **Commit changes**.

---

## Ein Video hinzufügen

### Schritt 1: Video verkleinern

GitHub nimmt im Browser nur Dateien bis **25 MB** an. Ein Handy-Video ist
fast immer grösser, deshalb zuerst verkleinern (auf **720p** – das reicht
für die Website völlig; drei Minuten sind dann etwa 13 MB):

- **Mac:** Im Finder mit der rechten Maustaste auf das Video klicken →
  *Schnellaktionen* (oder *Dienste*) → *Ausgewählte Videodateien codieren*
  → Einstellung **720p** → *Fortfahren*. Neben dem Original entsteht eine
  kleinere Datei (Endung `.m4v`).
- Ist es danach immer noch grösser als 25 MB: Frag Jeremy.

Gib dem Video einen einfachen Namen **ohne Leerzeichen und Umlaute**, z. B.
`polka-2027.m4v`.

### Schritt 2: Video hochladen

Wie beim Foto, aber in den Ordner `content` → `uploads` → **`videos`**.

### Schritt 3: Video eintragen

Öffne `content/listen.yml` und klicke auf den Stift ✏️. Ein Video sieht so
aus:

```yaml
    - title: "Polka"
      alt: "Folkloris spielt eine Polka, Liestal 2027"
      file: polka-2027.m4v
```

- Zu einer bestehenden Gruppe (z. B. „Integra Festival“) fügst du den Block
  unter `videos:` hinzu – **genau so weit eingerückt** wie die anderen
  Videos dort.
- Für einen neuen Anlass eine neue Gruppe am Ende der Datei anlegen:

```yaml
- heading: "Frühlingsmarkt Liestal, 18.04.2027"
  videos:
    - title: "Polka"
      alt: "Folkloris spielt eine Polka, Frühlingsmarkt Liestal 2027"
      file: polka-2027.m4v
```

Ein Vorschaubild brauchst du nicht – die Website zeigt das erste Bild des
Videos. (Wer eines möchte: Bild in `uploads/photos` hochladen und
`poster: bild.jpg` dazuschreiben.)

**Commit changes** – fertig.

---

## Musik hinzufügen

1. MP3-Datei mit einfachem Namen (z. B. `balamouk.mp3`) in den Ordner
   `content` → `uploads` → **`audio`** hochladen.
2. In `content/listen.yml` eintragen, unter `audio:` einer Gruppe:

```yaml
    - title: "Balamouk"
      duration: "03:05"
      file: balamouk.mp3
```

`duration` ist die Länge des Stücks – **mit Anführungszeichen**.

---

## Wie lange dauert es, bis ich die Änderung sehe?

Meist **1–2 Minuten**. Danach die Seite neu laden. Falls du noch die alte
Version siehst: **Shift** gedrückt halten und auf *Neu laden* klicken
(am Mac: **Cmd + Shift + R**).

Ob GitHub fertig ist, siehst du im Projekt oben im Reiter **Actions**:

- 🟡 gelber Punkt = wird gerade gebaut
- ✅ grüner Haken = fertig, die Website ist aktuell
- ❌ rotes Kreuz = etwas stimmt nicht (siehe nächster Abschnitt)

---

## Wenn etwas kaputt aussieht

Keine Panik – die alte Version ist noch da.

**Rotes Kreuz bei Actions:** Meist ist in der letzten Änderung ein kleiner
Tippfehler – zum Beispiel fehlen die zwei Leerzeichen am Zeilenanfang, oder
ein Text mit Doppelpunkt hat keine Anführungszeichen. Solange das rote Kreuz
da ist, zeigt folkloris.ch einfach weiter die **letzte funktionierende
Version**. Öffne die Datei, vergleiche mit einem funktionierenden Block und
korrigiere es – oder mache die Änderung rückgängig.

### Eine Änderung rückgängig machen

1. Öffne die Datei, die du geändert hast (z. B. `content/gigs.yml`).
2. Klicke oben rechts auf **History** (Uhr-Symbol). Du siehst eine Liste
   aller Änderungen, die neueste oben.
3. Klicke bei der Änderung **vor** deiner Änderung rechts auf das Symbol
   **`<>`** („Browse repository at this point“) und öffne dort dieselbe Datei.
   So sieht die Datei aus, als sie noch funktioniert hat.
4. Klicke auf **Raw**, markiere alles (**Cmd + A** bzw. **Ctrl + A**) und
   kopiere es (**Cmd + C** bzw. **Ctrl + C**).
5. Gehe zurück zur aktuellen Datei, klicke auf den Stift ✏️, markiere alles,
   füge den kopierten Text ein (**Cmd + V** bzw. **Ctrl + V**).
6. **Commit changes** – fertig, der alte Zustand ist wiederhergestellt.

Wenn du unsicher bist: Frag Jeremy. Kaputt machen kannst du nichts, was sich
nicht wiederherstellen lässt.
