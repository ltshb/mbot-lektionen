# Lektion 21 – Der Radar-Kopf: umschauen und vergleichen 📡

**Zeit:** etwa 60 Minuten

## Was du lernst

Bisher wusste dein mBot nur: *„Da ist etwas vor mir.“* Heute lernt er, sich
**umzuschauen**. Er misst links, misst rechts, **merkt** sich beide Zahlen und
**vergleicht** sie. So weiß er, **auf welcher Seite** etwas ist.

Am Ende spielst du mit deiner Katze: *„Wo ist meine Hand?“* 🐱✋

## Was du brauchst

- Deine Katze aus **[Lektion 20](lektion-20-servo-kopfschuettel-katze.md)**: Der
  Servo sitzt vorne mit dem Ultraschallsensor darauf, das Rücklicht hinten.
- Das USB-Kabel und volle Batterien.
- Freien Platz links, rechts und vor dem mBot, etwa **einen halben Meter**.

> 💡 War bei dir in Lektion 20 links und rechts **vertauscht**? Dann tausche hier
> überall **50** und **130**.

> 🧩 Den Servo-Block und den RGB-LED-Block findest du in der Kategorie
> **Servo Pack**. Fehlt sie links? Dann hol sie wieder, wie in
> **[Lektion 20](lektion-20-servo-kopfschuettel-katze.md#vorher-die-servo-blöcke-holen)**.

## Die neue Idee: messen, merken, vergleichen

> 🎲 **Spiel zum Aufwärmen:** Mach die Augen zu und halte dir ein **Ohr** zu. Ein
> Freund stellt sich links oder rechts neben dich und summt leise. Dreh den Kopf
> erst zur einen Seite, dann zur anderen. **Wo war es lauter?** Dort steht dein
> Freund!

Du hast dabei drei Dinge gemacht:

1. **Messen:** auf jeder Seite einmal horchen.
2. **Merken:** Du musstest noch wissen, wie laut es auf der **ersten** Seite war.
3. **Vergleichen:** Welche Seite war lauter?

Dein mBot hat nur **einen** Ultraschallsensor. Er kann also nicht gleichzeitig
nach links und nach rechts schauen. Darum braucht er zwei **Merk-Kästchen**. Das
sind **Variablen** wie in Lektion 7:

| Variable | Was darin liegt |
|----------|-----------------|
| **Links** | die Entfernung, die er links gemessen hat |
| **Rechts** | die Entfernung, die er rechts gemessen hat |

Die **kleinere** Zahl gewinnt. Denn klein heißt: Dort ist etwas **näher**.

| Links | Rechts | Wo ist die Hand? |
|-------|--------|------------------|
| 15 | 80 | **links** |
| 120 | 20 | **rechts** |
| 90 | 110 | **nirgends** – beide Zahlen sind groß |

## So denkt unser Roboter

```text
Immer wieder:
    Kopf nach links drehen, messen, Zahl in "Links" merken.
    Kopf nach rechts drehen, messen, Zahl in "Rechts" merken.
    Sind beide Zahlen größer als 30?
        JA   -> Niemand da. Nach vorne schauen, Rücklicht aus.
        NEIN -> Ist Links kleiner als Rechts?
                    JA   -> nach links schauen, Rücklicht blau
                    NEIN -> nach rechts schauen, Rücklicht gelb
```

## Schritt für Schritt

### Teil 1: Umschauen und merken

1. **Variablen** → **„Neue Variable“** → Name **Links** → **„OK“**. Mach das
   Gleiche noch einmal mit dem Namen **Rechts**. Lass die Häkchen ☑️ an.
2. **Ereignisse** → **„wenn mBot (mCore) startet“**.
3. **Steuerung** → **„wiederhole fortlaufend“** darunter.
4. In die Schleife kommt der Blick nach **links**:
   - **Servo Pack** → **„Servo [port4] [slot2] auf (130) Grad eingestellt“**
   - **Steuerung** → **„warte (0.4) Sekunde(n)“**
   - **Variablen** → **„setze [Links] auf (0)“**. Zieh aus **Fühlen** den Block
     **„ultrasonic sensor [port3] distance(cm)“** auf die **0**.
5. Darunter kommt der Blick nach **rechts**:
   - Servo-Block mit **50**
   - **„warte (0.4) Sekunde(n)“**
   - **„setze [Rechts] auf (0)“**, wieder mit dem Ultraschall-Block auf der 0

> **Warum erst warten, dann messen?** Beim Fotografieren hältst du auch still,
> bevor du abdrückst. Misst der mBot zu früh, schaut der Kopf noch gar nicht zur
> Seite.

> 🧪 **Forscher-Aufgabe:** Klicke jetzt schon auf den Hut und schau auf die
> **Bühne**. Dort stehen **Links** und **Rechts**. Halte die Hand auf eine Seite
> des mBot. Welche Zahl wird klein?

### Teil 2: Vergleichen

Weiter in der Schleife, **unter** den Messungen:

6. **Steuerung** → **„wenn < >, dann … sonst“**. In die Lücke kommt aus
   **Operatoren** der Block **„< > und < >“** (Lektion 10):
   - in die linke Lücke: **„(Links) > (30)“**
   - in die rechte Lücke: **„(Rechts) > (30)“**
7. Ins Maul **dann** (niemand da):
   - Servo-Block mit **90**
   - **Servo Pack** → **„RGB-LED [port1] leuchtet an Position [alle / alles] in
     den Farben Rot (0) Grün (0) Blau (0)“**. Dreimal 0 heißt **aus**.
8. Ins Maul **sonst** kommt **noch ein** **„wenn < >, dann … sonst“** mit der
   Frage **„(Links) < (Rechts)“**. Verschachteln kennst du aus Lektion 13.
   - **dann:** Servo-Block mit **130** und RGB-LED-Block mit Rot **0**, Grün
     **0**, Blau **255** (**blau**)
   - **sonst:** Servo-Block mit **50** und RGB-LED-Block mit Rot **255**, Grün
     **150**, Blau **0** (**gelb**)
9. Ganz unten in die große Schleife, unter alle „wenn“-Blöcke:
   **„warte (1) Sekunde(n)“**. So siehst du gut, wohin die Katze zeigt.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-21-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  wiederhole fortlaufend
    Servo [port4] [slot2] auf (130) Grad eingestellt
    warte (0.4) Sekunde(n)
    setze [Links] auf (ultrasonic sensor [port3] distance(cm))
    Servo [port4] [slot2] auf (50) Grad eingestellt
    warte (0.4) Sekunde(n)
    setze [Rechts] auf (ultrasonic sensor [port3] distance(cm))
    wenn < < (Links) > (30) > und < (Rechts) > (30) > >, dann
      Servo [port4] [slot2] auf (90) Grad eingestellt
      RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (0) Grün (0) Blau (0)
    sonst
      wenn < (Links) < (Rechts) >, dann
        Servo [port4] [slot2] auf (130) Grad eingestellt
        RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (0) Grün (0) Blau (255)
      sonst
        Servo [port4] [slot2] auf (50) Grad eingestellt
        RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (150) Blau (0)
    warte (1) Sekunde(n)
```

</details>

## Probier es aus!

1. **Live**-Modus, mBot **verbunden**. Klicke auf den Hut. Die Katze schaut nach
   links, nach rechts und dann nach vorne.
2. Halte deine Hand schräg **links** vor die Katze, etwa **15 cm** entfernt. Zeig
   ihr die **flache Handfläche** und halte still.
3. Die Katze schaut sich um, dreht den Kopf **zu deiner Hand**, und das Rücklicht
   wird **blau**! 🔵
4. Jetzt die Hand nach **rechts**. Das Rücklicht wird **gelb**. 🟡
5. Versteck die Hand. Die Katze schaut nach vorne, das Licht geht aus.

### Klappt es nicht? 🔍

- **Gar nichts klappt, oder ein Teil bleibt still?** Mach den
  **[Kabel-Test aus Lektion 20](lektion-20-servo-kopfschuettel-katze.md#teil-2-der-kabel-test)**.
- **Sie schaut immer zur falschen Seite?** Dann sind links und rechts bei dir
  vertauscht. Tausche überall **50** und **130**.
- **Sie findet immer etwas, auch ohne Hand?** Steht ein Buch oder eine Wand in
  der Nähe? Mach Platz oder mach beide **30** kleiner, zum Beispiel **20**.
- **Sie findet die Hand nicht?** Halte die Handfläche genau **zum Kopf**, so hoch
  wie die „Augen“. Der Ton muss von der Hand **zurückprallen** wie ein Ball.
- **Sie verwechselt die Seiten manchmal?** Mach das Warten vor dem Messen länger
  (**0.6**).

## Was ist passiert?

Mit nur **einem** Sensor hat dein mBot **zwei** Richtungen untersucht. Das geht,
weil er sich die erste Zahl in einer Variable **gemerkt** hat, während er die
zweite gemessen hat. Danach hat er beide Zahlen **verglichen**.

Genau so arbeitet ein **Radar** am Flughafen: Es dreht sich, misst in jede
Richtung und merkt sich, wo Flugzeuge sind. Auch manche Staubsauger-Roboter
drehen ihren Sensor im Kreis und bauen sich so eine Karte vom Zimmer. 🗺️

## Kleine Herausforderung 🌟

- **Miau links, Miau rechts:** Spiele links einen **hohen** und rechts einen
  **tiefen** Ton.
- **Umgekehrte Katze:** Lass sie beleidigt **wegschauen**, immer zur anderen
  Seite. 😼
- **Drei Blicke:** Miss auch **vorne** (90 Grad) und merk dir die Zahl in einer
  dritten Variable **Vorne**. Die brauchst du in der nächsten Lektion!

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Radar-Forscher“** verdient! Dein mBot kann jetzt
umschauen, sich etwas merken und vergleichen.

## Nächste Lektion

Die Katze weiß jetzt, **wo** deine Hand ist, aber sie bleibt noch sitzen. In
**[Lektion 22](lektion-22-folge-der-hand.md)** läuft sie los und **folgt deiner
Hand** durch das ganze Zimmer!
