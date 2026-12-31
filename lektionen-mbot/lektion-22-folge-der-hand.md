# Lektion 22 – Folge der Hand! ✋🐱

**Zeit:** etwa 60 Minuten

## Was du lernst

Das ist das große **Katzen-Finale**! Dein mBot **folgt deiner Hand**:

- Hand geht **weg** → er fährt hinterher.
- Hand bleibt **stehen** → er bleibt auch stehen.
- Hand kommt **näher** → er fährt rückwärts.
- Hand geht nach **rechts** oder **links** → er dreht sich mit.

Und das **Rücklicht** leuchtet dabei wie bei einem echten Auto. 🚗

Die neue Idee heißt **Regelkreis**: messen, vergleichen, handeln – immer wieder.

## Was du brauchst

- Deine Katze aus **[Lektion 20](lektion-20-servo-kopfschuettel-katze.md)** und
  das USB-Kabel.
- **Volle Batterien.** Heute arbeiten Räder, Servo und Lichter gleichzeitig. 🔋
- **Viel Platz auf dem Boden**, ohne Möbel in der Nähe. Kein Tisch!

> 💡 War bei dir in Lektion 20 links und rechts **vertauscht**? Dann tausche hier
> wieder **50** und **130**.

> 🧩 Den Servo-Block und den RGB-LED-Block findest du in der Kategorie
> **Servo Pack**. Fehlt sie links? Dann hol sie wieder, wie in
> **[Lektion 20](lektion-20-servo-kopfschuettel-katze.md#vorher-die-servo-blöcke-holen)**.

## Die neue Idee: der Regelkreis

> 🎲 **Spiel zum Aufwärmen:** Stell dich vor einen Freund, eine **Armlänge**
> entfernt. Dein Freund geht langsam vor und zurück, und du hältst **immer den
> gleichen Abstand**. Kommt er näher, gehst du zurück. Geht er weg, gehst du
> hinterher. Bleibt er stehen, bleibst du stehen.

Du hast dabei die ganze Zeit drei Dinge gemacht, immer im Kreis:

1. **Messen:** Wie weit ist mein Freund weg?
2. **Vergleichen:** Ist das zu nah, zu weit oder genau richtig?
3. **Handeln:** einen Schritt vor, einen zurück oder stehen bleiben.

Und dann wieder von vorn. Das ist ein **Regelkreis**. Für unseren mBot teilen wir
den Abstand in **Zonen** ein:

| Abstand vorne | Was heißt das? | Was der mBot macht | Rücklicht |
|---------------|----------------|--------------------|-----------|
| kleiner als **10** cm | zu nah! | fährt **rückwärts** | **weiß** (Rückfahrlicht) |
| **10 bis 20** cm | genau richtig | **steht** | **hellrot** (Bremslicht) |
| **20 bis 40** cm | zu weit | fährt **vorwärts** | **dunkelrot** (Fahrlicht) |
| **40** cm und mehr | Hand ist weg! | **schaut sich um** und dreht sich zu ihr | **orange** (Suchlicht) |

Findet er die Hand beim Umschauen auch nicht, bleibt er stehen und sucht weiter.

## So denkt unser Roboter

```text
Immer wieder:
    Schau nach vorne und miss.
    Ist die Hand näher als 40 cm?
        JA   -> Abstand halten (vor, zurück oder stehen)
        NEIN -> Umschauen (links messen, rechts messen)
                Lenken (zur Hand drehen, wenn sie da ist)
```

Das Programm hat drei Teile. Darum bauen wir **drei eigene Blöcke** (Lektion 15):
**Abstand halten**, **Umschauen** und **Lenken**. Dann bleibt das Hauptprogramm
schön kurz.

## Schritt für Schritt

### Teil 1: Vorbereiten

1. **Variablen** → **„Neue Variable“**: Leg drei Stück an: **Vorne**, **Links**
   und **Rechts**.
2. **Meine Blöcke** → **„Neuer Block“**: Leg drei Stück an: **Abstand halten**,
   **Umschauen** und **Lenken**. Jetzt hast du drei „definiere“-Hüte.

> 💡 **Das Rücklicht** ist immer der gleiche Block aus **Servo Pack**:
> **„RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot ( )
> Grün ( ) Blau ( )“**. Wir schreiben unten kurz: **Rücklicht 255, 0, 0**. Die
> drei Zahlen sind Rot, Grün und Blau.

### Teil 2: Abstand halten

Unter **definiere Abstand halten**:

3. **Steuerung** → **„wenn < >, dann … sonst“** mit der Frage
   **„(Vorne) < (10)“**. Das heißt: Die Hand ist **zu nah**.
   - **dann:** **Rücklicht 100, 100, 100** (weiß) und **Aktion** →
     **„[rückwärts bewegen] mit (40) % Leistung“**
4. Ins Maul **sonst** kommt noch ein **„wenn < >, dann … sonst“** mit der Frage
   **„(Vorne) > (20)“**. Das heißt: Die Hand ist **zu weit** weg.
   - **dann:** **Rücklicht 30, 0, 0** (dunkelrot) und
     **„[fahre vorwärts] mit (40) % Leistung“**
   - **sonst:** **Rücklicht 255, 0, 0** (hellrot) und **„stoppe Bewegung“**.
     Hier ist der Abstand **genau richtig**.

### Teil 3: Umschauen

Unter **definiere Umschauen**. Das kennst du aus Lektion 21:

5. **Aktion** → **„stoppe Bewegung“** und **Rücklicht 255, 80, 0** (orange). Beim
   Umschauen steht der mBot still.
6. Links: Servo-Block mit **130**, **„warte (0.3) Sekunde(n)“** und
   **„setze [Links] auf (ultrasonic sensor [port3] distance(cm))“**.
7. Rechts: Servo-Block mit **50**, **„warte (0.4) Sekunde(n)“** und
   **„setze [Rechts] auf (ultrasonic sensor [port3] distance(cm))“**. (Hier
   warten wir länger, weil der Weg von links nach rechts weiter ist.)
8. Wieder nach vorne: Servo-Block mit **90** und **„warte (0.3) Sekunde(n)“**.

### Teil 4: Lenken

Unter **definiere Lenken**:

9. **„wenn < >, dann“** (der mit **einem** Maul) mit der Frage
   **„< (Links) < (40) > oder < (Rechts) < (40) >“**. Den Block **„< > oder < >“**
   kennst du aus Lektion 10. Das heißt: Auf einer Seite ist **etwas nah**.
10. In sein Maul kommt ein **„wenn < >, dann … sonst“** mit der Frage
    **„(Links) < (Rechts)“**:
    - **dann:** **„nach links drehen mit (40)% Leistung für (0.2) Sek.“**
    - **sonst:** **„nach rechts drehen mit (40)% Leistung für (0.2) sek“**

### Teil 5: Das Hauptprogramm

11. **Ereignisse** → **„wenn mBot (mCore) startet“**.
12. Servo-Block mit **90** und **„warte (0.5) Sekunde(n)“**.
13. **Steuerung** → **„wiederhole fortlaufend“**. In die Schleife:
    - **„setze [Vorne] auf (ultrasonic sensor [port3] distance(cm))“**
    - **„wenn < >, dann … sonst“** mit der Frage **„(Vorne) < (40)“**
      - **dann:** **Meine Blöcke** → **„Abstand halten“**
      - **sonst:** **„Umschauen“** und darunter **„Lenken“**

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-22-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
definiere Abstand halten
  wenn < (Vorne) < (10) >, dann
    RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (100) Grün (100) Blau (100)
    [rückwärts bewegen] mit (40) % Leistung
  sonst
    wenn < (Vorne) > (20) >, dann
      RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (30) Grün (0) Blau (0)
      [fahre vorwärts] mit (40) % Leistung
    sonst
      RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (0) Blau (0)
      stoppe Bewegung

definiere Umschauen
  stoppe Bewegung
  RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (80) Blau (0)
  Servo [port4] [slot2] auf (130) Grad eingestellt
  warte (0.3) Sekunde(n)
  setze [Links] auf (ultrasonic sensor [port3] distance(cm))
  Servo [port4] [slot2] auf (50) Grad eingestellt
  warte (0.4) Sekunde(n)
  setze [Rechts] auf (ultrasonic sensor [port3] distance(cm))
  Servo [port4] [slot2] auf (90) Grad eingestellt
  warte (0.3) Sekunde(n)

definiere Lenken
  wenn < < (Links) < (40) > oder < (Rechts) < (40) > >, dann
    wenn < (Links) < (Rechts) >, dann
      nach links drehen mit (40)% Leistung für (0.2) Sek.
    sonst
      nach rechts drehen mit (40)% Leistung für (0.2) sek

wenn mBot (mCore) startet
  Servo [port4] [slot2] auf (90) Grad eingestellt
  warte (0.5) Sekunde(n)
  wiederhole fortlaufend
    setze [Vorne] auf (ultrasonic sensor [port3] distance(cm))
    wenn < (Vorne) < (40) >, dann
      Abstand halten
    sonst
      Umschauen
      Lenken
```

</details>

## Probier es aus!

**Zuerst im Live-Modus testen:** mBot auf den Boden, **verbinden** und auf
**„wenn mBot (mCore) startet“** klicken. Halte die **flache Handfläche** vor den
Kopf, so hoch wie die „Augen“, und probier alles einzeln aus:

1. Hand **15 cm** entfernt, ganz still → er **steht**, hellrotes Licht.
2. Hand langsam **weg** → er **folgt** dir.
3. Hand langsam **näher** → er fährt **rückwärts**, weißes Licht.
4. Hand langsam zur **Seite** → er bleibt stehen, das Licht wird **orange**, er
   schaut sich um und **dreht sich** zu dir. Halte die Hand dabei still, bis er
   dich gefunden hat.

**Dann ohne Kabel:** Stelle auf **Hochladen** um, klicke **„Hochladen“** und warte.
Zieh das Kabel ab, stell den mBot auf den Boden und schalte ihn **aus und wieder
an**. Ohne Kabel reagiert er viel **schneller**. Geh mit ihm spazieren! 🐾

(Für Live danach die Firmware erneuern – siehe
[Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus).)

### Klappt es nicht? 🔍

- **Gar nichts klappt, oder ein Teil bleibt still?** Mach den
  **[Kabel-Test aus Lektion 20](lektion-20-servo-kopfschuettel-katze.md#teil-2-der-kabel-test)**.
- **Er dreht sich von der Hand weg?** Dann sind links und rechts beim Kopf
  vertauscht. Tausche **50** und **130** in „Umschauen“.
- **Er verliert die Hand oft?** Beweg sie **langsamer**, und zeig ihm immer die
  ganze Handfläche. Ein flaches Buch klappt noch besser als eine Hand.
- **Er dreht sich zu weit?** Mach die Zeit beim Drehen kleiner (**0.1**). Dreht er
  sich zu wenig? Dann nimm **0.3**.
- **Er zappelt immer vor und zurück?** Mach die Zone „genau richtig“ größer: Nimm
  **25** statt 20. Oder nimm weniger Leistung (**30**).
- **Er folgt der Wand oder dem Sofa?** Er weiß nicht, was eine Hand ist. Er folgt
  allem, was **nah** ist. 😄 Such dir mehr Platz.
- **Du bist ganz nah, aber er fährt nicht zurück?** Näher als etwa **3 cm** kann
  der Sensor nicht messen. Bleib etwas weiter weg.
- **Er geht beim Losfahren aus?** Die Batterien sind fast leer. 🪫

## Was ist passiert?

Dein mBot ist in einem **Regelkreis** gelaufen, viele Male hintereinander:
**messen → vergleichen → handeln → wieder messen**. Weil er nach jeder Bewegung
sofort **neu misst**, darf er kleine Fehler machen. Dreht er sich etwas zu wenig?
Egal, in der nächsten Runde dreht er sich noch ein Stück.

Regelkreise sind überall:

- Die **Heizung** misst die Temperatur und heizt, bis es warm genug ist.
- Manche **Autos** halten auf der Autobahn von allein Abstand zum Auto davor,
  genau wie dein mBot!
- Auch **du** machst es: Beim Fahrradfahren lenkst du ständig ein bisschen nach. 🚲

## Kleine Herausforderung 🌟

- **Schüchterne Katze:** Mach aus der **10** eine **20** und aus der **20** eine
  **30**. Was ändert sich?
- **Katze ruft:** Lass sie piepen, wenn sie niemanden findet: *„Miau, wo bist
  du?“* (Tipp: Nimm in **Lenken** außen ein „wenn … dann … **sonst**“.)
- **Eile!** Ist die Hand weiter als **30 cm** weg, soll der mBot **schneller**
  fahren. (Tipp: Du brauchst noch ein „wenn … dann … sonst“.)
- **Spaziergang:** Kleb mit Klebeband einen Weg auf den Boden und führ deine Katze
  mit der Hand daran entlang. Wer schafft es am schnellsten? (Nimm keine Bücher
  als Rand, sonst folgt sie den Büchern! 😄)

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Katzen-Flüsterer“** verdient! Dein Roboter schaut sich
um, denkt nach und folgt dir. Das ist richtige **Robotik**! 🎉

## Und jetzt?

Du hast alle Lektionen mit dem Servo geschafft! Jetzt bist **du** dran. Wie wäre
es mit

- einer Katze, die **Disco tanzt** und den Kopf im Takt bewegt,
- einem **Wachhund**, der sich umschaut und bellt,
- oder einem **Ausweicher** wie in Lektion 5, der erst schaut, **auf welcher
  Seite mehr Platz ist**?

Alle Blöcke auf einen Blick findest du im
**[Block-Spickzettel](block-spickzettel.md)**. Viel Spaß beim Erfinden! 🚀
