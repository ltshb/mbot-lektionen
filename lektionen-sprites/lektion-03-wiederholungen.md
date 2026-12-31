# Lektion 3 – Immer wieder! Die Schleife 🔁

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute lernst du einen der besten Tricks beim Programmieren: die **Schleife**.
Eine Schleife wiederholt Befehle für dich – du musst sie nur **einmal**
hinschreiben. Das spart eine Menge Arbeit!

## Was du brauchst

- mBlock auf Deutsch (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Den **Panda** als Figur.

## Die neue Idee: die Schleife

Erinnerst du dich an das Viereck aus Lektion 2? Wir haben „gehen + drehen“
**viermal** untereinander gesteckt. Das war viel Arbeit.

Eine **Schleife** ist wie ein Zauberkasten: Du legst Befehle hinein und sagst
*„mach das 4-mal“* – und die Figur wiederholt sie ganz von allein.

Denk an ein Lied mit einem Refrain: Du schreibst den Refrain nicht viermal auf.
Du schreibst ihn einmal hin und dazu: *„4-mal singen“*. Genau das macht eine
Schleife.

> 🎲 **Spiel zum Aufwärmen:** Stell dich hin und mach diesen Befehl:
> „**Wiederhole 5-mal:** Hüpfen, Klatschen.“ Du hast nur **einen** Satz gehört,
> aber **zehn** Sachen gemacht. Das ist eine Schleife!

Es gibt zwei Schleifen, die du heute kennenlernst. Beide findest du in der
Kategorie **Steuerung**:

- **„wiederhole (10)“** – wiederholt genau so oft, wie die Zahl sagt.
- **„wiederhole fortlaufend“** – wiederholt **für immer**, bis du auf Stopp
  drückst.

## Schritt für Schritt (Teil 1: das Viereck – jetzt mit Schleife)

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** in die
   große Fläche.

2. Kategorie **Bewegung** → **„gehe zu x: (-100) y: (-50)“** und
   **„zeige in Richtung (90)“** darunter.

3. Kategorie **Steuerung** → **„wiederhole (10)“** darunter. Schreibe eine
   **4** hinein. Dieser Block hat eine **Öffnung**, in die andere Blöcke
   hineinkommen (wie eine Klammer, die sie umarmt).

4. Kategorie **Bewegung** → **„gehe (100) Schritte“** **in die Öffnung**.

5. Kategorie **Bewegung** → **„drehe ↻ um (90) Grad“** direkt
   darunter, ebenfalls **innerhalb** der Schleife.

Nur **zwei** Blöcke zum Gehen und Drehen statt acht!

![Das Viereck mit der Schleife als mBlock-Blöcke](bilder/lektion-03-teil-1.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gehe zu x: (-100) y: (-50)
  zeige in Richtung (90)
  wiederhole (4)
    gehe (100) Schritte
    drehe ↻ um (90) Grad
```

</details>

Klicke auf die grüne Fahne 🏁. Der Panda läuft wieder ein Viereck – aber dein
Programm ist **viel kürzer**! 🎉

> **Zu schnell?** Steck **„warte (0.3) Sekunde(n)“** in die Schleife, dann kannst
> du besser zuschauen.

## Schritt für Schritt (Teil 2: der Kreistanz 💃)

Jetzt bauen wir etwas, das **für immer** läuft.

1. Das Viereck brauchst du jetzt nicht mehr. Zieh den Block **„gehe zu x: (-100)
   y: (-50)“** unter dem Hut weg – alles darunter kommt mit – und lass ihn bei
   den Blöcken in der Mitte los. So löschst du ihn. Nur der Hut bleibt liegen.

   > 💡 **Warum löschen?** Die grüne Fahne startet **alle** Programme mit einem
   > Fahnen-Hut gleichzeitig. Würden Viereck und Kreistanz zusammen laufen,
   > käme der Panda ganz durcheinander.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** unter den Hut.

3. In die Öffnung steckst du:
   - **„gehe (10) Schritte“** (Bewegung)
   - **„drehe ↻ um (15) Grad“** (Bewegung)
   - **„nächstes Kostüm“** (Aussehen). Ein **Kostüm** ist ein anderes Bild der
     Figur. Der Panda hat zwei davon.
   - **„warte (0.1) Sekunde(n)“** (Steuerung)

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-03-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    gehe (10) Schritte
    drehe ↻ um (15) Grad
    nächstes Kostüm
    warte (0.1) Sekunde(n)
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Der Panda läuft im **Kreis** und wechselt
dabei immer wieder sein Kostüm! 🐼

> **Wie stoppe ich das wieder?** Klicke auf das rote **Stopp-Zeichen** ⏹️.
> Bei einer „fortlaufend“-Schleife hört die Figur sonst nie auf.

### Klappt es nicht? 🔍

- **Der Panda macht alles nur einmal?** Dann liegen die Blöcke **unter** der
  Schleife statt **in** ihrer Öffnung. Zieh sie in die Klammer hinein.
- **Der Panda springt erst nach links unten und läuft ein Stück Viereck?** Dann
  ist das Viereck-Programm noch da. Lösch es wie in Teil 2, Schritt 1.
- **Der Panda läuft keinen Kreis, sondern geradeaus?** Steht im „drehe“-Block
  die **15**?

## Was ist passiert?

Die Schleife hat die Befehle **immer wieder** ausgeführt. Bei „wiederhole
(4)“ hörte sie nach 4 Runden auf, bei „fortlaufend“ läuft sie weiter, bis
**du** stoppst. Weil sich der Panda bei jeder Runde ein Stück dreht, ergibt
sich ein Kreis.

Merke dir: **Wenn du dich beim Programmieren wiederholst, brauchst du
wahrscheinlich eine Schleife.**

## Kleine Herausforderung 🌟

- Lass den Panda ein **Sechseck** laufen (6 Seiten, Drehung 60 Grad).
- Baue mit **„wiederhole (10)“** einen Panda, der genau 10-mal miaut.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Schleifen-Zauberer“** verdient! Du kannst jetzt Befehle
wiederholen lassen, ohne sie mehrmals hinzuschreiben.

## Nächste Lektion

Bis jetzt macht die Figur immer genau das, was du vorher festgelegt hast. In
**[Lektion 4](lektion-04-fuehlen-und-bedingungen.md)** bekommt sie einen
**Sinn**: Sie kann **fühlen**, ob eine Taste gedrückt wird oder sie etwas
berührt, und **selbst entscheiden**, was sie tut.
