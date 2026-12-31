# Lektion 6 – Das Tastatur-Rennauto: viele Ereignisse 🎮

**Zeit:** etwa 45 Minuten

## Was du lernst

Bis jetzt hatte jedes Programm **einen** Start-Block. Heute lernst du: Ein
Programm kann **viele Start-Blöcke** haben! Jeder wartet auf sein eigenes
**Ereignis** – zum Beispiel auf eine bestimmte **Taste** auf der Tastatur.

So wird dein mBot zum **ferngesteuerten Rennauto**, das du mit den
**Pfeiltasten** lenkst.

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- **Platz auf dem Boden** und ein langes USB-Kabel.
- Vielleicht ein paar Becher oder Bauklötze für einen **Slalom-Parcours**.

## Die neue Idee: Ereignisse

Ein **Ereignis** ist etwas, das **passiert** – und auf das man **reagiert**:

- Es klingelt an der Tür → du machst auf.
- Der Wecker piept → du stehst auf.
- Das Telefon klingelt → du gehst ran.

Du stehst nicht die ganze Zeit an der Tür und wartest. Du machst irgendwas
anderes, und **wenn** es klingelt, reagierst du.

In mBlock sind Ereignisse die **Hut-Blöcke** aus der Kategorie **Ereignisse**.
Ein Hut wartet geduldig, bis „sein“ Ereignis passiert. Dann startet das
Programm, das unter ihm hängt.

Heute benutzen wir den Hut **„wenn [Leertaste] Taste gedrückt wird“**. Du kannst
darin auswählen, auf **welche** Taste er wartet. Wir bauen **fünf** solche
Hüte – einen für jede Pfeiltaste und einen für die Leertaste.

> 🎲 **Spiel zum Aufwärmen:** Spielt „Ampel-Lauf“: Eine Person ruft Farben.
> **Rot** = stehen bleiben, **Grün** = laufen, **Gelb** = hüpfen. Jede Farbe ist
> ein Ereignis, und jedes Ereignis hat seine eigene Reaktion.

## Ein neuer Fahr-Block: fahren ohne Zeit

Für ein Rennauto brauchen wir einen Fahr-Block, der **nicht nach 1 Sekunde
aufhört**. Der mBot soll so lange fahren, bis wir ihm etwas anderes sagen.

Schau in die Kategorie **Aktion**. Dort gibt es den Block:

> **„[fahre vorwärts] mit (50) % Leistung“**

Er hat **kein** Zeit-Feld! Der mBot fährt los und **hört nicht von selbst auf**.
Im ersten Feld kannst du auswählen:

- **fahre vorwärts**
- **rückwärts bewegen**
- **drehe links**
- **drehe rechts**

Und zum Anhalten nehmen wir den bekannten Block **„stoppe Bewegung“**.

## Schritt für Schritt

### Taste 1: Pfeil nach oben = vorwärts

1. Kategorie **Ereignisse** → Ziehe **„wenn [Leertaste] Taste gedrückt wird“**
   in die Mitte.
2. Klicke auf **[Leertaste]** und wähle **„Pfeil nach oben“**.
3. Kategorie **Aktion** → Ziehe **„[fahre vorwärts] mit (50) % Leistung“**
   darunter.

### Taste 2: Pfeil nach unten = rückwärts

4. Klicke mit der **rechten Maustaste** auf deinen Hut und wähle
   **„Duplizieren“**. Leg die Kopie daneben.
5. Stelle in der Kopie die Taste auf **„Pfeil nach unten“** und im Fahr-Block
   **„rückwärts bewegen“**.

### Tasten 3 und 4: links und rechts

6. Dupliziere noch zweimal. Stelle ein:
   - **„Pfeil nach links“** → **„drehe links“**
   - **„Pfeil nach rechts“** → **„drehe rechts“**

### Taste 5: Leertaste = Bremse

7. Kategorie **Ereignisse** → noch ein **„wenn [Leertaste] Taste gedrückt wird“**.
   Diesmal lässt du **Leertaste** stehen.
8. Kategorie **Aktion** → **„stoppe Bewegung“** darunter.
9. Damit es nach einer richtigen Bremse klingt: Kategorie **Zeigen** →
   **„spiele Note [C4] für (0.25) Schläge“** darunter.

## Dein fertiges Programm

Diesmal hast du **fünf kleine Programme**. Das ist richtig so! Im Bild stehen sie
untereinander. In mBlock ist es egal, wo sie liegen.

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-06-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [Pfeil nach oben] Taste gedrückt wird
  [fahre vorwärts] mit (50) % Leistung

wenn [Pfeil nach unten] Taste gedrückt wird
  [rückwärts bewegen] mit (50) % Leistung

wenn [Pfeil nach links] Taste gedrückt wird
  [drehe links] mit (50) % Leistung

wenn [Pfeil nach rechts] Taste gedrückt wird
  [drehe rechts] mit (50) % Leistung

wenn [Leertaste] Taste gedrückt wird
  stoppe Bewegung
  spiele Note [C4] für (0.25) Schläge
```

</details>

## Probier es aus!

**Live**-Modus, mBot **verbunden**, mBot auf dem Boden.

Diesmal musst du **nichts anklicken**, um zu starten! Die Hüte warten schon.

1. Klicke **einmal** irgendwo auf eine **leere Stelle** in mBlock (damit die
   Tastatur bei mBlock „ankommt“ und nicht woanders).
2. Drück **Pfeil nach oben** – der mBot fährt los! 🏎️
3. Drück **Pfeil nach links** – er dreht sich.
4. Drück die **Leertaste** – Bremse! Er hält an und hupt.

### Rennstrecke bauen 🏁

Stell Becher oder Bauklötze in einer Reihe auf und fahre **Slalom** darum
herum. Wer schafft es, keinen Becher umzuwerfen? Spiel es mit Freunden oder
Geschwistern und stoppt die Zeit!

### Klappt es nicht? 🔍

- **Der mBot reagiert nicht auf die Tasten?** Klicke einmal auf eine leere Stelle
  in mBlock. Wenn du gerade in ein Zahlenfeld tippst, gehen die Tasten in das
  Feld statt an den mBot.
- **Er hört nicht mehr auf zu fahren?** Drück die **Leertaste** – oder klick auf
  **Stopp** ⏹️. Ohne Zeit-Feld fährt der mBot, bis du ihn bremst.
- **Eine Taste macht das Falsche?** Prüfe in jedem Hut, ob die richtige Taste
  **und** die richtige Richtung eingestellt sind.

## Was ist passiert?

Jeder Hut-Block hat **für sich allein** gewartet. Als du **Pfeil nach oben**
gedrückt hast, ist **nur** der Hut mit „Pfeil nach oben“ aufgewacht und hat
sein kleines Programm gestartet. Die anderen Hüte haben weiter geschlafen.

Das ist sehr praktisch: Statt eines riesigen Programms hast du **viele kleine**,
und jedes kümmert sich um **eine** Sache.

Und noch etwas Neues: Der Block **„[fahre vorwärts] mit (50) % Leistung“** hat
die Motoren **eingeschaltet und angelassen**. Der mBot fährt weiter, bis ein
anderer Befehl kommt – zum Beispiel „drehe links“ oder „stoppe Bewegung“.

## Noch ein Hut: die grüne Flagge 🏁

In der Kategorie **Ereignisse** gibt es auch den Hut
**„wenn [grüne Flagge] geklickt wird“** (statt des Wortes siehst du dort eine
kleine grüne Fahne). Er startet, wenn du unter der Bühne auf die **grüne
Flagge** klickst. Das ist praktisch, wenn du **mehrere** Programme **auf
einmal** starten willst – alle Flaggen-Hüte starten gleichzeitig.

Probier es aus:

![Das Programm mit der grünen Flagge als mBlock-Blöcke](bilder/lektion-06-flagge.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  LED [alle] in Farbe [grün] einschalten
  spiele Note [C5] für (0.5) Schläge
```

</details>

Klick auf die grüne Flagge: Dein Rennauto meldet sich **startklar**! 🟢

> 💡 Die grüne Flagge und die Tasten funktionieren **nur im Live-Modus**. Der
> mBot selbst hat ja keine Tastatur.

## Kleine Herausforderung 🌟

- **Hupe:** Baue einen Hut für die Taste **„h“**, der eine lustige Melodie
  spielt.
- **Blinker:** Lass die **linke** LED gelb leuchten, wenn du nach links fährst,
  und die **rechte** LED, wenn du nach rechts fährst. (Tipp: Im LED-Block kannst
  du **[links]** oder **[rechts]** auswählen.)
- **Turbo-Taste:** Baue für die Taste **„t“** einen Hut, der mit **100 %**
  Leistung vorwärts fährt.
- In der Kategorie **Aktion** gibt es noch den Block
  **„linkes Rad dreht mit (50)% der Leistung, rechtes Rad mit (50) %“**. Damit
  kannst du jedes Rad **einzeln** steuern. Was passiert, wenn das linke Rad
  **50** und das rechte Rad **20** bekommt? Der mBot fährt eine **Kurve**!
  Kannst du damit eine sanfte Kurven-Taste bauen?

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Rennfahrer“** verdient! Du weißt jetzt, dass ein
Programm viele Ereignisse haben kann, die alle für sich warten.

## Nächste Lektion

Dein Rennauto fährt immer gleich schnell. In
**[Lektion 7](lektion-07-variablen-das-gaspedal.md)** baust du ein echtes
**Gaspedal**: Mit jedem Tastendruck wird der mBot schneller. Dafür lernst du ein
neues Zauberwort: **Variable**.
