# Lektion 3 – Immer wieder! Die Schleife 🔁

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute lernst du einen der besten Tricks beim Programmieren: die **Schleife**.
Eine Schleife wiederholt Befehle für dich – du musst sie nur **einmal**
hinschreiben. Das spart eine Menge Arbeit!

## Was du brauchst

- Deinen mBot, verbunden (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Etwas Platz auf dem Boden.

## Die neue Idee: die Schleife

Erinnerst du dich an das Viereck aus Lektion 2? Wir haben „fahren + drehen“
**viermal** untereinander gesteckt. Das war viel Arbeit, und das Programm war
riesig.

Eine **Schleife** ist wie ein Zauberkasten: Du legst Befehle hinein und sagst
*„Mach das 4-mal“* – und der Roboter wiederholt sie ganz von allein.

Denk an ein Lied mit einem Refrain: Du schreibst den Refrain nicht viermal auf.
Du schreibst ihn einmal hin und dazu: *„4-mal singen“*. Genau das macht eine
Schleife.

> 🎲 **Spiel zum Aufwärmen:** Stell dich hin und mach diesen Befehl:
> „**Wiederhole 5-mal:** Hüpfen, Klatschen.“ Du hast nur **einen** Satz gehört,
> aber **zehn** Sachen gemacht. Das ist eine Schleife!

Es gibt zwei Schleifen, die du heute kennenlernst. Beide findest du in der
Kategorie **Steuerung**:

- **„wiederhole (10)“** – wiederholt genau so oft, wie die Zahl sagt
  (zum Beispiel 4-mal).
- **„wiederhole fortlaufend“** – wiederholt **für immer**, bis du das Programm
  stoppst.

Beide Schleifen sehen aus wie ein **C** oder eine **Klammer**: Sie haben ein
**Maul**, in das du andere Blöcke hineinsteckst. Alles im Maul wird wiederholt.

## Schritt für Schritt (Teil 1: das Viereck – jetzt mit Schleife)

1. Kategorie **Ereignisse** → **„wenn mBot (mCore) startet“** in die Mitte ziehen.

2. Kategorie **Steuerung** → Ziehe **„wiederhole (10)“** darunter. Klicke in das
   Zahlenfeld und schreibe eine **4** hinein.

3. Kategorie **Aktion** → Ziehe
   **„mit (50)% Leistung für (1) Sekunden vorwärts fahren“**
   **in das Maul** der Schleife hinein. (Lass ihn los, wenn der graue Schatten
   **innen** in der Klammer erscheint.)

4. Kategorie **Aktion** → Ziehe
   **„nach rechts drehen mit (50)% Leistung für (1) sek“** direkt darunter,
   ebenfalls **innerhalb** der Schleife. Ändere die Zeit auf **0.5**.

Das war's! Nur **zwei** Fahr-Blöcke statt acht.

![Das Viereck mit der Schleife als mBlock-Blöcke](bilder/lektion-03-teil-1.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  wiederhole (4)
    mit (50)% Leistung für (1) Sekunden vorwärts fahren
    nach rechts drehen mit (50)% Leistung für (0.5) sek
```

</details>

Probiere es aus (Live-Modus, verbunden, auf **„wenn mBot (mCore) startet“**
klicken). Der mBot fährt wieder ein Viereck – aber dein Programm ist **viel
kürzer**! 🎉

> 🧪 **Forscher-Aufgabe:** Ändere die **4** in eine **8**. Was passiert? Und
> was passiert bei einer **2**?

## Schritt für Schritt (Teil 2: die Disco-Schleife 🪩)

Jetzt bauen wir etwas, das **für immer** läuft: eine Blink-Disco.

1. Kategorie **Ereignisse** → nimm einen **neuen** Block
   **„wenn mBot (mCore) startet“** und zieh ihn an eine freie Stelle, weg vom
   Viereck-Programm.

2. Kategorie **Steuerung** → Ziehe **„wiederhole fortlaufend“** darunter.

3. In das Maul steckst du nacheinander diese vier Blöcke:
   - **Zeigen** → **„LED [alle] in Farbe [rot] einschalten“**
   - **Steuerung** → **„warte (0.3) Sekunde(n)“**
   - **Zeigen** → **„LED [alle] in Farbe [blau] einschalten“**
   - **Steuerung** → **„warte (0.3) Sekunde(n)“**

## Dein fertiges Programm

Auf deiner Arbeitsfläche liegen jetzt **zwei** Programme. Im Bild stehen sie
untereinander. In mBlock ist es egal, wo sie liegen:

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-03-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  wiederhole (4)
    mit (50)% Leistung für (1) Sekunden vorwärts fahren
    nach rechts drehen mit (50)% Leistung für (0.5) sek

wenn mBot (mCore) startet
  wiederhole fortlaufend
    LED [alle] in Farbe [rot] einschalten
    warte (0.3) Sekunde(n)
    LED [alle] in Farbe [blau] einschalten
    warte (0.3) Sekunde(n)
```

</details>

## Probier es aus!

Stelle im Geräte-Bereich **Live** ein und achte darauf, dass dein mBot
**verbunden** ist. Klicke dann auf den Hut-Block **über der Disco-Schleife**.
Dein mBot blinkt jetzt **rot–blau–rot–blau …** ohne Ende. 🔴🔵

> **Wie stoppe ich das wieder?** Klicke unter der Bühne (dem Bild links oben)
> auf das rote **Stopp-Zeichen** ⏹️. Bei einer „fortlaufend“-Schleife hört der
> Roboter sonst nie auf.

### Klappt es nicht? 🔍

- **Der mBot macht alles nur einmal?** Dann liegen die Blöcke **unter** der
  Schleife statt **im Maul**. Zieh sie in die Klammer hinein.
- **Die Disco blinkt nicht, sondern bleibt rot oder blau?** Dann fehlt ein
  Warte-Block. Fehlt der **zweite**, springt die Schleife sofort von Blau
  wieder auf Rot – du siehst fast nur **Rot**. Fehlt der **erste**, springt sie
  sofort von Rot auf Blau – du siehst fast nur **Blau**. Bau beide Warte-Blöcke
  ein.

## Was ist passiert?

Die Schleife hat die Befehle **immer wieder** ausgeführt, ohne dass du sie
mehrfach hinschreiben musstest. Bei „wiederhole (4)“ hörte sie nach 4 Runden
auf. Bei „wiederhole fortlaufend“ läuft sie weiter, bis **du** auf Stopp
drückst.

Merke dir diesen Programmierer-Spruch:

> **Wenn du dich beim Programmieren wiederholst, brauchst du wahrscheinlich eine
> Schleife.**

## Kleine Herausforderung 🌟

- Mach aus der Disco eine **echte Tanz-Party**: Lass den mBot in der
  fortlaufenden Schleife nicht nur blinken, sondern auch kurz **nach links und
  nach rechts drehen** – wie ein Hüftschwung.
- Baue mit **„wiederhole (10)“** einen mBot, der genau **10-mal** piept –
  wie ein Countdown. (Tipp: Ohne Warte-Block klingen die Pieptöne wie einer.
  Leg nach jedem Ton ein **„warte (0.2) Sekunde(n)“** dazu.)
- Ganz knifflig: Kannst du eine Schleife **in** eine andere Schleife stecken?
  Zum Beispiel: Wiederhole 3-mal: (4-mal blinken, dann einmal drehen).

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Schleifen-Zauberer“** verdient! Du kannst jetzt Befehle
wiederholen lassen, ohne sie mehrmals hinzuschreiben.

## Nächste Lektion

Bis jetzt macht der mBot immer genau das, was du vorher festgelegt hast. In
**[Lektion 4](lektion-04-sensoren-und-bedingungen.md)** bekommt er einen
**Sinn**: Mit einem **Sensor** kann er die Welt „fühlen“ und **selbst
entscheiden**, was zu tun ist.
