# Lektion 18 – Die Schatzsuche: Listen als Gedächtnis 🧠🗺️

**Zeit:** etwa 60 Minuten

## Was du lernst

Eine Variable ist eine Schachtel für **eine** Sache. Aber was, wenn du dir
**viele** Sachen merken willst – der Reihe nach? Dafür gibt es die **Liste**.

Damit baust du einen **Schatzsucher-Roboter**: Du „programmierst“ ihn mit den
**Pfeiltasten**, Schritt für Schritt: vor, vor, links, vor … Der mBot **merkt
sich alles** in seiner Liste. Dann drückst du **Los!** – und er fährt den
ganzen Weg zum Schatz. 💎

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).

  > ⚠️ **Listen funktionieren nur im Live-Modus.** Beim Hochladen versteht
  > der mBot keine Listen.

- Platz auf dem Boden, ein **Schatz** (ein Spielzeug, ein Kuscheltier 🧸) und
  ein paar **Hindernisse** (Bücher, Kissen).

## Die neue Idee: die Liste

> 🎲 **Spiel zum Aufwärmen:** Schreib einen **Einkaufszettel** mit Nummern:
>
> 1. Äpfel 🍎
> 2. Brot 🍞
> 3. Käse 🧀
>
> Jetzt stellt jemand Fragen: „Was ist **Element 2**?“ (Brot!) – „Wie **lang**
> ist der Zettel?“ (3!) – „Schreib **Milch** dazu!“ (Jetzt ist sie 4 lang.)

Eine **Liste** ist genau so ein Zettel:

- Sie hat einen **Namen** (bei uns: **Schritte**).
- Darin stehen **viele Dinge untereinander**, jedes mit einer **Nummer**: 1, 2,
  3 …
- Du kannst Dinge **hinzufügen**, **nachschauen** und **löschen**.

## Die Liste anlegen

1. Kategorie **Variablen** → Knopf **„Neue Liste“**.
2. Name: **Schritte** → **„OK“**.

Auf der Bühne erscheint ein leerer Kasten mit dem Namen **Schritte**. Das ist
dein Einkaufszettel! Darunter steht **Länge 0** – die Liste ist noch leer.

In **Variablen** gibt es jetzt viele neue Blöcke. Die wichtigsten:

| Block | Was er macht | Wie beim Einkaufszettel |
|-------|--------------|--------------------------|
| **„füge (Objekt) zu [Schritte] hinzu“** | schreibt etwas **unten** an die Liste | „Milch“ unten dazuschreiben |
| **„lösche alle Elemente von [Schritte]“** | macht die Liste ganz leer | neuen, leeren Zettel nehmen |
| **„Element (1) von [Schritte]“** | sagt, was an dieser Nummer steht | „Was steht bei Nummer 2?“ |
| **„Länge von [Schritte]“** | sagt, wie viele Dinge in der Liste sind | Zeilen zählen |

> 🧪 **Ausprobieren:** Zieh **„füge (Objekt) zu [Schritte] hinzu“** in die
> Mitte, schreib **vor** statt **Objekt** und klicke dreimal darauf. Schau auf
> die Bühne: Die Liste wächst! Klicke dann auf **„lösche alle Elemente von
> [Schritte]“** – alles weg.

## Der Schatzsucher-Plan

```text
Pfeil nach oben   -> "vor"    in die Liste schreiben
Pfeil nach links  -> "links"  in die Liste schreiben
Pfeil nach rechts -> "rechts" in die Liste schreiben

Leertaste (Los!):
    Fang bei Nummer 1 an.
    Wiederhole so oft, wie die Liste lang ist:
        Schau nach, was bei der Nummer steht.
        "vor"?    -> ein Stück vorwärts fahren
        "links"?  -> nach links drehen
        "rechts"? -> nach rechts drehen
        Nächste Nummer.
```

Um zu wissen, **bei welcher Nummer** wir gerade sind, brauchen wir noch eine
Variable: **Nummer**. Sie ist wie dein **Finger**, der auf dem Einkaufszettel
von Zeile zu Zeile wandert. 👆

## Schritt für Schritt

### Teil 1: Merken

1. **Variablen** → **„Neue Variable“** → Name: **Nummer** → **„OK“**.

2. **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** →
   **Variablen** → **„lösche alle Elemente von [Schritte]“**. So fängst du mit
   einem leeren Zettel an.

3. **Ereignisse** → **„wenn [Pfeil nach oben] Taste gedrückt wird“**:
   - **Variablen** → **„füge (Objekt) zu [Schritte] hinzu“**. Schreib **vor**
     statt **Objekt**.
   - **Zeigen** → **„spiele Note [C4] für (0.25) Schläge“** (als Bestätigung:
     „Hab's mir gemerkt!“).

4. Genauso für **„Pfeil nach links“** → **links** (Note **D4**) und
   **„Pfeil nach rechts“** → **rechts** (Note **E4**).

   > 💡 Schreib die Wörter **genau gleich** – immer klein, ohne Leerzeichen.
   > Für den Computer sind **„vor“** und **„vor “** (mit Leerzeichen)
   > verschiedene Wörter!

### Teil 2: Losfahren

5. **Ereignisse** → **„wenn [Leertaste] Taste gedrückt wird“**.

6. **Variablen** → **„setze [Nummer] auf (1)“**. Der Finger zeigt auf Zeile 1.

7. **Steuerung** → **„wiederhole (10)“**. Auf die 10 kommt: **Variablen** →
   **„Länge von [Schritte]“**.

   > ⚠️ **Achtung, Verwechslungsgefahr!** Es gibt **zwei** Blöcke „Länge von“:
   > einen grünen in **Operatoren** (für Wörter) und einen orangen in
   > **Variablen** (für Listen). Nimm den **orangen** aus **Variablen**, bei dem
   > du **[Schritte]** auswählen kannst.

8. In die Schleife: **Steuerung** → **„wenn < >, dann“**. Die Frage bauen:
   - **Operatoren** → **„( ) = (50)“** in die Lücke.
   - **Variablen** → **„Element (1) von [Schritte]“** ins **linke** Feld.
   - **Variablen** → den runden Block **(Nummer)** auf die **1** in „Element“.
   - Ins **rechte** Feld schreibst du **vor**.
   - Ins Maul: **Aktion** → **„mit (50)% Leistung für (0.6) Sekunden vorwärts
     fahren“**.

9. **Rechtsklick** auf diesen „wenn“-Block → **„Duplizieren“** → darunter
   anhängen (noch in der Schleife). Ändere **vor** in **links** und tausch den
   Fahr-Block gegen **„nach links drehen mit (50)% Leistung für (0.45) Sek.“**.

10. Noch einmal duplizieren: **rechts** und **„nach rechts drehen mit (50)%
    Leistung für (0.45) sek“**.

11. Ganz unten **in** der Schleife: **Variablen** → **„ändere [Nummer] um
    (1)“**. Der Finger rutscht eine Zeile weiter.

12. **Unter** der Schleife: **Zeigen** → **„spiele Note [C5] für (1) Schläge“** –
    „Ziel erreicht!“ 🎉

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-18-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  lösche alle Elemente von [Schritte]

wenn [Pfeil nach oben] Taste gedrückt wird
  füge (vor) zu [Schritte] hinzu
  spiele Note [C4] für (0.25) Schläge

wenn [Pfeil nach links] Taste gedrückt wird
  füge (links) zu [Schritte] hinzu
  spiele Note [D4] für (0.25) Schläge

wenn [Pfeil nach rechts] Taste gedrückt wird
  füge (rechts) zu [Schritte] hinzu
  spiele Note [E4] für (0.25) Schläge

wenn [Leertaste] Taste gedrückt wird
  setze [Nummer] auf (1)
  wiederhole (Länge von [Schritte])
    wenn < (Element (Nummer) von [Schritte]) = (vor) >, dann
      mit (50)% Leistung für (0.6) Sekunden vorwärts fahren
    wenn < (Element (Nummer) von [Schritte]) = (links) >, dann
      nach links drehen mit (50)% Leistung für (0.45) Sek.
    wenn < (Element (Nummer) von [Schritte]) = (rechts) >, dann
      nach rechts drehen mit (50)% Leistung für (0.45) sek
    ändere [Nummer] um (1)
  spiele Note [C5] für (1) Schläge
```

</details>

## Probier es aus: die Schatzsuche! 💎

1. Stell den mBot auf den **Start**. Leg den **Schatz** ein Stück entfernt hin –
   und ein paar **Hindernisse** dazwischen.
2. **Grüne Flagge** 🏁 – die Liste wird leer.
3. **Plane den Weg im Kopf** und drück die Pfeiltasten, zum Beispiel:
   ⬆️ ⬆️ ➡️ ⬆️ ⬅️ ⬆️. Schau dabei auf die Bühne: Die Liste wächst Zeile für
   Zeile!
4. Drück die **Leertaste** – und schau zu, ob der mBot den Schatz findet! 🎉

Zu zweit macht es noch mehr Spaß: Eine Person legt den Schatz und die
Hindernisse, die andere programmiert den Weg. **Wer schafft es mit den
wenigsten Schritten?**

### Klappt es nicht? 🔍

- **Die Liste wächst nicht?** Klicke einmal auf eine leere Stelle in mBlock,
  damit die Tastatur ankommt.
- **Der mBot fährt nicht los?** Liegt im „wiederhole“-Feld wirklich die
  **orange** **„Länge von [Schritte]“** aus **Variablen**?
- **Er macht bei einem Schritt nichts?** Vergleiche die Wörter in der Liste auf
  der Bühne mit den Wörtern in den „wenn“-Blöcken. Sie müssen **genau gleich**
  sein.
- **Er macht immer nur den ersten Schritt?** Hast du **„ändere [Nummer] um
  (1)“** **in** die Schleife gesteckt?
- **Die Drehung ist keine Vierteldrehung?** Passe die **0.45** an deinen mBot
  und deinen Boden an.

## Was ist passiert?

Du hast **zwei Phasen** gebaut – genau wie echte Programmierer:

1. **Programmieren:** Mit den Pfeiltasten hast du Befehle in die Liste
   geschrieben. Der mBot hat noch nichts gemacht, er hat sich nur alles
   **gemerkt**.
2. **Ausführen:** Mit der Leertaste ist der mBot die Liste **Zeile für Zeile**
   durchgegangen. Der Finger **Nummer** zeigte erst auf 1, dann auf 2, dann auf
   3 … und bei jeder Zeile hat der mBot nachgeschaut, was zu tun ist.

Du hast also einen Roboter gebaut, den man **programmieren** kann – ohne
Computer-Blöcke, nur mit Pfeilen! Du hast eine **eigene kleine
Programmiersprache** erfunden. 🤯

Listen sind überall: deine **Playlist** mit Liedern, die **Highscore-Liste** im
Spiel, die **Kontakte** im Handy.

## Kleine Herausforderung 🌟

- **Rückgängig-Taste:** Vertippt? Baue die Taste **„r“**: **„lösche (Länge von
  [Schritte]) von [Schritte]“**. Das löscht immer die **letzte** Zeile. (Der
  Block **„lösche (1) von [Schritte]“** ist in **Variablen**.)
- **Rückwärts-Schritt:** Ergänze **Pfeil nach unten** → **„zurück“** und den
  passenden „wenn“-Block.
- **Tanz-Gedächtnis:** Statt Wegen kannst du **Tanzschritte** speichern! Nimm
  die eigenen Blöcke aus Lektion 15: Taste **1** = „Hüftschwung“, Taste **2** =
  „Pirouette“ … und mit der Leertaste tanzt der mBot die ganze gespeicherte
  Choreografie.
- **Forscher-Aufgabe:** In **Variablen** gibt es noch mehr Listen-Blöcke:
  **„füge (Objekt) an Position (1) von [Schritte] ein“**,
  **„ersetze Element (1) von [Schritte] durch (Objekt)“**,
  **„Element # von (Objekt) in [Schritte]“** und
  **„[Schritte] enthält (Objekt)?“**. Klicke sie an und finde heraus, was sie
  tun!

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Gedächtnis-Künstler“** verdient! Du kannst jetzt
Listen anlegen, füllen und Zeile für Zeile durchgehen.

## Nächste Lektion

Jetzt kennst du **alle** wichtigen Werkzeuge! In der großen Abschluss-Lektion
**[Lektion 19](lektion-19-zustaende-alleskoenner.md)** baust du den
**Alles-Könner**: einen mBot mit mehreren **Modi**, zwischen denen du per
Knopfdruck umschaltest. 🏆
