# Lektion 19 – Der Alles-Könner: Zustände und Modi 🏆🤖

**Zeit:** etwa 60 Minuten

## Was du lernst

Das ist die große **Abschluss-Lektion**! Du baust einen mBot, der **viele
verschiedene Dinge** kann – Disco, Hindernis-Ausweicher, Wächter – und du
**schaltest per Knopfdruck** zwischen ihnen um.

Die neue Idee heißt **Zustand** (oder **Modus**). Der mBot merkt sich in einer
Variable, in welchem **Modus** er gerade ist, und verhält sich dann ganz
unterschiedlich. Dabei benutzt du fast **alles**, was du in diesem Kurs gelernt
hast. 🎓

## Was du brauchst

- Deinen mBot mit **Ultraschallsensor** (Anschluss 3) und USB-Kabel (siehe
  **[Vorbereitung](00-vorbereitung.md)**).
- Platz auf dem Boden.
- Etwas **Geduld** – das ist das größte Programm im ganzen Kurs! 💪

## Die neue Idee: Zustände

> 🎲 **Spiel zum Aufwärmen:** Eine Person ist der Roboter und hat einen
> unsichtbaren **Knopf auf der Schulter**. Jedes Mal, wenn du draufdrückst,
> wechselt der Roboter in den nächsten **Modus**:
> **Schlafen** 😴 → **Tanzen** 💃 → **Wachhund** 🐶 (bellt, wenn jemand näher
> kommt) → wieder **Schlafen** …
> Der Roboter muss sich **merken**, in welchem Modus er gerade ist!

Modi kennst du aus dem Alltag:

- Ein **Handy** hat einen **Lautlos-Modus** und einen **Flugmodus**.
- Eine **Waschmaschine** hat Programme: Wolle, Buntwäsche, Schleudern.
- Eine **Ampel** ist immer in einem Zustand: Rot, Gelb oder Grün. 🚦

Das Gerät ist **dasselbe** – aber je nach Zustand macht es etwas anderes.

Für unseren mBot nummerieren wir die Modi:

| Modus | Name | Was der mBot macht |
|-------|------|--------------------|
| **0** | Pause 😴 | steht still, Licht aus |
| **1** | Disco 🪩 | blinkt in Zufallsfarben |
| **2** | Ausweichen 🚗 | fährt herum und weicht Hindernissen aus |
| **3** | Wächter 🐶 | steht still und piept, wenn jemand nah kommt |

Die Nummer des aktuellen Modus liegt in einer **Variable** namens **Modus**.
Mit dem **Knopf** auf dem Board zählst du sie hoch: 0 → 1 → 2 → 3 → und wieder
**0**.

## Der Plan

```text
Beim Start: Modus = 0

Immer wieder:
    Wird der Knopf gedrückt?
        -> Modus um 1 erhöhen (nach 3 kommt wieder 0)
        -> so oft piepen, wie die Modus-Nummer ist
        -> warten, bis der Knopf losgelassen wird
    Modus 0? -> Pause
    Modus 1? -> Disco
    Modus 2? -> Ausweichen
    Modus 3? -> Wächter
```

Für jeden Modus bauen wir einen **eigenen Block** (Lektion 15). So bleibt das
Hauptprogramm kurz und lesbar.

## Schritt für Schritt

### Teil 1: Die Variable

1. **Variablen** → **„Neue Variable“** → Name: **Modus** → **„OK“**.

### Teil 2: Die vier Modus-Blöcke

Leg mit **Meine Blöcke** → **„Neuer Block“** vier eigene Blöcke an:
**Pause**, **Disco**, **Ausweichen** und **Wächter**. Dann hängst du unter jeden
„definiere“-Hut die passenden Blöcke:

2. **definiere Pause**
   - **Aktion** → **„stoppe Bewegung“**
   - **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau
     (0)“**

3. **definiere Disco** (kennst du aus Lektion 8)
   - **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot ( ) Grün ( ) Blau
     ( )“**, und in jedes Farb-Feld **„zufällige Zahl zwischen (0) und (255)“**
   - **Steuerung** → **„warte (0.2) Sekunde(n)“**

4. **definiere Ausweichen** (kennst du aus Lektion 5)
   - **Steuerung** → **„wenn < >, dann … sonst“** mit der Frage
     **„(ultrasonic sensor [port3] distance(cm)) < (15)“**
   - **dann:**
     - **Aktion** → **„Rückwärts fahren mit (40)% Leistung für (0.4) Sek“**
     - **Aktion** → **„nach rechts drehen mit (40)% Leistung für (0.5) sek“**
   - **sonst:** **Aktion** → **„[fahre vorwärts] mit (40) % Leistung“**

5. **definiere Wächter** (kennst du aus Lektion 4)
   - **Aktion** → **„stoppe Bewegung“**
   - **Steuerung** → **„wenn < >, dann … sonst“** mit der Frage
     **„(ultrasonic sensor [port3] distance(cm)) < (20)“**
   - **dann:** **„LED [alle] in Farbe [rot] einschalten“** und **„spiele Note
     [C3] für (0.25) Schläge“** – ein **tiefer** Ton, damit du ihn nicht mit
     den hohen Modus-Piepsern verwechselst
   - **sonst:** **„LED [alle] in Farbe [grün] einschalten“**

> 🧪 **Zwischentest:** Klicke im **Live**-Modus nacheinander auf die vier
> „definiere“-Hüte. Aber Achtung: Ein Klick macht jeden Modus nur **ein
> einziges Mal**, denn die Schleife kommt erst im Hauptprogramm.
>
> - **Pause:** Der mBot steht, das Licht ist aus.
> - **Disco:** Das Licht wechselt **einmal** die Farbe. Klick noch ein paarmal!
> - **Ausweichen:** Ist der Weg frei, fährt der mBot los und **hält nicht mehr
>   an**, denn er schaut nur einmal nach. Stoppe ihn mit dem Hut **„definiere
>   Pause“** oder mit **Stopp** ⏹️.
> - **Wächter:** Halte die Hand vor den mBot und klicke: rot und ein tiefer Ton.
>
> Macht jeder Modus das? Dann geht's weiter!

### Teil 3: Das Hauptprogramm

6. **Ereignisse** → **„wenn mBot (mCore) startet“**.
7. **Variablen** → **„setze [Modus] auf (0)“**.
8. **Steuerung** → **„wiederhole fortlaufend“**.

**Der Knopf** – in die Schleife:

9. **Steuerung** → **„wenn < >, dann“** mit **Fühlen** →
   **„wenn OnBoard Taste [gedrückt]?“** in der Lücke. Ins Maul:
   - **Variablen** → **„ändere [Modus] um (1)“**
   - **Steuerung** → **„wenn < >, dann“** mit der Frage **„(Modus) > (3)“**
     (**Operatoren** → **„( ) > (50)“**). Ins Maul: **„setze [Modus] auf (0)“**.
     So kommt nach der 3 wieder die 0.
   - **Aktion** → **„stoppe Bewegung“**
   - **Steuerung** → **„wiederhole (Modus)“** – die Variable **(Modus)** ins
     Zahlenfeld. Darin: **„spiele Note [C5] für (0.25) Schläge“** und
     **„warte (0.2) Sekunde(n)“**. So **piept** der mBot die Modus-Nummer.
   - **Steuerung** → **„warte bis < >“** mit **Operatoren** → **„nicht < >“**,
     und darin **„wenn OnBoard Taste [gedrückt]?“**. Der mBot wartet, bis du
     den Knopf **loslässt**.

**Die Modi** – weiter in der Schleife, **unter** dem Knopf-Block:

10. Vier **„wenn < >, dann“**-Blöcke mit **Operatoren** → **„( ) = (50)“**:
    - **(Modus) = (0)** → **Meine Blöcke** → **„Pause“**
    - **(Modus) = (1)** → **„Disco“**
    - **(Modus) = (2)** → **„Ausweichen“**
    - **(Modus) = (3)** → **„Wächter“**

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-19-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
definiere Pause
  stoppe Bewegung
  Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)

definiere Disco
  Einschalten [alle] Licht mit Farbe Rot (zufällige Zahl zwischen (0) und (255)) Grün (zufällige Zahl zwischen (0) und (255)) Blau (zufällige Zahl zwischen (0) und (255))
  warte (0.2) Sekunde(n)

definiere Ausweichen
  wenn < (ultrasonic sensor [port3] distance(cm)) < (15) >, dann
    Rückwärts fahren mit (40)% Leistung für (0.4) Sek
    nach rechts drehen mit (40)% Leistung für (0.5) sek
  sonst
    [fahre vorwärts] mit (40) % Leistung

definiere Wächter
  stoppe Bewegung
  wenn < (ultrasonic sensor [port3] distance(cm)) < (20) >, dann
    LED [alle] in Farbe [rot] einschalten
    spiele Note [C3] für (0.25) Schläge
  sonst
    LED [alle] in Farbe [grün] einschalten

wenn mBot (mCore) startet
  setze [Modus] auf (0)
  wiederhole fortlaufend
    wenn < wenn OnBoard Taste [gedrückt]? >, dann
      ändere [Modus] um (1)
      wenn < (Modus) > (3) >, dann
        setze [Modus] auf (0)
      stoppe Bewegung
      wiederhole (Modus)
        spiele Note [C5] für (0.25) Schläge
        warte (0.2) Sekunde(n)
      warte bis < nicht < wenn OnBoard Taste [gedrückt]? > >
    wenn < (Modus) = (0) >, dann
      Pause
    wenn < (Modus) = (1) >, dann
      Disco
    wenn < (Modus) = (2) >, dann
      Ausweichen
    wenn < (Modus) = (3) >, dann
      Wächter
```

</details>

## Probier es aus!

1. mBot verbinden, auf **Hochladen** umstellen, **„Hochladen“** klicken.
2. Kabel ab, mBot auf den Boden. Er ist im Modus **0 – Pause**. 😴
3. **Knopf drücken** → 1 Piep → **Disco**! 🪩
4. **Knopf drücken** → 2 Pieps → **Ausweichen** – er fährt los! 🚗
5. **Knopf drücken** → 3 Pieps → **Wächter** – halte die Hand vor ihn! 🐶
6. **Knopf drücken** → kein Piep → wieder **Pause**.

Führe deinen Alles-Könner deiner Familie vor – du hast ihn **ganz allein**
programmiert! 🎉

### Klappt es nicht? 🔍

- **Ein Knopfdruck springt gleich mehrere Modi weiter?** Dann fehlt
  **„warte bis < nicht < … > >“**. Ohne ihn zählt die blitzschnelle Schleife
  einen langen Knopfdruck **viele Male**.
- **Ein Modus macht nichts?** Teste den passenden „definiere“-Hut einzeln im
  Live-Modus. Prüfe auch die Zahl im „=“-Block.
- **Er wechselt nicht mehr, während er ausweicht?** Der mBot schaut nur
  **zwischen** zwei Aufgaben nach dem Knopf. Halte den Knopf einfach einen
  Moment länger gedrückt.
- **Der Knopf reagiert im Live-Modus nicht?** Benutze den Hochladen-Modus – dort
  funktioniert der Knopf zuverlässig.

## Was ist passiert?

Die Variable **Modus** war das **Gedächtnis** des mBot: *„In welchem Zustand bin
ich gerade?“* In jeder Runde der Schleife hat der mBot zwei Dinge erledigt:

1. **Nachschauen, ob der Zustand wechseln soll** (Knopf gedrückt?).
2. **Das tun, was zum Zustand passt** (Pause, Disco, Ausweichen oder Wächter).

So funktionieren ganz viele Geräte um dich herum. Ein Spiel hat Zustände wie
**Startbildschirm**, **Spielen**, **Pause** und **Spiel vorbei**. Ein
Staubsauger-Roboter hat **Saugen**, **Zurück zur Ladestation** und **Laden**.
Jetzt weißt du, wie man so etwas programmiert!

### Profi-Trick: im Kreis zählen mit „mod“ 🕐

Erinnerst du dich, wie wir nach der 3 wieder auf 0 gesprungen sind? Profis
machen das mit dem Block **„( ) mod ( )“** aus **Operatoren**.

**mod** heißt: „Was **bleibt übrig**, wenn ich teile?“ Verteilst du 5 Kekse
gerecht an 4 Kinder, bekommt jedes Kind einen Keks, und **1** Keks bleibt übrig.
Also ist 5 mod 4 = 1. Bei 4 Keksen bleibt **nichts** übrig: 4 mod 4 = 0. 🍪

| Rechnung | Ergebnis |
|----------|----------|
| 1 mod 4 | 1 |
| 2 mod 4 | 2 |
| 3 mod 4 | 3 |
| **4 mod 4** | **0** – wieder von vorn! |
| 5 mod 4 | 1 |

Statt „ändere um 1“ und „wenn größer als 3“ kannst du auch **einen** Block
schreiben:

![Der Block mit „mod“ als mBlock-Blöcke](bilder/lektion-19-mod.svg)

<details>
<summary>Das Programm als Text</summary>

```
setze [Modus] auf (((Modus) + (1)) mod (4))
```

</details>

Probier es aus! Das Ergebnis ist genau dasselbe – nur kürzer.

## Kleine Herausforderung 🌟

- **Modus 4 – Linienfolger:** Bau einen fünften Modus mit dem Linienfolger aus
  Lektion 13. (Tipp: Dann muss nach der **4** wieder die 0 kommen.)
- **Modus-Farbe:** Lass den mBot beim Umschalten kurz in einer
  **Modus-Farbe** aufleuchten – dann muss man nicht mitzählen.
- **Dein eigener Modus:** Erfinde einen ganz neuen Modus, den es noch nicht
  gibt. Ein **Schlaflied-Modus**? Ein **Kreisel-Modus**? Du bist jetzt der
  Programmierer!

## Dein Diplom 🎓

Herzlichen Glückwunsch! Du hast **alle 19 Lektionen** geschafft und das
**mBot-Programmier-Diplom** verdient! 🏆

Du kannst jetzt:

- Befehle **nacheinander** ausführen lassen und auf **Ereignisse** reagieren
- den mBot **fahren**, **leuchten** und **Musik machen** lassen
- **Schleifen**, **Bedingungen** und **verschachtelte Bedingungen** bauen
- **Sensoren** benutzen: Ultraschall, Licht, Linienfolger, Knopf, Fernbedienung
  und Stoppuhr
- mit **Variablen**, **Listen**, **Zufall** und **Rechen-Blöcken** arbeiten
- **eigene Blöcke** mit Eingabefeldern erfinden
- Programme mit **Nachrichten** zusammenarbeiten lassen
- Roboter mit **Zuständen** bauen

Das sind **genau dieselben Ideen**, mit denen echte Programmiererinnen und
Programmierer Spiele, Apps und Roboter bauen. Ab jetzt bist **du** dran:
Erfinde eigene Projekte! Ein paar Ideen:

- 🎵 Ein mBot, der ein **ganzes Lied** spielt und dazu tanzt
- 🏁 Ein **Labyrinth**, aus dem der mBot allein herausfindet
- 🎯 Ein **Geschicklichkeitsspiel** mit Punkten und Stoppuhr
- 🐕 Ein **Roboter-Haustier**, das schläft, spielt und „Hunger“ hat

Hast du das **Zusatz-Paket mit dem Servo**? Dann geht es mit drei Bonus-Lektionen
weiter: In **[Lektion 20](lektion-20-servo-kopfschuettel-katze.md)** bekommt dein
mBot einen Katzenkopf, der sich dreht! 🐱

Alle Blöcke auf einen Blick findest du im
**[Block-Spickzettel](block-spickzettel.md)**. Viel Spaß beim Erfinden! 🚀
