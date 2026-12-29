# Lektion 7 – Das Gaspedal: Variablen 📦

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute lernst du eine der wichtigsten Ideen beim Programmieren: die
**Variable**. Eine Variable ist ein **Merk-Kästchen**, in dem sich der Computer
eine Zahl merkt. Und das Beste: Die Zahl darin kann sich **verändern**, während
das Programm läuft.

Damit baust du ein **Gaspedal**: Jedes Mal, wenn du **Pfeil nach oben**
drückst, wird dein mBot ein bisschen schneller. 🏎️💨

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- **Viel Platz** auf dem Boden.
- Für das Aufwärm-Spiel: eine kleine **Schachtel**, ein **Zettel** und ein **Stift**.

## Die neue Idee: die Variable

> 🎲 **Spiel zum Aufwärmen:** Nimm eine Schachtel und klebe einen Zettel darauf.
> Schreib auf den Zettel: **Tempo**. Das ist das **Namensschild**.
> Leg einen Zettel mit der Zahl **0** in die Schachtel.
>
> Jetzt spiel das Gaspedal: Jedes Mal, wenn jemand „Gas!“ ruft, holst du den
> Zettel heraus, rechnest **+10** und legst einen neuen Zettel mit der neuen
> Zahl hinein. 0 → 10 → 20 → 30 … Ruft jemand „Bremse!“, kommt wieder eine **0**
> hinein.

Genau das ist eine **Variable**:

- Sie hat einen **Namen** (das Namensschild – bei uns **Tempo**).
- Sie hat einen **Wert** (die Zahl in der Schachtel – zum Beispiel **30**).
- Der Wert kann sich **ändern**. Darum heißt sie „Variable“ – das bedeutet
  „veränderlich“.

Überall, wo du im Programm die Variable **Tempo** einsetzt, schaut der mBot in
die Schachtel und nimmt die Zahl, die **gerade jetzt** darin liegt.

## Die Variable anlegen

1. Klicke auf die Kategorie **Variablen**.
2. Klicke auf den Knopf **„Neue Variable“**.
3. Ein Fenster geht auf. Schreib bei **Variablenname** das Wort **Tempo**.
4. Klicke auf **„OK“**.

Jetzt hast du neue Blöcke! Die wichtigsten:

| Block | Was er macht | Wie mit der Schachtel |
|-------|--------------|------------------------|
| **„(Tempo)“** (rund) | gibt die Zahl heraus, die gerade drin ist | in die Schachtel schauen |
| **„setze [Tempo] auf (0)“** | legt eine neue Zahl hinein | alten Zettel weg, neuen hinein |
| **„ändere [Tempo] um (1)“** | zählt etwas dazu | herausnehmen, dazurechnen, zurücklegen |

Neben dem runden Block **(Tempo)** ist ein **Häkchen** ☑️. Wenn es an ist,
siehst du die Variable oben links auf der **Bühne** (dem Bild rechts oben) –
wie eine Anzeigetafel. Lass das Häkchen **an**. So kannst du immer sehen, was
gerade in der Schachtel liegt!

## Schritt für Schritt

### Teil 1: Der Motor, der in die Schachtel schaut

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** in die
   Mitte ziehen.
2. Kategorie **Variablen** → **„setze [Tempo] auf (0)“** darunter. So startet
   das Rennen immer mit Tempo 0. (Steht im Block ein anderer Name? Klicke auf
   das Auswahlfeld und wähle **Tempo**.)
3. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.
4. Kategorie **Aktion** → **„[fahre vorwärts] mit (50) % Leistung“** in die
   Schleife.
5. Jetzt kommt der Trick: Kategorie **Variablen** → Ziehe den runden Block
   **„(Tempo)“** genau auf die **50** im Fahr-Block. Lass los, wenn das Feld
   weiß umrandet aufleuchtet. Jetzt steht dort **(Tempo)** statt 50!
6. Kategorie **Steuerung** → **„warte (0.1) Sekunde(n)“** noch in die Schleife,
   unter den Fahr-Block. (Schreib **0.1** hinein. Das gibt dem mBot eine kleine
   Verschnaufpause zwischen den Befehlen.)

### Teil 2: Gas geben und bremsen

7. Kategorie **Ereignisse** → **„wenn [Pfeil nach oben] Taste gedrückt wird“**.
8. Kategorie **Variablen** → **„ändere [Tempo] um (10)“** darunter. Schreib
   **10** in das Feld. Das ist dein **Gaspedal**.
9. Noch ein Hut: **„wenn [Pfeil nach unten] Taste gedrückt wird“** →
   **„ändere [Tempo] um (-10)“**. Das Minus-Zeichen **vor** der 10 heißt:
   **10 weniger**. Das ist dein **Langsamer-Pedal**.
10. Noch ein Hut: **„wenn [Leertaste] Taste gedrückt wird“** →
    **„setze [Tempo] auf (0)“**. Das ist deine **Vollbremsung**.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-07-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  setze [Tempo] auf (0)
  wiederhole fortlaufend
    [fahre vorwärts] mit (Tempo) % Leistung
    warte (0.1) Sekunde(n)

wenn [Pfeil nach oben] Taste gedrückt wird
  ändere [Tempo] um (10)

wenn [Pfeil nach unten] Taste gedrückt wird
  ändere [Tempo] um (-10)

wenn [Leertaste] Taste gedrückt wird
  setze [Tempo] auf (0)
```

</details>

## Probier es aus!

1. **Live**-Modus, mBot auf dem Boden mit viel Platz vor sich.
2. Klicke auf die **grüne Flagge** 🏁. Die Anzeige auf der Bühne zeigt
   **Tempo 0**. Der mBot steht.
3. Drück **einmal Pfeil nach oben**: Tempo **10** – die Räder brummen vielleicht
   nur.
4. Drück noch ein paarmal: **20, 30, 40** … Der mBot wird immer schneller! 🚀
5. **Pfeil nach unten** macht ihn langsamer. **Leertaste** = Vollbremsung.

Schau dabei immer auf die **Anzeigetafel** auf der Bühne: Du siehst genau, was
gerade in der Variable steckt.

### Klappt es nicht? 🔍

- **Das Tempo ändert sich, aber der mBot fährt nicht?** Liegt der runde Block
  **(Tempo)** wirklich **im** Fahr-Block? Und hast du auf die **grüne Flagge**
  geklickt, damit die Schleife läuft?
- **Die Tasten machen nichts?** Klicke einmal auf eine **leere Stelle** in
  mBlock, damit die Tastatur bei mBlock ankommt.
- **Bei Tempo 10 fährt er nicht?** Das ist normal: So wenig Kraft reicht oft
  nicht, um die Räder zu drehen. Ab etwa 30 geht es los.

## Was ist passiert?

Die Schleife hat **immer wieder** in die Schachtel **Tempo** geschaut und den
Motor auf genau diese Zahl gestellt. Die Tasten haben die Zahl in der Schachtel
**verändert**. Dadurch hat sich auch der Motor verändert – obwohl du die
Schleife gar nicht angefasst hast!

Das ist die Superkraft von Variablen: **Ein Teil des Programms legt etwas in die
Schachtel, ein anderer Teil holt es heraus.** So können verschiedene Programme
zusammenarbeiten.

Und weißt du was? Du benutzt Variablen schon dein ganzes Leben:

- Der **Punktestand** in einem Spiel ist eine Variable.
- Die **Lautstärke** am Fernseher ist eine Variable.
- Dein **Alter** ist eine Variable – jedes Jahr kommt **1** dazu! 🎂

## Kleine Herausforderung 🌟

- **Tempo-Licht:** Lass den mBot bei jedem Gas-Geben kurz **piepen**. Kannst du
  es so bauen, dass er bei der Vollbremsung **rot** leuchtet?
- **Was passiert unter null?** Drück so oft auf Pfeil nach unten, bis das Tempo
  **-20** ist. Was macht der mBot? Beobachte genau!
- **Tempolimit:** Baue in den Gas-Hut eine Regel ein: **wenn** Tempo **größer
  als 100** ist, **dann** setze Tempo auf 100. (Tipp: Du brauchst
  **„wenn < >, dann“**, den Block **„( ) > (50)“** und den runden Block
  **(Tempo)**.)
- **Kurven-Lenkung:** Baue mit dem Block
  **„linkes Rad dreht mit (50)% der Leistung, rechtes Rad mit (50) %“** und der
  Variable Tempo ein Auto, das immer fährt und das du mit links/rechts
  **lenkst**.

> 💡 In der Kategorie **Variablen** gibt es auch **„zeige Variable [Tempo]“**
> und **„Variable [Tempo] ausblenden“**. Damit kann dein **Programm** die
> Anzeigetafel ein- und ausschalten – so wie das Häkchen.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Schachtel-Meister“** verdient! Du kannst jetzt
Variablen anlegen, verändern und benutzen.

## Nächste Lektion

Bis jetzt war dein mBot immer **berechenbar**: Er macht genau, was du sagst.
In **[Lektion 8](lektion-08-zufall-flaschendrehen.md)** wird er
**überraschend**: Du lernst den **Zufall** kennen und baust ein Partyspiel –
**Flaschendrehen** mit dem mBot!
