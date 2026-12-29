# Lektion 11 – Das Startknopf-Rennen: „warte bis“ und „wiederhole bis“ 🏁

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute lernst du zwei schlaue Blöcke, die **auf etwas warten**:

- **„warte bis < >“** – der mBot wartet, **bis** etwas passiert.
- **„wiederhole bis < >“** – der mBot macht etwas immer wieder, **bis** etwas
  passiert.

Damit baust du einen **Rennwagen**: Er steht an der Startlinie, **wartet**, bis
du seinen **Knopf** drückst, zählt den Countdown – und rast los, **bis** er die
Ziel-Wand erreicht. Und das Ganze **ohne Kabel**! 🏎️

## Was du brauchst

- Deinen mBot mit **Ultraschallsensor** (Anschluss 3) und USB-Kabel (siehe
  **[Vorbereitung](00-vorbereitung.md)**).
- Eine **Rennstrecke**: ein freier Weg auf dem Boden, etwa **2 Meter** lang, mit
  einer **Wand** oder einem großen **Karton** als Ziel.
- Ein Stück **Klebeband** für die Startlinie (wenn du darfst).

## Die neue Idee: warten, bis …

> 🎲 **Spiel zum Aufwärmen:** Spielt „Feuer, Wasser, Blitz“ ohne Wörter:
> Alle **warten**, **bis** jemand klatscht – dann rennen alle los. Und dann
> rennen alle **so lange**, **bis** jemand „Stopp!“ ruft.

Das Leben ist voller „bis“-Sätze:

- „Warte an der Ampel, **bis** sie grün ist.“ 🚦
- „Rühr den Kuchenteig, **bis** er glatt ist.“ 🎂
- „Schaukel **so lange**, **bis** ich dich zum Essen rufe.“

In der Kategorie **Steuerung** gibt es dafür zwei Blöcke:

| Block | Was er macht |
|-------|--------------|
| **„warte bis < >“** | Das Programm bleibt hier **stehen** und wartet. Sobald die Antwort auf die Frage **Ja** ist, geht es weiter. |
| **„wiederhole bis < >“** | Wiederholt die Blöcke in seinem Maul **immer wieder** – bis die Antwort auf die Frage **Ja** ist. Dann geht es **unter** der Schleife weiter. |

Erinnerst du dich an **„wiederhole fortlaufend“**? Die hört **nie** auf.
**„wiederhole bis“** ist schlauer: Sie weiß, **wann** Schluss ist.

## Den Knopf des mBot entdecken

Schau dir das Board deines mBot genau an. Neben den Lichtern und Anschlüssen
gibt es einen **kleinen Druckknopf**. (Nicht verwechseln mit dem
Ein-/Aus-**Schalter**!)

In der Kategorie **Fühlen** gibt es eine Frage dazu:

> **„wenn OnBoard Taste [gedrückt]?“**

Der Block fängt zwar mit „wenn“ an, ist aber **kein** Steuer-Block, sondern eine
**sechseckige Frage**: *„Wird der Knopf gerade gedrückt?“*

> 🧪 **Forscher-Aufgabe (im Live-Modus):** Klicke auf den Block. Die
> Sprechblase zeigt **false**. Das ist Englisch und heißt **falsch** – also
> **Nein**. Jetzt halte den Knopf am mBot **gedrückt** und klicke noch einmal.
> Jetzt steht da **true** – das heißt **wahr**, also **Ja**!
>
> (Klappt das nicht sofort? Kein Problem – im Hochladen-Modus, den wir gleich
> benutzen, funktioniert der Knopf zuverlässig.)

## Schritt für Schritt

### Teil 1: Am Start warten

1. Kategorie **Ereignisse** → **„wenn mBot (mCore) startet“**. Wir nehmen diesen
   Hut, weil das Programm gleich **ohne Kabel** laufen soll.

2. Kategorie **Zeigen** → **„LED [alle] in Farbe [rot] einschalten“**. Rot heißt:
   „Ich stehe am Start und warte.“

3. Kategorie **Steuerung** → **„warte bis < >“** darunter.

4. Kategorie **Fühlen** → Ziehe **„wenn OnBoard Taste [gedrückt]?“** in die
   sechseckige Lücke von „warte bis“.

### Teil 2: Der Countdown

5. Jetzt der Countdown: **3 … 2 … 1 … LOS!** Hänge diese Blöcke an (alle aus
   **Zeigen**):
   - **„LED [alle] in Farbe [rot] einschalten“**
   - **„spiele Note [C4] für (1) Schläge“**
   - **„LED [alle] in Farbe [gelb] einschalten“**
   - **„spiele Note [C4] für (1) Schläge“**
   - **„LED [alle] in Farbe [grün] einschalten“**
   - **„spiele Note [C5] für (1) Schläge“** – das hohe **LOS!**

### Teil 3: Rasen bis zum Ziel

6. Kategorie **Steuerung** → **„wiederhole bis < >“** darunter.

7. Die Frage „Ist die Ziel-Wand nah?“ in die Lücke bauen:
   - **Operatoren** → **„( ) < (50)“**
   - **Fühlen** → **„ultrasonic sensor [port3] distance(cm)“** ins linke Feld
   - **15** ins rechte Feld

8. Kategorie **Aktion** → **„[fahre vorwärts] mit (50) % Leistung“** **in das
   Maul** von „wiederhole bis“. Stell die Leistung auf **70**. Brumm! 🏎️

### Teil 4: Im Ziel

9. **Unter** die „wiederhole bis“-Schleife (nicht hinein!):
   - **Aktion** → **„stoppe Bewegung“**
   - **Zeigen** → eine kleine **Siegermelodie**: **„spiele Note [C5] für (0.25)
     Schläge“**, dann **E5**, dann **G5**, dann **C6** für **(1)** Schlag. 🎺

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-11-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  LED [alle] in Farbe [rot] einschalten
  warte bis < wenn OnBoard Taste [gedrückt]? >
  LED [alle] in Farbe [rot] einschalten
  spiele Note [C4] für (1) Schläge
  LED [alle] in Farbe [gelb] einschalten
  spiele Note [C4] für (1) Schläge
  LED [alle] in Farbe [grün] einschalten
  spiele Note [C5] für (1) Schläge
  wiederhole bis < (ultrasonic sensor [port3] distance(cm)) < (15) >
    [fahre vorwärts] mit (70) % Leistung
  stoppe Bewegung
  spiele Note [C5] für (0.25) Schläge
  spiele Note [E5] für (0.25) Schläge
  spiele Note [G5] für (0.25) Schläge
  spiele Note [C6] für (1) Schläge
```

</details>

## Probier es aus – ohne Kabel!

1. Stelle im Geräte-Bereich von **Live** auf **Hochladen** um.
2. Klicke auf **„Hochladen“** und warte, bis mBlock meldet, dass es fertig ist.
3. Der mBot leuchtet **rot** – er wartet schon! Zieh jetzt das **USB-Kabel ab**.
4. Stell den mBot an die **Startlinie**, mit den Augen Richtung Ziel-Wand.
5. Drück den **Knopf** auf dem Board!
6. 🔴 Piep … 🟡 Piep … 🟢 **PIEEP** – und los! Der mBot rast zur Wand und hält
   kurz davor an. Siegermelodie! 🏆

**Noch eine Runde?** Schalte den mBot **aus und wieder ein**. Bei jedem
Einschalten startet dein Programm von vorn und wartet wieder auf den Knopf.

> 💡 Wenn du danach wieder im **Live**-Modus arbeiten willst, musst du die
> Firmware erneuern – siehe
> **[Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus)**.

### Klappt es nicht? 🔍

- **Er fährt los, ohne dass ich drücke?** Liegt die Knopf-Frage wirklich **in**
  der Lücke von „warte bis“?
- **Er hält nicht an der Wand?** Liegt der Fahr-Block **im Maul** von „wiederhole
  bis“ und **„stoppe Bewegung“ darunter**? Ist die Wand groß und flach genug für
  den Ultraschall?
- **Er knallt trotzdem an die Wand?** Bei hohem Tempo braucht er einen längeren
  Bremsweg – wie ein echtes Auto! Mach die **15** größer, zum Beispiel **25**.

## Was ist passiert?

1. Der Block **„warte bis“** hat das Programm **angehalten**. Immer wieder hat
   der mBot gefragt: „Wird mein Knopf gedrückt?“ – Nein … Nein … Nein … **Ja!**
   Erst dann ging es weiter.
2. Der Countdown lief ganz normal von oben nach unten.
3. **„wiederhole bis“** hat den mBot **immer wieder** fahren lassen und dabei
   jedes Mal gefragt: „Ist die Wand schon näher als 15 cm?“ Bei **Ja** war die
   Schleife fertig.
4. Dann ging es **unter** der Schleife weiter: anhalten, Siegermelodie.

Anders als bei „wiederhole fortlaufend“ geht es nach „wiederhole bis“
**weiter** – das Programm hat ein **Ende**!

> 💡 **Noch ein Knopf-Block:** In der Kategorie **Ereignisse** gibt es auch einen
> Hut **„Wenn onboard-Taste [gedrückt]“**. Er startet ein Programm, sobald der
> Knopf gedrückt wird – genau wie die Tasten-Hüte aus Lektion 6.

## Kleine Herausforderung 🌟

- **Rennen gegen Freunde:** Habt ihr zwei mBots? Lasst sie gegeneinander
  antreten! Wer stellt die schnellste Leistung ein, ohne an die Wand zu krachen?
- **Rückfahrt:** Lass den mBot im Ziel nach der Melodie **umdrehen** und mit
  **„wiederhole bis“** zurückfahren, bis er die **andere** Wand erreicht.
- **Nachtfahrt:** Mach statt des Knopfes ein **Licht-Signal**: **„warte bis <
  (Licht-Sensor [on-board] Lichtstärke) < ( ) >“**. Als Zahl nimmst du einen
  Wert **zwischen** „Licht an“ und „Hand drüber“ aus deiner Tabelle in
  Lektion 10. Dann startet der mBot, wenn du deine **Hand über ihn** hältst! ✋

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Startknopf-Profi“** verdient! Du kannst jetzt Programme
bauen, die geduldig **warten** und **wissen, wann Schluss ist**.

## Nächste Lektion

Wie schnell bist **du** eigentlich? In
**[Lektion 12](lektion-12-stoppuhr-reaktionsspiel.md)** baust du ein
**Reaktionsspiel** mit der **Stoppuhr** des mBot. Wer hat die schnellsten
Hände? ⚡
