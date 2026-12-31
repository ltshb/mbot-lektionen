# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**mbot-lektionen** is a set of programming lessons for the **mBot robot** (Makeblock), taught with
the block-based **mBlock 5** IDE at <https://ide.mblock.cc/>. License: Apache 2.0.

The lessons teach block programming from zero. A learner who completes the full course should be able
to program an mBot on their own.

### Audience & pedagogy (hard constraints — do not deviate)

- **Language: German only.** Every lesson, heading, instruction, and code comment is in German. No
  English in lesson bodies. (The `README.md` at repo root and this `CLAUDE.md` stay bilingual/technical.)
- **Readers are self-taught children, ~10+ years old, with zero programming knowledge.** Write for a
  child working alone: warm, encouraging, short sentences, concrete analogies, no jargon without
  explaining it first. Assume no adult is helping.
- **Each lesson is short: 30–60 minutes.**
- **One new programming concept per lesson**, in increasing difficulty. Never introduce two new
  concepts at once. Later lessons build on earlier ones.
- **Every lesson ends with a small, complete program the child runs on the real mBot.** The reward is
  always seeing the robot do something.
- Lessons must be **self-explanatory** — a child reproduces the program by following the steps, without
  external help.

### Concept progression (established; keep consistent when adding lessons)

mBot track (`lektionen-mbot/`), one new concept per lesson:

1. Sequenz + Ereignis (IDE basics, `wenn mBot (mCore) startet`, LEDs + Ton)
2. Bewegung / Aktion (fahren, drehen, `stoppe Bewegung`; Parameter Leistung & Zeit)
3. Schleifen (`wiederhole (10)`, `wiederhole fortlaufend`)
4. Sensor + Bedingung (Ultraschall, `wenn < >, dann`)
5. `wenn < >, dann … sonst` + Schleife → autonomer Hindernis-Ausweicher
6. Mehrere Ereignisse (Tasten-Hüte, grüne Flagge, Dauerfahr-Block) → Tastatur-Rennauto
7. Variablen → Gaspedal
8. Zufall (+ RGB-Licht-Block) → Flaschendrehen
9. Rechnen mit Operatoren (+ Frequenz-Ton) → Hand-Theremin
10. `und` / `oder` / `nicht` (+ Lichtsensor) → Nachtwächter
11. `warte bis` / `wiederhole bis` (+ Board-Knopf, Hochladen) → Startknopf-Rennen
12. Zeit messen (Stoppuhr, `runde`) → Reaktionsspiel
13. Verschachtelte Bedingungen (+ Linienfolger, Rad-Block) → Linienfolger
14. IR-Fernbedienung → eigene Fernbedienung
15. Eigene Blöcke → Tanzschule
16. Eigene Blöcke mit Eingabefeld → Würfel-Roboter
17. Nachrichten (`sende … an alle [und warte]`) → Feuerwehr-Einsatz
18. Listen (Live only) → Schatzsuche
19. Zustände/Modi (+ `mod`) → Alles-Könner (final project, Diplom)

Bonus lessons (Teil 4), need the "Servo Pack" add-on; the Diplom does not depend on them:

20. Servo + Winkel (+ RGB-LED-Modul) → Kopfschüttel-Katze
21. Messen, merken, vergleichen (Sensor auf dem Servo) → Radar-Kopf
22. Regelkreis → folgt der Hand

`lektionen-mbot/block-spickzettel.md` maps every mBot-palette block to the lesson that teaches it.
Keep it in sync when adding or changing lessons.

Sprite track (`lektionen-sprites/`): lessons 1–5 mirror mBot concepts 1–5. Lessons 6–10 build one
football game (Fußballspiel) step by step, each adding one concept to the same project:

6. Mehrere Figuren, jede mit eigenem Programm → Spieler dribbelt Ball
7. Koordinaten (`gehe zu x: y:`, `ändere x/y um`) → Tor, Anstoßpunkt
8. Variablen → Anzeigetafel `Tore`
9. Zufall (`gleite …` + `zufällige Zahl zwischen`) → Torwart
10. Nachrichten (`sende … an alle`, `wenn ich … empfange`) → Torjubel, fertiges Spiel

## Repository structure

```
lektionen-mbot/          Lessons for the physical mBot robot
  README.md              Lernpfad / index of all lessons
  00-vorbereitung.md     One-time setup (referenced by every lesson, keeps them short)
  lektion-01-*.md ...     One file per lesson (01–22)
  block-spickzettel.md   Kid-facing reference of all mBot blocks, linked to lessons
  bilder/                Generated SVG images of the programs
  zeichnungen/           Hand-made SVG drawings (cable plan, plug check); not touched by the script
lektionen-sprites/       Parallel track without hardware: mBlock sprites (Figuren) on the stage
  (same layout)          Concepts 1–5, then a football game in lessons 6–10;
                         "wenn [grüne Flagge] geklickt wird" instead of
                         "wenn mBot (mCore) startet", Fühlen blocks instead of mBot sensors
  bilder/                Generated SVG images of the programs
tools/render_blocks.py   Draws the block images from the text listings in both tracks
.github/workflows/       CI: checks the block images on every pull request
beispiele/               Optional loadable .mblock example files (see below)
```

## Lesson file conventions

Each lesson file follows the same skeleton (keeps lessons predictable for a child):

- Titel + **Was du lernst** (the one new concept)
- **Was du brauchst** (short; defer full setup to `00-vorbereitung.md`)
- **Das neue Wort / die neue Idee** — the concept explained with an analogy
- **Schritt für Schritt** — numbered build steps naming the exact block *and* its category
- **Dein fertiges Programm** — the whole script as an SVG image of the blocks, followed by the
  indented text listing in a `<details>` element (see "Block images" below)
- **Probier es aus!** — how to run (Live-Modus vs. Hochladen)
- **Was ist passiert?** — plain explanation of why it works
- **Kleine Herausforderung** — an optional extension
- **Dein Abzeichen** — a named badge (gamification; badges are listed in the mBot README)
- **Nächste Lektion** — one-line teaser

Recurring optional boxes that make lessons playful and self-serve: `🎲 Spiel zum Aufwärmen` (an
unplugged warm-up game for the concept), `🧪 Forscher-Aufgabe` (click a single block to explore it),
and `### Klappt es nicht? 🔍` (troubleshooting for the likely mistakes).

Block notation in lessons: `( )` number/text field, `[ ]` dropdown/colour field, `< >` hexagonal
boolean slot. Decimal numbers are written with a point (`0.5`), as typed in mBlock.

### Block images (both tracks)

**Every program listing in every lesson of both tracks has a block image**: the finished program
and every intermediate one (e.g. "Teil 1"), one image per listing. A new or changed lesson is not
done until its images are generated and `python3 tools/render_blocks.py --check` passes. CI
(`.github/workflows/block-images.yml`) runs `--check` and `--check-labels` on every pull request
and push to `main`.

- Put the image link `![… als mBlock-Blöcke](bilder/NAME.svg)` directly above the listing and wrap
  the listing in `<details>` with `<summary>Das Programm als Text</summary>` (copy it from an
  existing lesson). Names: `lektion-NN-programm.svg` for the finished program,
  `lektion-NN-teil-N.svg` for an intermediate one, `lektion-NN-<figur>.svg` for the programs of
  one sprite (e.g. `lektion-07-ball.svg`).
- A plain ```` ``` ```` block is always a program listing; `--check` fails if it has no image link
  above it. Plans in plain words and drawings (e.g. the coordinate cross in sprite lesson 7) use
  ```` ```text ```` instead.
- The images in `lektionen-*/bilder/` are generated; never edit them by hand. The text listing is
  the source. After changing a listing, run `python3 tools/render_blocks.py` and commit the images
  (`--check` reports missing, outdated and unused images).
- A new block must first be added to `BLOCKS` in that script with its official German label;
  `--check-labels` compares all labels and dropdown options with mBlock's translation CDN. Robot
  blocks (`mcore_*`) are only accepted in the mBot track, Bewegung/Aussehen/Klang and the sprite
  Fühlen blocks only in the sprite track. A dropdown that lists sprites accepts the names in
  `SPRITES`; add a new sprite name there.

## mBlock / mBot technical notes

- **IDE:** browser-only at <https://ide.mblock.cc/> (or desktop app). Connect mBot via USB or
  Bluetooth. Set the IDE language to **Deutsch** so block labels match the lessons (globe icon
  next to the mBlock logo, top left).
- **IDE layout (checked in the web IDE, Dec 2026):** the **stage is top left**; the stop and
  green-flag buttons sit **under** the stage (right side); under them the tabs *Geräte*,
  *Figuren*, *Hintergrund*. The category column (coloured dots) and the block palette are in
  the middle, the script area fills the right. Write "unter der Bühne" for the flag/stop buttons,
  never "über der Bühne" or "Bühne rechts oben".
- **Connecting (checked in the web IDE, Dec 2026):** the device panel shows *Verbindung* with two
  buttons, `Bluetooth` and `Seriennummer` (mBlock's German for "Serial" = USB cable, Web Serial in
  Chrome/Edge), so **mLink is not required**. `Zu mLink wechseln` switches to the mLink path; there
  the button reads `Verbinden`, and without mLink running a dialog asks to start mLink 2 first.
  `Zur direkten Verbindung wechseln` switches back. Not checked (no mBot attached): the browser's
  port chooser, the mLink USB dialog and the firmware dialog after connecting.
- **Sprite facts (checked in the web IDE, Dec 2026):** a new project's sprite is a **Panda** (not
  the Scratch cat) with one sound, `meow`, and two costumes, `costume1`/`costume2`. The sprite
  blocks (*Bewegung*, *Aussehen*, *Klang*, …) only show after clicking the *Figuren* tab; with
  *Geräte* selected the palette shows the mBot categories. The sprite and backdrop libraries
  (*Figurenbibliothek*, *Hintergrund-Bibliothek*) search **English names only** ("cat" finds
  `Cat1`, "Katze" nothing). Useful finds: `Ball`, `Soccer Ball`, `Goalie`, `Door1`, `Tree`, backdrop
  `Football field1`; there is **no football goal and no flag** sprite. Picking an item needs a
  click on `OK`. A backdrop is added with the round `+` on the backdrop picture in the
  *Hintergrund* tab.
- **Two run modes:** *Live* (blocks run from the computer while tethered — best for testing/learning)
  and *Hochladen/Upload* (firmware flashed so mBot runs untethered). Lessons default to Live and note
  when Upload is nicer.
- **Target hardware:** classic mBot (mCore). Onboard: 2 RGB LEDs, buzzer, button, light sensor, IR.
  Add-ons in the standard kit: ultrasonic sensor (usually port 3) and line follower (usually port 2).
  Lessons 4–5 and many later ones need the ultrasonic sensor; lesson 13 needs the line follower;
  lesson 14 the IR remote that ships with the kit.
- **Servo Pack add-on (lessons 20–22):** built as the manual's "Head-Shaking Cat": servo at the front
  carrying the ultrasonic sensor, RGB LED module (4 LEDs) at the back as tail light. Wiring in all
  three lessons: RGB LED module port 1, line follower port 2, ultrasonic port 3, RJ25 adapter port 4
  with the servo in slot 2. The manual wires ultrasonic to 1 and the LED module to 3; the lessons
  swap these so the ultrasonic sensor stays on port 3 as in lessons 1–19. Angles: 90 ahead, 130
  left, 50 right (not tested on hardware; lesson 20 lets the child check the direction and swap
  the values). **Never use angles below 15 or above 165:** mounted as the cat's head, the servo
  blocks outside that range (`render_blocks.py` rejects such angles).
- **Servo Pack blocks are an extension.** The servo and RGB LED module blocks are not in the mBot
  palette; the child adds the **"Servo Pack"** device extension (Geräte tab → `+ Erweiterung` →
  `Hinzufügen`, explained in lesson 20 "Vorher: Die Servo-Blöcke holen"). It adds a category
  *Servo Pack* at the bottom (fill `#4eaa83`, white puzzle-piece icon on each block instead of
  the mBot robot icon). The extension ships its own translations, so its labels can differ from
  `mcore.json` (English IDE: "RGB LED … lights up", `mcore.json`: "light up"). The German labels
  in the lessons are copied from `mcore.json` and **not verified** against the extension.
- **German block labels — use the exact mBlock wording.** mBlock overrides Scratch's built-in German
  translations with its own, so labels differ from Scratch (e.g. `wenn < >, dann`, *not* `falls`;
  `wiederhole (10)`, *not* `wiederhole … mal`; `gebe … aus`, *not* `sage`). The source of truth is
  mBlock's translation CDN: `https://res-cdn.makeblock.com/i18n-upload/mblock/web/de/<file>.json`
  (`mcore.json` for mBot blocks, `mblock.json` for Scratch core blocks and IDE UI; compare with the
  same path under `/en/`). Check there before adding a block name to a lesson.
- **mBot palette categories (German):** *Zeigen* (LEDs, Töne), *Aktion* (Motoren), *Fühlen*
  (Sensoren, Stoppuhr), *Ereignisse*, *Steuerung*, *Operatoren*, *Variablen*, *Meine Blöcke*.
  *Aussehen* only holds LED-panel blocks (add-on hardware, not in the standard kit — don't use).
  *Servo Pack* appears only after adding that extension (lessons 20–22).
- **Verified mBot block labels:** `wenn mBot (mCore) startet`, `Wenn onboard-Taste [gedrückt]`,
  `LED [alle] in Farbe [ ] einschalten`, `LED [alle] in Farbe [ ] für (1) Sekunden einschalten`,
  `Einschalten [alle] Licht mit Farbe Rot (255) Grün (0) Blau (0)`,
  `spiele Note [C4] für (0.25) Schläge`, `Spiele Ton in Frequenz (700) Hz für (1) Sek`,
  `mit (50)% Leistung für (1) Sekunden vorwärts fahren`, `Rückwärts fahren mit (50)% Leistung für (1) Sek`,
  `nach links drehen mit (50)% Leistung für (1) Sek.`, `nach rechts drehen mit (50)% Leistung für (1) sek`,
  `[fahre vorwärts] mit (50) % Leistung`, `linkes Rad dreht mit (50)% der Leistung, rechtes Rad mit (50) %`,
  `stoppe Bewegung`, `Servo [port4] [slot2] auf (90) Grad eingestellt` and
  `RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (0) Blau (0)`
  (both from `mcore.json`; Servo Pack extension, see above),
  `ultrasonic sensor [port3] distance(cm)` (untranslated in German!),
  `Licht-Sensor [on-board] Lichtstärke`, `Linien-Verfolgungs-Sensor [port2] gebe Wert`,
  `Ist Linien-Verfolgungs-Sensor [port2] [linke Seite] auf [schwarz] gesetzt?`,
  `wenn OnBoard Taste [gedrückt]?` (a boolean, despite starting with "wenn"),
  `[A] der IR-Fernbedienung gedrückt?`, `IR-Nachricht [ ] senden`, `empfangene IR-Nachricht`,
  `Stoppuhr`, `setze Stoppuhr zurück`.
- **Live vs. Upload limits** (from mBlock's Arduino code generator): in Upload mode only the
  `wenn mBot (mCore) startet` hat works (no green flag / key hats), and **list blocks are not
  supported**. Variable monitors on the stage only exist in Live. IR-remote blocks are only reliable in
  Upload. After an upload, Live mode needs the "Online Firmware" re-flashed (documented in
  `00-vorbereitung.md#zurück-zum-live-modus`).

### `.mblock` example files (`beispiele/`)

- A `.mblock` file is a ZIP archive of a Scratch 3.0 `project.json` (identical structure to `.sb3`)
  plus assets. Import via **Datei → Datei vom Computer öffnen** in the IDE.
- The mBot hardware blocks are a **device extension**; their exact opcodes (`mbot_...`) are **not
  published anywhere** and only appear inside real exported projects. **Do not hand-author `.mblock`
  files from guessed opcodes** — mBlock will render unknown opcodes as broken/obsolete blocks, which is
  worse for a child than no file.
- To produce reliable loadable examples, first obtain **one real `.mblock` export from the mBlock IDE**
  to use as an opcode/structure template (the user has an ide.mblock.cc account and can export a
  sample). Unzip it, read `project.json`, and mirror its exact opcodes/shadows.
- Until such a template exists, the lessons themselves are the deliverable: a child builds each program
  by hand, which is also the better way to learn block programming.

## MCP / automation

There is **no MCP server for mBlock / Makeblock** (checked Sept 2026). `ide.mblock.cc` has no public
API; it cannot be driven programmatically. Do not attempt to automate the IDE.

## Commit conventions

Follow the repository's git conventions (see the `git-conventions` skill). Commit messages and branch
names per those rules.
