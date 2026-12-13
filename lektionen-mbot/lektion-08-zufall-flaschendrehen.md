# Lektion 8 – Flaschendrehen: der Zufall 🎲

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute wird dein mBot **überraschend**! Du lernst den **Zufall** kennen: einen
Block, der jedes Mal eine **andere Zahl** auswürfelt. Niemand weiß vorher,
welche – nicht einmal du, die Programmiererin oder der Programmierer!

Damit baust du ein Partyspiel: **Flaschendrehen mit dem mBot**. Der mBot dreht
sich, bleibt irgendwo stehen – und wer in seine „Augen“ schaut, ist dran! 🍾

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Am besten ein paar **Mitspieler** (Familie, Freunde, Kuscheltiere 🧸).

## Die neue Idee: der Zufall

> 🎲 **Spiel zum Aufwärmen:** Nimm einen Würfel. Sag **vorher** laut, welche
> Zahl kommt. Dann würfle. Hattest du recht? Probier es fünfmal. Meistens
> klappt es **nicht** – denn beim Würfeln entscheidet der **Zufall**.

Bisher hat dein mBot **immer genau das Gleiche** gemacht. Das ist meistens gut –
aber für Spiele ist es langweilig. Stell dir ein Brettspiel vor, bei dem der
Würfel immer eine 3 zeigt! 😴

In der Kategorie **Operatoren** gibt es einen **eingebauten Würfel**:

> **„zufällige Zahl zwischen (1) und (10)“**

Jedes Mal, wenn der mBot diesen Block benutzt, würfelt er eine **neue Zahl**
zwischen den beiden Zahlen aus. Du bestimmst nur, **von wo bis wo**.

### Teste den Würfel

1. Kategorie **Operatoren** → Ziehe **„zufällige Zahl zwischen (1) und (10)“** in
   die Mitte. Er hängt an nichts – das ist okay.
2. Ändere die **10** in eine **6**. Jetzt ist es ein normaler Würfel.
3. **Klicke** fünfmal auf den Block. Jedes Mal erscheint eine Sprechblase mit
   einer anderen Zahl. 🎲

## Ein neuer Licht-Block: Farben mischen

Bevor wir das Spiel bauen, lernst du noch einen tollen Licht-Block kennen. Er
steht in der Kategorie **Zeigen**:

> **„Einschalten [alle] Licht mit Farbe Rot (255) Grün (0) Blau (0)“**

Die LEDs des mBot haben in Wirklichkeit **drei kleine Lämpchen** in einem: ein
**rotes**, ein **grünes** und ein **blaues**. Mit den drei Zahlen stellst du ein,
wie hell jedes Lämpchen leuchtet: **0** = aus, **255** = ganz hell.

Mischt man die drei, entstehen **neue Farben** – wie beim Malkasten, nur mit
Licht:

| Rot | Grün | Blau | Das siehst du |
|-----|------|------|---------------|
| 255 | 0 | 0 | 🔴 Rot |
| 0 | 255 | 0 | 🟢 Grün |
| 0 | 0 | 255 | 🔵 Blau |
| 255 | 255 | 0 | 🟡 Gelb |
| 255 | 0 | 255 | 🟣 Lila |
| 255 | 255 | 255 | ⚪ Weiß |
| 0 | 0 | 0 | ⚫ **aus** |

> 🧪 **Forscher-Aufgabe:** Zieh den Block in die Mitte, stell die Zahlen aus
> der Tabelle ein und **klicke** auf den Block. Welche Farbe bekommst du mit
> Rot **0**, Grün **255**, Blau **255**? Und mit Rot **255**, Grün **100**,
> Blau **0**?

Merke dir die letzte Zeile: Mit **0, 0, 0** schaltest du die LEDs **aus**. Das
brauchen wir noch oft!

## Schritt für Schritt

Jetzt kommt das Flaschendrehen. Der mBot soll sich **eine zufällige Zeit lang**
drehen. Dadurch bleibt er jedes Mal an einer **anderen Stelle** stehen.

1. Kategorie **Ereignisse** → **„wenn [Leertaste] Taste gedrückt wird“**.

2. Kategorie **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot (255) Grün
   (0) Blau (0)“** darunter. Jetzt bekommt jede Farbe einen eigenen Würfel:
   - Kategorie **Operatoren** → Ziehe **„zufällige Zahl zwischen (1) und (10)“**
     auf das Feld bei **Rot**. Stelle ein: zwischen **0** und **255**.
   - Mach das Gleiche bei **Grün** und bei **Blau**.

   Jetzt leuchtet der mBot bei jedem Dreh in einer **Überraschungsfarbe**! 🌈

3. Kategorie **Aktion** → **„nach rechts drehen mit (50)% Leistung für (1) sek“**
   darunter. Stelle die Leistung auf **60**.

4. Kategorie **Operatoren** → Ziehe noch einen **„zufällige Zahl zwischen (1)
   und (10)“** auf das **Zeit-Feld** des Dreh-Blocks. Stelle ein: zwischen
   **1.5** und **4.5**.

   > 💡 **Warum 1.5 und 4.5 und nicht 1 und 5?** Wenn eine der Zahlen ein
   > **Komma** (bei uns einen Punkt) hat, würfelt der Block auch **Kommazahlen**
   > wie 2.73 oder 3.18. Dann kann der mBot an **viel mehr** verschiedenen
   > Stellen stehen bleiben. Mit 1 und 5 gäbe es nur 1, 2, 3, 4 oder 5 Sekunden.

5. Kategorie **Zeigen** → **„spiele Note [C5] für (0.5) Schläge“** darunter.
   (Klicke auf die Note und wähle **C5**.) Das ist der Ton: „Du bist dran!“

## Dein fertiges Programm

```
wenn [Leertaste] Taste gedrückt wird
  Einschalten [alle] Licht mit Farbe Rot (zufällige Zahl zwischen (0) und (255)) Grün (zufällige Zahl zwischen (0) und (255)) Blau (zufällige Zahl zwischen (0) und (255))
  nach rechts drehen mit (60)% Leistung für (zufällige Zahl zwischen (1.5) und (4.5)) sek
  spiele Note [C5] für (0.5) Schläge
```

## Probier es aus!

1. **Live**-Modus, mBot **verbunden**. Stell ihn auf den Boden **in die Mitte**.
2. Setzt euch im **Kreis** um den mBot.
3. Drück die **Leertaste**. Der mBot leuchtet bunt, dreht sich … dreht sich …
   und bleibt stehen. **Piep!** Wohin schauen seine Ultraschall-Augen? Diese
   Person ist dran! 🎉

Spielideen für die Person, die dran ist:
- ein **Tier nachmachen** 🐒
- einen **Witz** erzählen 😄
- **zehn Hampelmänner** machen
- etwas **Nettes** über die Person links sagen 💛

Drück immer wieder die Leertaste – jedes Mal ist es anders!

### Klappt es nicht? 🔍

- **Der mBot dreht sich immer gleich lang?** Liegt der Zufalls-Block wirklich
  **im Zeit-Feld** des Dreh-Blocks?
- **Die Farbe ist immer gleich?** Prüfe, ob in **jedem** Farb-Feld ein
  Zufalls-Block liegt und ob überall **0** und **255** steht.
- **Das Kabel wickelt sich auf?** Ja, das passiert beim Drehen! 😅 Wickle es ab
  und wieder zurück – oder lies den Tipp in der Herausforderung.

## Was ist passiert?

Jedes Mal, wenn du die Leertaste gedrückt hast, hat der mBot **vier Mal
gewürfelt**: drei Würfel für die Farbe und einen für die Drehzeit. Weil die
Zahlen jedes Mal anders sind, ist auch das Ergebnis jedes Mal anders.

Zufall ist überall in Spielen versteckt: Welche Karte du ziehst, wo ein Monster
auftaucht, was in der Wundertüte ist. Programmierer benutzen dafür genau so
einen Block wie du gerade.

## Kleine Herausforderung 🌟

- **Ohne Kabelsalat:** Ändere den Hut auf **„wenn mBot (mCore) startet“** und
  lade das Programm mit **Hochladen** auf den mBot. Dann dreht er sich ganz
  ohne Kabel bei jedem Einschalten. (Danach musst du für Live die Firmware
  erneuern – siehe [Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus).)
- **Mal links, mal rechts:** Würfle mit **„zufällige Zahl zwischen (1) und
  (2)“**. Baue mit **„wenn < >, dann … sonst“** und **„( ) = (50)“** (aus
  **Operatoren**): Bei **1** dreht er nach links, **sonst** nach rechts.
- **Zufalls-Disco:** Baue eine **„wiederhole fortlaufend“**-Schleife, in der
  der mBot alle **0.3** Sekunden eine neue Zufallsfarbe bekommt. 🪩
- **Zufalls-Melodie:** Baue eine **„wiederhole (10)“**-Schleife. Darin würfelt
  der mBot mit **„zufällige Zahl zwischen (1) und (3)“** und spielt je nach
  Zahl eine andere Note: bei **1** **„spiele Note [C4] für (0.25) Schläge“**,
  bei **2** **E4**, bei **3** **G4**. Tipp: Drei **„wenn < >, dann“**-Blöcke
  mit **„( ) = ( )“** aus **Operatoren**. Klingt das wie ein Roboter, der
  singt? 🤖

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Glücksfee“** verdient! Du kannst jetzt den Zufall in
deine Programme einbauen und Farben mischen.

## Nächste Lektion

In **[Lektion 9](lektion-09-rechnen-hand-theremin.md)** lässt du den mBot
**rechnen** – und verwandelst ihn in ein **Musikinstrument**, das du spielst,
ohne es zu berühren! 🎶
