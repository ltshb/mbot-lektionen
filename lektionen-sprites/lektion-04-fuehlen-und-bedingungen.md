# Lektion 4 – Die Figur fühlt: „wenn … dann“ 🤔

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute lernst du, wie deine Figur **Entscheidungen** trifft. Mit dem Block
**„wenn … dann“** tut sie etwas nur dann, **wenn** etwas Bestimmtes
stimmt – zum Beispiel, wenn du eine Taste drückst.

## Was du brauchst

- mBlock auf Deutsch (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Eine Figur auf der Bühne.

## Die neue Idee: Bedingung

Im Alltag entscheidest du ständig:
*„**Wenn** es regnet, **dann** nehme ich einen Schirm mit.“*

Das Wort nach „wenn“ ist eine **Bedingung**. Sie kann nur **wahr** oder
**falsch** sein: Es regnet – oder es regnet nicht. Ist sie wahr, passiert das,
was im „dann“-Teil steht. Ist sie falsch, wird es übersprungen.

Die Figur hat **Fühler** (in der Kategorie **Fühlen**):

- **„wurde Taste [Leertaste] gedrückt?“**
- **„berührt [Mauszeiger]?“**
- **„berührt [Rand]?“**

Diese Blöcke haben eine spitze Form. Sie passen in die spitze Lücke von
**„wenn … dann“**.

## Der Trick mit der Schleife

Eine Bedingung wird nur **einmal** geprüft – genau in dem Moment, in dem das
Programm sie erreicht. Damit die Figur **immer wieder** aufpasst, stecken wir
„wenn … dann“ in eine **„wiederhole fortlaufend“**-Schleife (die kennst du
aus Lektion 3).

## Schritt für Schritt

Die Katze **bewegt sich nach rechts**, solange du die **Pfeiltaste rechts**
gedrückt hältst, und **miaut**, wenn du die **Leertaste** drückst.

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** in die Mitte.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.

3. Kategorie **Steuerung** → **„wenn < >, dann“** **in die Schleife**.

4. Kategorie **Fühlen** → **„wurde Taste [Leertaste] gedrückt?“** in die spitze
   Lücke bei „wenn“. Klicke auf das Feld und wähle **Pfeil nach rechts**.

5. Kategorie **Bewegung** → **„gehe (10) Schritte“** in die Öffnung von
   „dann“.

6. Ziehe ein **zweites „wenn < >, dann“** direkt **unter** das erste (noch in
   der Schleife). Setze **„wurde Taste [Leertaste] gedrückt?“** ein und lass
   **Leertaste** stehen.

7. Kategorie **Klang** → **„spiele (Miau) ganz“** in die Öffnung des
   zweiten „dann“.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-04-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn <wurde Taste [Pfeil nach rechts] gedrückt?>, dann
      gehe (10) Schritte
    wenn <wurde Taste [Leertaste] gedrückt?>, dann
      spiele [Miau] ganz
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Halte jetzt die **Pfeiltaste rechts**
gedrückt: Die Katze läuft los. Lässt du los, bleibt sie stehen. Drückst du
die **Leertaste**, miaut sie. 🐱

Vergiss nicht, am Ende den roten **Stopp** ⏹️ zu klicken.

## Was ist passiert?

Die Schleife hat **immer wieder** nachgeschaut: „Ist die Taste gedrückt?“
Wenn **ja** (wahr), hat die Katze den „dann“-Teil ausgeführt. Wenn **nein**
(falsch), hat sie nichts getan und sofort wieder nachgeschaut. Das geht so
schnell, dass es dir vorkommt, als würde die Katze sofort reagieren.

## Kleine Herausforderung 🌟

- Baue noch ein „wenn“ dazu: **Pfeil nach links** → **„drehe ↺ um (5) Grad“**
  (der „drehe“-Block mit dem Pfeil nach links). Jetzt kannst du die Katze
  steuern!
- Lass die Katze **„Aua!“** sagen, wenn sie den **Rand** berührt. (Tipp:
  **„berührt [Rand]?“** aus **Fühlen** und **„gebe (Aua!) für (1) Sekunden
  aus“** aus **Aussehen**.)

## Nächste Lektion

In **[Lektion 5](lektion-05-katz-und-maus.md)** lernst du **„wenn … dann …
sonst“** und baust zusammen mit der Schleife ein kleines **Spiel**: Die
Katze jagt den Mauszeiger!
