# Lektion 6 – Anpfiff! Zwei Figuren spielen zusammen ⚽

**Zeit:** etwa 50 Minuten

## Was du lernst

Ab heute baust du in fünf Lektionen ein eigenes **Fußballspiel**! ⚽🥅

Heute lernst du: Ein Projekt kann **mehrere Figuren** haben. **Jede Figur hat
ihr eigenes Programm** – und alle Programme laufen **gleichzeitig**.

Am Ende steuerst du einen **Spieler** mit den Pfeiltasten, und wenn er den
**Ball** berührt, hüpft der Ball ein Stück weiter. So kann dein Spieler
**dribbeln**!

## Was du brauchst

- mBlock auf Deutsch (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Du kennst schon **„wenn … dann“** und **„wiederhole fortlaufend“** (Lektion 3 bis 5).

## Die neue Idee: Jede Figur hat ihr eigenes Programm

> 🎲 **Spiel zum Aufwärmen:** Spielt zu zweit. Eine Person ist der **Spieler**,
> die andere der **Ball**. Jede bekommt einen eigenen Zettel mit ihrer Regel:
>
> - Zettel **Spieler**: *„Geh langsam auf den Ball zu.“*
> - Zettel **Ball**: *„Immer wenn der Spieler dich berührt, mach 3 Schritte
>   von ihm weg.“*
>
> Jetzt spielt los! Jeder schaut **nur auf seinen eigenen Zettel** – und
> trotzdem entsteht zusammen ein Fußballspiel.

Genau so ist es in mBlock:

- Unter der Bühne siehst du den Bereich **Figuren**. Dort stehen alle Figuren
  deines Projekts.
- Klickst du eine Figur an, siehst du in der Mitte **nur ihr Programm**. Das ist
  ihr „Zettel“.
- Klickst du auf die grüne **Fahne** 🏁, starten **alle** Programme **gleichzeitig**.

## Schritt für Schritt

### Teil 1: Das Spielfeld vorbereiten

1. Fang mit einem **neuen Projekt** an. Deine Figur, der **Panda**, ist unser
   **Spieler**.
2. **Gib ihr einen Namen:** Klicke im Bereich **Figuren** auf die Figur. Du
   siehst ihren Namen in einem Feld. Klicke hinein, lösche den alten Namen und
   schreibe **Spieler**.
3. **Den Ball holen:** Klicke im Bereich **Figuren** auf **Hinzufügen** (das
   Plus-Zeichen ➕). Die **Figurenbibliothek** öffnet sich. Tippe oben in das
   Suchfeld **Ball**, klicke einen Ball an (zum Beispiel **Soccer Ball**) und
   dann unten auf **OK**. Nenne die neue Figur **Ball**.
4. *(Freiwillig, aber schön)* **Ein Rasen:** Klicke über der Figurenliste auf
   den Reiter **Hintergrund**. Dort siehst du ein kleines Bild mit einem runden
   **+**. Klicke auf das **+**. Tippe in der **Hintergrund-Bibliothek**
   **football** ins Suchfeld, klicke zum Beispiel **Football field1** an und
   dann auf **OK**. Klicke danach wieder auf den Reiter **Figuren**.

> 💡 **Die Namen in den Bibliotheken sind auf Englisch.** Ein deutsches Wort
> wie „Fußball“ findet nichts, „football“ schon. Kennst du das englische Wort
> nicht? Klicke oben auf eine Gruppe, zum Beispiel **Sport**, und schau dich
> um.

> 💡 **Figur zu groß?** Klicke sie an und benutze den Block
> **„setze Größe auf (50) %“** aus **Aussehen**. Klicke einmal auf den Block –
> schon ist die Figur kleiner.

### Teil 2: Das Programm des Spielers

Klicke im Bereich **Figuren** auf den **Spieler**. Jetzt baust du *sein* Programm.

5. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** in die Mitte.
6. Kategorie **Bewegung** → **„gehe zu x: (-150) y: (0)“** darunter. So steht der
   Spieler am Anfang immer links.
7. Kategorie **Bewegung** → **„zeige in Richtung (90)“** darunter. 90 heißt:
   nach rechts schauen.
8. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.
9. Kategorie **Steuerung** → **„wenn < >, dann“** in die Schleife. In die sechseckige
   Lücke kommt **„wurde Taste [Pfeil nach rechts] gedrückt?“** aus **Fühlen**.
   In die Öffnung kommt **„gehe (10) Schritte“** aus **Bewegung**.
10. Ein zweites **„wenn < >, dann“** darunter, noch in der Schleife: Taste
    **Pfeil nach links**, und darin **„gehe (-10) Schritte“**. Das **Minus** vor
    der 10 heißt: **rückwärts** gehen.

### Teil 3: Das Programm des Balls

Klicke im Bereich **Figuren** auf den **Ball**. Die Mitte ist jetzt leer – der
Ball hat noch keinen eigenen Zettel. Das Programm des Spielers ist aber nicht
weg! Es gehört nur zur anderen Figur.

11. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.
12. Kategorie **Bewegung** → **„gehe zu x: (0) y: (0)“** darunter. Das ist die
    Mitte des Spielfelds.
13. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.
14. Kategorie **Steuerung** → **„wenn < >, dann“** in die Schleife. In die Lücke
    kommt **„berührt [Mauszeiger]?“** aus **Fühlen**. Klicke auf das Feld und
    wähle **Spieler**.
15. Jetzt bringst du dem Ball das **Wegspringen** bei. In die Öffnung von
    „dann“ steckst du nacheinander vier Blöcke aus **Bewegung**:
    - **„zeige auf [Spieler]“** – der Ball schaut zum Spieler …
    - **„drehe ↻ um (180) Grad“** – … und dreht sich um. Jetzt schaut er
      **weg** vom Spieler. (180 Grad ist eine halbe Drehung, das kennst du aus
      Lektion 2.)
    - **„gehe (30) Schritte“** – der Ball hüpft ein Stück weg.
    - **„pralle vom Rand ab“** – ein neuer Block: Er passt auf, dass der Ball
      am Rand **ganz auf dem Spielfeld** bleibt, wie an einer Bande.

## Dein fertiges Programm

Figur **Spieler**:

![Das Programm vom Spieler als mBlock-Blöcke](bilder/lektion-06-spieler.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gehe zu x: (-150) y: (0)
  zeige in Richtung (90)
  wiederhole fortlaufend
    wenn <wurde Taste [Pfeil nach rechts] gedrückt?>, dann
      gehe (10) Schritte
    wenn <wurde Taste [Pfeil nach links] gedrückt?>, dann
      gehe (-10) Schritte
```

</details>

Figur **Ball**:

![Das Programm vom Ball als mBlock-Blöcke](bilder/lektion-06-ball.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gehe zu x: (0) y: (0)
  wiederhole fortlaufend
    wenn <berührt [Spieler]?>, dann
      zeige auf [Spieler]
      drehe ↻ um (180) Grad
      gehe (30) Schritte
      pralle vom Rand ab
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Der Spieler steht links, der Ball in der
Mitte. Halte **Pfeil nach rechts** gedrückt: Der Spieler läuft zum Ball und
schiebt ihn vor sich her – er **dribbelt**! ⚽💨 Lauf bis zum Rand: Der Ball
bleibt auf dem Spielfeld liegen. Mit **Pfeil nach links** läufst du zurück.

Zum Beenden: roter **Stopp** ⏹️.

### Klappt es nicht? 🔍

- **Der Spieler bewegt sich nicht?** Klicke einmal auf die **Bühne**, damit die
  Tastatur bei mBlock ankommt. Und schau nach: Hast du das Programm wirklich
  beim **Spieler** gebaut und nicht beim Ball?
- **Der Ball bewegt sich nicht?** Steht im „berührt“-Block wirklich **Spieler**
  und nicht „Mauszeiger“?
- **In der Liste steht kein „Spieler“?** Dann hat deine Figur noch ihren alten
  Namen (zum Beispiel „Panda“). Wähle einfach diesen Namen.
- **Ein Programm ist verschwunden?** Keine Sorge! Klicke im Bereich **Figuren**
  auf die andere Figur. Jede Figur zeigt nur **ihr eigenes** Programm.

## Was ist passiert?

Du hast zwei Programme geschrieben – eins für den Spieler, eins für den Ball.
Die grüne Fahne hat **beide gleichzeitig** gestartet.

Der Spieler kümmert sich nur um die **Pfeiltasten**. Der Ball kümmert sich nur
darum, ob der **Spieler ihn berührt**. Keiner weiß, was im Programm des anderen
steht – und trotzdem spielen sie zusammen Fußball!

So funktionieren fast alle Computerspiele: Viele Figuren, und jede hat ihr
eigenes kleines Programm.

## Kleine Herausforderung 🌟

- **Weiter oder kürzer:** Ändere im Ball die **30** auf **10** oder auf
  **80**. Wie fühlt sich das Dribbeln jetzt an?
- **Ein Klang:** Lass den Ball bei jeder Berührung einen Klang spielen. (Tipp:
  **„spiele [ ]“** aus **Klang**.)
- **Für Profis – ein echter Schuss:** Statt zu hüpfen, soll der Ball **rollen**.
  Hol dir **„wiederhole (10)“** aus **Steuerung** und leg es in das „dann“,
  unter „drehe ↻ um (180) Grad“. Schieb dann **„gehe (30) Schritte“** und
  **„pralle vom Rand ab“** **in** diese neue Schleife und ändere die **30** auf
  **10**. Jetzt rollt der Ball in 10 kleinen Schritten davon – und prallt
  sogar richtig an der Bande ab! Die nächsten Lektionen zeigen aber wieder die
  einfache Version.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Mannschafts-Kapitän“** verdient! Du kannst jetzt
mehrere Figuren gleichzeitig programmieren.

## Nächste Lektion

Bis jetzt läuft dein Spieler nur nach links und rechts. In
**[Lektion 7](lektion-07-spielfeld-koordinaten.md)** lernst du die **Karte des
Spielfelds** kennen – dann kann er überall hin. Und du baust ein **Tor**! 🥅
