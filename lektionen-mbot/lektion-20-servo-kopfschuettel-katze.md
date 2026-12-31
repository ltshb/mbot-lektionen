# Lektion 20 – Die Kopfschüttel-Katze: der Servo-Motor 🐱

**Zeit:** etwa 60 Minuten (plus Zeit zum Zusammenbauen und Kabel-Prüfen)

## Was du lernst

Dein mBot bekommt einen **beweglichen Kopf**! Dafür lernst du einen neuen Motor
kennen: den **Servo**. Du sagst ihm einen **Winkel**, und er dreht sich genau
dorthin.

Am Ende schüttelt deine Roboter-Katze den Kopf, wenn ihr jemand zu nahe kommt:
*„Nein, nein, nein!“* 🙀

## Was du brauchst

- Deinen mBot und das USB-Kabel (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Das **Zusatz-Paket mit dem Servo** (*mBot Add-on Pack „Servo Pack“*, auch
  „Cat Robot 3-in-1“). Es ist **nicht** im normalen mBot-Karton.
- Die **Bauanleitung** aus dem Paket und einen Schraubenzieher.
- **Volle Batterien** – der Servo ist hungrig! 🔋

## Bau deine Katze

Bau das Modell **„Head-Shaking Cat“** (kopfschüttelnde Katze) aus der
Bauanleitung. Dabei kommt

- der **Servo** nach **vorne**, mit dem **Ultraschallsensor** obendrauf: Das ist
  der Kopf. Die zwei runden „Augen“ schauen nach vorne.
- das **RGB-LED-Modul** (die kleine Platte mit **4 Lichtern**) nach **hinten**:
  Das ist das Rücklicht, wie bei einem Auto. 🚗

> ✋ **Stopp vor dem Servo-Arm!** Der **Servo-Arm** ist das kleine weiße
> Plastikteil, das oben auf den Servo kommt. Schraub ihn erst fest, wenn der
> Servo auf **90 Grad** steht. So gehst du vor:
>
> 1. Steck nur den **Adapter** in Buchse **4** und den **Servo** in **Slot 2**.
> 2. Mach unten **„Vorher: Die Servo-Blöcke holen“** und **Teil 1: Den Kopf
>    gerade stellen**.
> 3. Bau die Katze fertig. Komm dann hierher zurück und steck alle Kabel ein.
>
> Ist deine Katze schon **fertig** gebaut? Auch gut! Dann lies einfach weiter.

### Die Kabel einstecken

**Schalte den mBot aus**, bevor du Kabel umsteckst. Zieh auch das USB-Kabel ab.
Leg den mBot so hin, dass der **Kopf von dir weg** zeigt. Dann sieht er von oben
aus wie auf diesem Bild:

![Kabel-Plan von oben: Buchse 1 zum RGB-LED-Modul, Buchse 2 zum Linienfolger, Buchse 3 zum Ultraschallsensor, Buchse 4 zum Adapter, vom Adapter Slot 2 zum Servo](zeichnungen/kabel-plan.svg)

(Die Kabel sind hier bunt, damit du ihnen besser folgen kannst. In echt sind die
vier dicken Kabel meistens **alle gleich**.)

| Buchse | Was hineinkommt |
|--------|-----------------|
| **1** | RGB-LED-Modul (Rücklicht) |
| **2** | Linienfolger (bleibt, wie er ist) |
| **3** | Ultraschallsensor (bleibt, wie er ist) |
| **4** | der **Adapter** (kleine schwarze Platte), und am Adapter steckt der **Servo** in **Slot 2** |

> ⚠️ **In der Bauanleitung sind Buchse 1 und 3 vertauscht!** Dort steckt der
> Ultraschallsensor in **1** und das RGB-LED-Modul in **3**. Mach es bitte wie auf
> **unserem** Bild. Dann laufen auch deine Programme aus den anderen Lektionen
> weiter.

> 💡 **Slot** ist Englisch und heißt **Steckplatz**. Der Adapter hat zwei davon.
> Die Nummer steht klein auf der Platte.

### Die Kabel prüfen 🔍

Geh jedes Kabel einzeln durch, wie ein Detektiv:

1. Leg einen Finger auf das Kabel an **Buchse 1**.
2. Fahr mit dem Finger am Kabel entlang bis zum **anderen Ende**. Kommst du beim
   richtigen Teil an? Vergleiche mit dem Bild.
3. Schau dir **beide Stecker** an. Sitzen sie ganz drin? Zieh **ganz leicht**
   daran: Ein richtiger Stecker bleibt fest.
4. Mach das Gleiche mit den Buchsen **2**, **3** und **4**.
5. Prüfe zum Schluss die drei dünnen Kabel vom **Servo** zum Adapter.

![So sitzen die Stecker richtig: ganz drin mit Klick, nicht halb drin; der Servo steckt am Adapter in Steckplatz 2](zeichnungen/stecker-pruefen.svg)

> ✋ **Nie mit Gewalt!** Geht ein Stecker nicht hinein, dreh ihn um und versuch es
> noch einmal. Zum Herausziehen drückst du bei den dicken Kabeln auf die kleine
> **Plastik-Nase** am Stecker.

> 🎨 **Farben-Trick:** Auf den Buchsen und auf den Teilen sind bunte Felder. Eine
> Farbe vom **Teil** muss auch auf der **Buchse** sein. Dann passen sie zusammen.

Ob wirklich alles funktioniert, testest du gleich mit einem kleinen Programm in
**Teil 2**.

## Die neue Idee: Winkel

Die Motoren an den Rädern drehen sich immer **rundherum**. Ein **Servo** ist
anders: Er dreht sich **zu einer Stelle** und bleibt dort stehen. So wie dein
Kopf: Der dreht sich ja auch nicht im Kreis (zum Glück 😄).

Die Stelle sagst du ihm mit einem **Winkel**. Den misst man in **Grad**. Ein
Servo kann sich von **0 bis 180 Grad** drehen, das ist ein **halber Kreis**. In
deiner Katze stößt der Kopf aber an den Enden an. Darum nimmst du nur Winkel von
**15 bis 165**:

| Winkel | Wohin der Kopf schaut |
|--------|-----------------------|
| **50** | nach **rechts** |
| **90** | genau **geradeaus** |
| **130** | nach **links** |

„Links“ und „rechts“ meinen immer: so, wie es **der mBot** sieht. Stell dich
**hinter** ihn, dann stimmt es auch für dich.

> ⚠️ **Nie kleiner als 15 und nie größer als 165!** Sonst drückt der Kopf gegen
> die Katze und bleibt hängen. Der Servo brummt dann und kann kaputtgehen.

> 🎲 **Spiel zum Aufwärmen:** Du bist der Servo! Stell dich gerade hin und schau
> nach vorne. Das ist **90**. Ein Freund ruft Zahlen zwischen **50** und
> **130**, und du drehst nur den **Kopf**. Bei 130 schaust du nach links, bei 50
> nach rechts. Und wo ist 100?

## Schritt für Schritt

### Vorher: Die Servo-Blöcke holen

Den Servo-Block und den RGB-LED-Block findest du **nicht** in den normalen
Kategorien. Sie stecken in einer **Erweiterung**. Das ist ein Zusatz-Paket mit
Blöcken für mBlock, passend zu deinem Zusatz-Paket für den mBot. 🧩

1. Links unter der Bühne müssen **„Geräte“** und dein **mBot** ausgewählt sein.
2. Ganz unten in der Liste mit den Kategorien, unter **Meine Blöcke**, gibt es
   den Knopf **„+ Erweiterung“**. Klicke darauf.
3. Ein Fenster mit vielen Erweiterungen geht auf. Such die Karte
   **„Servo Pack“** und klicke darauf auf **„Hinzufügen“**.
4. Schließ das Fenster wieder. Links gibt es jetzt ganz unten die neue Kategorie
   **„Servo Pack“** mit einem grünen Punkt. Darin liegen der **Servo**-Block und
   drei **RGB-LED**-Blöcke. Du erkennst sie am kleinen **Puzzle-Teil** vorne am
   Block.

> 💡 Fehlt die Kategorie **Servo Pack** einmal, zum Beispiel in einem neuen
> Projekt? Dann hol sie einfach wieder, so wie hier.

### Teil 1: Den Kopf gerade stellen

1. **Ereignisse** → **„wenn mBot (mCore) startet“** in die Mitte ziehen.
2. **Servo Pack** → **„Servo [port1] [slot1] auf (90) Grad eingestellt“**
   darunter. Wähle **port4** und **slot2** aus und schreib **90** in das Feld.

![Den Servo auf 90 Grad stellen als mBlock-Blöcke](bilder/lektion-20-teil-1.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  Servo [port4] [slot2] auf (90) Grad eingestellt
```

</details>

3. mBot einschalten, **verbinden**, **Live**-Modus. Klicke auf den Hut. Der
   Servo summt kurz und dreht sich auf 90 Grad.
4. Schalte den mBot **aus**. **Jetzt** kommt der Servo-Arm drauf, so wie in der
   Bauanleitung. Bau die Katze fertig. Der Kopf soll genau **nach vorne** schauen.
5. Steck alle Kabel ein und prüfe sie, wie oben bei **„Die Kabel einstecken“**.
   (Schon erledigt? Dann weiter!)

> ⚠️ **Dreh den Kopf nie mit der Hand**, wenn der mBot an ist. Innen im Servo
> sind winzige Zahnräder, die kaputtgehen können. Pass auch auf, dass die Kabel
> locker sind und der Kopf nirgends anstößt.

> 🧪 **Forscher-Aufgabe:** Schalte den mBot wieder ein und verbinde ihn. Schreib
> **130** in den Servo-Block und klicke ihn an.
> Stell dich hinter den mBot: Schaut er nach **links**? Dann probier **50**.
> Schaut er nach **rechts**? Super! Ist es bei dir **genau umgekehrt**? Dann
> merk dir: *Bei mir sind 50 und 130 vertauscht.* Tausche die beiden Zahlen
> dann auch in den nächsten Lektionen.

### Teil 2: Der Kabel-Test

Jetzt prüft dein mBot seine Kabel selbst! Der Servo-Block muss wieder auf **90**
stehen. Bau darunter:

6. **Servo Pack** → **„RGB-LED [port1] leuchtet an Position [alle / alles] in
   den Farben Rot (255) Grün (0) Blau (0)“**. Nimm den RGB-LED-Block, in dem
   **Rot**, **Grün** und **Blau** stehen. Das ist das **Rücklicht**. Farben
   mischen kennst du aus Lektion 8.
7. Servo-Block mit **70**, **Steuerung** → **„warte (0.5) Sekunde(n)“**,
   Servo-Block mit **110**, **„warte (0.5) Sekunde(n)“** und Servo-Block mit
   **90**.
8. **Steuerung** → **„warte bis < >“** (Lektion 11). In die Lücke kommt
   **„(ultrasonic sensor [port3] distance(cm)) < (20)“**. Darunter noch ein
   RGB-LED-Block mit Rot **0**, Grün **100**, Blau **0**.

![Das Kabel-Test-Programm als mBlock-Blöcke](bilder/lektion-20-kabel-test.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  Servo [port4] [slot2] auf (90) Grad eingestellt
  RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (0) Blau (0)
  Servo [port4] [slot2] auf (70) Grad eingestellt
  warte (0.5) Sekunde(n)
  Servo [port4] [slot2] auf (110) Grad eingestellt
  warte (0.5) Sekunde(n)
  Servo [port4] [slot2] auf (90) Grad eingestellt
  warte bis < (ultrasonic sensor [port3] distance(cm)) < (20) >
  RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (0) Grün (100) Blau (0)
```

</details>

Vor dem Kopf darf jetzt **nichts** stehen. Klicke auf den Hut und schau genau hin:

| Das soll passieren | Klappt nicht? Dann prüfe … |
|--------------------|----------------------------|
| 1. Das Rücklicht wird **rot**. | das Kabel in Buchse **1** |
| 2. Der Kopf dreht sich kurz hin und her. | das Kabel in Buchse **4** und den Servo in **Slot 2** |
| 3. Du hältst die Hand vor den Kopf: Das Rücklicht wird **grün**. | das Kabel in Buchse **3** |

Wird das Rücklicht **sofort** grün, ganz ohne Hand? Dann prüfe auch das Kabel in
Buchse **3**. Zum Umstecken den mBot immer erst **ausschalten**.

Alles klappt? Super, deine Katze ist startklar! ✅

### Teil 3: Kopfschütteln

Zieh jetzt den **ersten RGB-LED-Block** nach links in die Block-Liste. Alles, was
darunter hängt, geht mit und verschwindet. Nur der Hut und der erste Servo-Block
(mit der Zahl **90**) bleiben liegen. Bau weiter:

9. **Steuerung** → **„wiederhole fortlaufend“** darunter.
10. **Steuerung** → **„wenn < >, dann … sonst“** in die Schleife. In die Lücke
    kommt die Frage aus Lektion 4:
    **„(ultrasonic sensor [port3] distance(cm)) < (20)“**.
11. Ins obere Maul (**dann**) kommt das Schimpfen:
    - **Servo Pack** → **RGB-LED**-Block mit Rot **255**, Grün **0**, Blau **0**
    - **Steuerung** → **„wiederhole (3)“**. In diese Schleife:
      - Servo-Block mit **60**
      - **Steuerung** → **„warte (0.3) Sekunde(n)“**
      - Servo-Block mit **120**
      - **„warte (0.3) Sekunde(n)“**
    - Unter die kleine Schleife: Servo-Block mit **90** und
      **„warte (0.5) Sekunde(n)“**. So schaut die Katze wieder nach vorne.
12. Ins untere Maul (**sonst**): noch ein **RGB-LED**-Block, aber mit Rot **0**,
    Grün **100**, Blau **0**. Grün heißt: Alles ist ruhig.

> **Warum das Warten?** Der Servo braucht einen kleinen Moment, bis er
> angekommen ist. Ohne Warten kommt der nächste Befehl schon, bevor der Kopf
> sich richtig gedreht hat.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-20-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  Servo [port4] [slot2] auf (90) Grad eingestellt
  wiederhole fortlaufend
    wenn < (ultrasonic sensor [port3] distance(cm)) < (20) >, dann
      RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (0) Blau (0)
      wiederhole (3)
        Servo [port4] [slot2] auf (60) Grad eingestellt
        warte (0.3) Sekunde(n)
        Servo [port4] [slot2] auf (120) Grad eingestellt
        warte (0.3) Sekunde(n)
      Servo [port4] [slot2] auf (90) Grad eingestellt
      warte (0.5) Sekunde(n)
    sonst
      RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (0) Grün (100) Blau (0)
```

</details>

## Probier es aus!

1. **Live**-Modus, mBot **verbunden**. Vor der Katze ist nichts im Weg.
2. Klicke auf **„wenn mBot (mCore) startet“**. Das Rücklicht wird **grün**.
3. Halte deine Hand vor den Kopf. Das Rücklicht wird **rot**, und die Katze
   schüttelt den Kopf: *Nein, nein, nein!* 🙀
4. Nimm die Hand weg. Die Katze beruhigt sich wieder.

Zum Stoppen oben auf **Stopp** ⏹️ klicken.

### Klappt es nicht? 🔍

- **Du findest den Servo-Block nicht?** Hol zuerst die Erweiterung
  **Servo Pack**, wie oben bei
  **[Vorher: Die Servo-Blöcke holen](#vorher-die-servo-blöcke-holen)**.
- **Du bist nicht sicher, woran es liegt?** Mach noch einmal den **Kabel-Test**
  aus Teil 2.
- **Der Kopf bewegt sich nicht?** Steht **port4** und **slot2** im Block? Steckt
  der Servo fest im Adapter? Ist der mBot **eingeschaltet**? Das USB-Kabel
  allein hat zu wenig Kraft.
- **Der Kopf schaut bei 90 schief?** Dann sitzt der Servo-Arm schief. Zieh einen
  neuen Servo-Block auf eine freie Stelle, stell **port4**, **slot2** und **90**
  ein und klicke ihn an. Schalte dann den mBot aus, schraub den Arm ab und setz
  ihn gerade wieder auf.
- **Der Servo brummt oder der mBot geht plötzlich aus?** Meistens sind die
  **Batterien** schwach. Oder der Kopf stößt irgendwo an. Steht in einem
  Servo-Block eine Zahl **kleiner als 15** oder **größer als 165**?
- **Das Rücklicht bleibt dunkel?** Prüfe, ob das Modul in Buchse **1** steckt.
  Hast du den Block mit **„RGB-LED [port1]“** genommen? Der Block „LED [alle]“
  ist für die zwei Lichter **vorne auf dem Board**.
- **Die Katze schimpft die ganze Zeit?** Vielleicht sieht sie ein Kabel oder den
  Tisch. Leg die Kabel nach hinten.

## Was ist passiert?

Du hast dem Servo **Winkel** gegeben: 60, 120, 60, 120 … Schnell hintereinander
sieht das aus wie Kopfschütteln. Es ist wie beim Daumenkino: Viele kleine
Stellungen werden zu einer **Bewegung**.

Servos stecken in ganz vielen Dingen: in Roboter-Armen, in ferngesteuerten Autos
(sie lenken die Räder) und in Flugzeug-Modellen. ✈️

## Kleine Herausforderung 🌟

- **Ängstliche Katze:** Lass sie viel **kleiner und schneller** zittern. (Tipp:
  Nimm 80 und 100 und warte nur 0.1 Sekunden.)
- **Miau!** Lass die Katze beim Kopfschütteln einen Ton spielen.
- **Zufalls-Blick:** Lass die Katze im „sonst“-Maul ab und zu irgendwohin
  schauen. (Tipp: **„zufällige Zahl zwischen (60) und (120)“** passt in das
  Winkel-Feld. Danach **„warte (1) Sekunde(n)“**, sonst zappelt sie.)

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Katzen-Mechaniker“** verdient! Du kannst jetzt den
Kopf deiner Katze auf jeden Winkel von 15 bis 165 stellen.

## Nächste Lektion

Der Kopf kann sich drehen, und auf dem Kopf sitzt ein Sensor. Merkst du was? In
**[Lektion 21](lektion-21-radar-kopf.md)** schaut sich deine Katze um und findet
heraus, **auf welcher Seite** deine Hand ist!
