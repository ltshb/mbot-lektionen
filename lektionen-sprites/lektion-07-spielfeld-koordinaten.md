# Lektion 7 – Die Karte vom Spielfeld: x und y 🗺️

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute lernst du, wie der Computer weiß, **wo** eine Figur auf der Bühne steht.
Dafür gibt es zwei Zahlen: **x** und **y**. Man nennt sie **Koordinaten**.

Damit kann dein Spieler in **alle vier Richtungen** laufen. Und du baust ein
**Tor**: Kommt der Ball hinein, springt er zurück zum **Anstoßpunkt**. 🥅

## Was du brauchst

- Dein Fußball-Projekt aus **[Lektion 6](lektion-06-anpfiff-zwei-figuren.md)**
  mit den Figuren **Spieler** und **Ball**.

## Die neue Idee: Koordinaten

> 🎲 **Spiel zum Aufwärmen:** Kennst du „Schiffe versenken“? Dort sagt man zum
> Beispiel *„B3“* und jeder weiß genau, welches Kästchen gemeint ist: Spalte B,
> Zeile 3. Mal ein kleines Raster auf ein Blatt, versteck einen Punkt darin und
> lass jemanden raten. Mit **zwei Angaben** findet man jeden Platz!

Die Bühne ist wie so ein Raster. Jeder Platz hat zwei Zahlen:

- **x** sagt, wie weit **links oder rechts**. Ganz links ist **-240**, ganz
  rechts ist **240**.
- **y** sagt, wie weit **oben oder unten**. Ganz unten ist **-180**, ganz oben
  ist **180**.
- Genau in der **Mitte** ist **x: 0, y: 0**. Dort ist unser **Anstoßpunkt**.

```text
                 y: 180 (oben)
                      |
 x: -240 (links) ---- 0 ---- x: 240 (rechts)
                      |
                 y: -180 (unten)
```

Ein Minus-Zeichen heißt also: **links** von der Mitte (bei x) oder **unter**
der Mitte (bei y).

Den Block **„gehe zu x: ( ) y: ( )“** kennst du schon seit Lektion 2. Jetzt
weißt du, was die Zahlen bedeuten! Dazu kommen zwei neue Blöcke aus
**Bewegung**:

| Block | Was er macht |
|-------|--------------|
| **„ändere x um (10)“** | ein Stück nach **rechts** (mit **-10** nach **links**) |
| **„ändere y um (10)“** | ein Stück nach **oben** (mit **-10** nach **unten**) |

> 🧪 **Forscher-Aufgabe:** Ziehe einen Block **„gehe zu x: ( ) y: ( )“** in die
> Mitte, aber hänge ihn an nichts an. Schreib **200** und **150** hinein und
> **klicke auf den Block**. Wo ist die Figur jetzt? Probiere auch **-200** und
> **-150**. Und **0** und **0**?

## Schritt für Schritt

### Teil 1: Das Tor aufstellen

1. Klicke im Bereich **Figuren** auf **Hinzufügen** ➕. Ein Fußballtor gibt es
   in der **Figurenbibliothek** leider nicht. Aber dem Computer ist egal, wie
   das Tor aussieht! Nimm zum Beispiel eine **Tür**: Tippe **door** ins
   Suchfeld (die Namen sind auf Englisch) und klicke **Door1** an. Oder einen
   **Baum**: **tree**. Klicke dann auf **OK**.
2. Nenne die neue Figur **Tor**.
3. Das Tor bekommt ein ganz kurzes Programm: Kategorie **Ereignisse** →
   **„wenn [grüne Flagge] geklickt wird“**, darunter **„gehe zu x: (210)
   y: (0)“** aus **Bewegung**. 210 ist fast ganz rechts.

### Teil 2: Der Spieler läuft überall hin

4. Klicke auf den **Spieler**. Nimm **„gehe (10) Schritte“** und
   **„gehe (-10) Schritte“** aus den „wenn“-Blöcken heraus und zieh sie ganz
   nach links zu den Blöcken zurück. Lass sie dort los – so löschst du Blöcke.
5. Steck stattdessen **„ändere x um (10)“** in das „wenn“ mit **Pfeil nach
   rechts** und **„ändere x um (-10)“** in das „wenn“ mit **Pfeil nach links**.
6. Baue zwei neue **„wenn < >, dann“** dazu (noch in der Schleife):
   - **Pfeil nach oben** → **„ändere y um (10)“**
   - **Pfeil nach unten** → **„ändere y um (-10)“**

### Teil 3: Der Ball erkennt das Tor

Klicke auf den **Ball**. Sein Dribbel-Programm bleibt, wie es ist. Wir bauen
daneben ein **zweites** Programm für den Ball. Erinnerst du dich an Lektion 6?
Programme laufen **gleichzeitig**. Das klappt auch, wenn **eine** Figur zwei
Programme hat.

7. Ein **neuer** Block **„wenn [grüne Flagge] geklickt wird“** an eine freie
   Stelle.
8. Darunter **„wiederhole fortlaufend“**, darin **„wenn < >, dann“** mit
   **„berührt [Tor]?“**.
9. In die Öffnung von „dann“:
   - **„gebe (Tor!) für (1) Sekunden aus“** (Aussehen)
   - **„gehe zu x: (0) y: (0)“** (Bewegung) – zurück zum Anstoßpunkt!

## Dein fertiges Programm

Figur **Tor**:

![Das Programm vom Tor als mBlock-Blöcke](bilder/lektion-07-tor.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gehe zu x: (210) y: (0)
```

</details>

Figur **Spieler**:

![Das Programm vom Spieler als mBlock-Blöcke](bilder/lektion-07-spieler.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gehe zu x: (-150) y: (0)
  zeige in Richtung (90)
  wiederhole fortlaufend
    wenn <wurde Taste [Pfeil nach rechts] gedrückt?>, dann
      ändere x um (10)
    wenn <wurde Taste [Pfeil nach links] gedrückt?>, dann
      ändere x um (-10)
    wenn <wurde Taste [Pfeil nach oben] gedrückt?>, dann
      ändere y um (10)
    wenn <wurde Taste [Pfeil nach unten] gedrückt?>, dann
      ändere y um (-10)
```

</details>

Figur **Ball** (zwei Programme). Im Bild stehen sie untereinander. In mBlock ist
es egal, wo sie liegen:

![Die zwei Programme vom Ball als mBlock-Blöcke](bilder/lektion-07-ball.svg)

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

wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn <berührt [Tor]?>, dann
      gebe (Tor!) für (1) Sekunden aus
      gehe zu x: (0) y: (0)
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Jetzt kannst du mit allen vier Pfeiltasten
übers Feld laufen. Lauf **hinter** den Ball (links von ihm) und dribble ihn
nach rechts ins Tor. Der Ball ruft **„Tor!“** und springt zurück in die Mitte. ⚽🥅

### Klappt es nicht? 🔍

- **Der Ball hüpft am Tor vorbei?** Ziele genauer! Der Ball springt immer
  **weg vom Spieler**. Stell dich also genau auf die andere Seite des Balls.
- **Kein „Tor!“?** Steht im „berührt“-Block wirklich **Tor**? Und läuft das
  zweite Ball-Programm? (Es braucht seinen eigenen grünen Fahnen-Hut.)
- **Das Tor steht nicht rechts?** Hast du beim Tor **210** bei x geschrieben
  und nicht bei y?

## Was ist passiert?

Die Bühne ist eine **Karte**. Mit **„ändere x um“** und **„ändere y um“** hat
dein Spieler seine Koordinaten verändert – rechts, links, oben, unten. Mit
**„gehe zu x: (0) y: (0)“** ist der Ball direkt zur Mitte gesprungen, ganz egal,
wo er vorher war.

Der Ball hat jetzt **zwei Programme**. Eins kümmert sich ums Dribbeln, das
andere passt auf das Tor auf. Beide laufen gleichzeitig – genau wie die
Programme von Spieler und Ball in Lektion 6.

## Kleine Herausforderung 🌟

- **Andere Startplätze:** Stell den Spieler am Anfang **unten links** auf.
  Welche Zahlen brauchst du bei x und y? (Tipp: Schau dir die Karte oben an.)
- **Wo bin ich?** Klicke auf den **Spieler**. In **Bewegung** gibt es ganz
  unten die runden Blöcke **(x-Position)** und **(y-Position)**. Setz ein
  Häkchen ☑️ davor. Jetzt siehst du auf der Bühne, wo dein Spieler gerade
  steht!

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Platzwart“** verdient! Du kennst jetzt jeden Platz auf
dem Spielfeld.

## Nächste Lektion

Wie viele Tore hast du schon geschossen? Hast du mitgezählt? In
**[Lektion 8](lektion-08-variablen-anzeigetafel.md)** zählt der Computer für
dich: Du baust eine **Anzeigetafel**! 📟
