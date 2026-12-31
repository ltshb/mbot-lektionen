# Lektion 9 – Das Zauber-Instrument: rechnen mit Operatoren 🧮🎶

**Zeit:** etwa 45 Minuten

## Was du lernst

Computer sind **Rechenmeister**. Sie können in einer Sekunde Millionen Aufgaben
lösen! Heute lernst du, wie du deinen mBot **rechnen** lässt – mit den
**Rechen-Blöcken** aus der Kategorie **Operatoren**.

Und dann zauberst du: Du verwandelst den mBot in ein **Musikinstrument, das du
spielst, ohne es zu berühren**. Bewegst du die Hand vor seinen Augen, ändert
sich der Ton. So ein Instrument gibt es wirklich – es heißt **Theremin**. 🪄

## Was du brauchst

- Deinen mBot mit **Ultraschallsensor** (Anschluss 3), verbunden, im
  **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).

## Die neue Idee: Rechen-Blöcke

> 🎲 **Spiel zum Aufwärmen:** Kopfrechen-Duell! Eine Person stellt Aufgaben,
> die andere rechnet: 3 + 4? 10 − 3? 5 · 2? Dann tauscht ihr. Gleich darf der
> mBot mitspielen – und er schummelt nie. 😉

In der Kategorie **Operatoren** findest du vier grüne Rechen-Blöcke:

| Block | Rechenart | Beispiel | Ergebnis |
|-------|-----------|----------|----------|
| **„( ) + ( )“** | plus | 3 + 4 | 7 |
| **„( ) - ( )“** | minus | 10 - 3 | 7 |
| **„( ) * ( )“** | mal | 6 * 7 | 42 |
| **„( ) / ( )“** | geteilt | 20 / 4 | 5 |

> 💡 Am Computer schreibt man **mal** mit einem Sternchen **\*** und **geteilt**
> mit einem Schrägstrich **/**. So steht es auch auf den Blöcken.

### Teste den Rechenmeister

1. Kategorie **Operatoren** → Ziehe **„( ) + ( )“** in die Mitte.
2. Schreib **3** ins linke und **4** ins rechte Feld.
3. **Klicke** auf den Block. Eine Sprechblase zeigt: **7**. ✅
4. Probier auch **„( ) * ( )“** mit **6** und **7** aus. Was kommt heraus?
5. Jetzt eine schwere Aufgabe: **123 * 456**. Schaffst du das im Kopf?
   Der mBot schafft es sofort! 🤯

Das Tolle: In die Felder kannst du nicht nur Zahlen schreiben, sondern auch
**runde Blöcke** hineinlegen – zum Beispiel den **Sensor** oder eine
**Variable**. Dann rechnet der mBot mit **dem Wert, den der Block gerade hat**.

## Ein neuer Ton-Block: Töne aus Zahlen

In der Kategorie **Zeigen** gibt es einen besonderen Ton-Block:

> **„Spiele Ton in Frequenz (700) Hz für (1) Sek“**

Ein Ton ist eigentlich **zitternde Luft**. Die **Frequenz** sagt, **wie oft
pro Sekunde** die Luft zittert. Man misst sie in **Hertz** (kurz **Hz**).

- **Kleine Zahl** (zum Beispiel 150) → die Luft zittert langsam → **tiefer
  Brumm-Ton** wie ein Bär. 🐻
- **Große Zahl** (zum Beispiel 2000) → die Luft zittert schnell → **hoher
  Pfeif-Ton** wie ein Vögelchen. 🐦

> 🧪 **Forscher-Aufgabe:** Zieh den Block in die Mitte, stell die Zeit auf
> **0.5** und klicke darauf – einmal mit **150**, einmal mit **700**, einmal
> mit **2000**. Hörst du den Unterschied?

## Der Zauber-Plan

Jetzt verbinden wir beides. Der mBot misst die **Entfernung** zu deiner Hand
und **rechnet daraus einen Ton aus**:

> **Ton = Entfernung · 20**

| Hand ist … | Entfernung | Rechnung | Ton |
|------------|-----------|----------|-----|
| ganz nah | 5 cm | 5 · 20 | 100 Hz – tief 🐻 |
| mittel | 15 cm | 15 · 20 | 300 Hz |
| weiter weg | 35 cm | 35 · 20 | 700 Hz – hoch 🐦 |

Und wenn **gar keine Hand** da ist? Dann soll der mBot **still** sein. Dafür
benutzen wir wieder den „wenn“-Block: Nur **wenn** die Hand näher als **40 cm**
ist, spielt er.

## Schritt für Schritt

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.

3. Kategorie **Steuerung** → **„wenn < >, dann“** in die Schleife.

4. Die Frage „Ist die Hand näher als 40 cm?“ bauen:
   - **Operatoren** → **„( ) < (50)“** in die sechseckige Lücke.
   - **Fühlen** → **„ultrasonic sensor [port3] distance(cm)“** ins linke Feld.
   - **40** ins rechte Feld.

5. Kategorie **Zeigen** → **„Spiele Ton in Frequenz (700) Hz für (1) Sek“** in
   das Maul des „wenn“-Blocks. Stell die Zeit auf **0.1**.

6. Jetzt der Zauber – die Rechnung:
   - **Operatoren** → Ziehe **„( ) * ( )“** auf das Feld **700**.
   - **Fühlen** → Ziehe **„ultrasonic sensor [port3] distance(cm)“** in das
     **linke** Feld des Mal-Blocks.
   - Schreib **20** ins **rechte** Feld.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-09-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn < (ultrasonic sensor [port3] distance(cm)) < (40) >, dann
      Spiele Ton in Frequenz ((ultrasonic sensor [port3] distance(cm)) * (20)) Hz für (0.1) Sek
```

</details>

## Probier es aus!

1. **Live**-Modus, mBot verbunden. Stell den mBot so hin, dass vor ihm **viel
   Platz** ist (keine Wand in der Nähe).
2. Klick auf die **grüne Flagge** 🏁.
3. Halte deine Hand **ganz nah** vor die Augen – ein **tiefer** Ton!
4. Zieh die Hand **langsam weg** – der Ton wird **höher und höher**! 🎶
5. Nimm die Hand ganz weg – **Stille**.

Spiel eine **Sirene**, indem du die Hand schnell vor und zurück bewegst. Oder
versuch, ein **Lied** zu spielen. Das ist gar nicht so leicht – echte
Theremin-Spieler üben jahrelang!

Zum Beenden: **Stopp** ⏹️.

### Klappt es nicht? 🔍

- **Der mBot piept die ganze Zeit, auch ohne Hand?** Ist vielleicht eine Wand
  oder ein Möbelstück näher als 40 cm? Dreh den mBot in einen freien Bereich.
- **Der Ton ändert sich nicht?** Liegt der **Sensor-Block im Mal-Block** und der
  **Mal-Block im Ton-Block**? Bau zum Testen noch einen Mal-Block mit dem Sensor
  und der **20** auf eine **freie Stelle** daneben und klicke darauf. Zeigt die
  Sprechblase eine Zahl, die sich ändert, wenn du die Hand bewegst? (Klickst du
  auf einen Block **im** Programm, startet oder stoppt das ganze Programm.)
- **Es klingt abgehackt?** Das ist bei diesem Instrument normal: Jeder Ton ist
  nur **0.1** Sekunden lang, dann misst der mBot neu. So kann er schnell auf
  deine Hand reagieren.

## Was ist passiert?

In jeder Runde der Schleife hat der mBot **drei Sachen** gemacht:

1. Er hat die **Entfernung gemessen** (zum Beispiel 12 cm).
2. Er hat **gerechnet**: 12 · 20 = 240.
3. Er hat einen Ton mit **240 Hz** gespielt.

Und weil die Schleife das viele Male pro Sekunde wiederholt, folgt der Ton
deiner Hand – fast wie Zauberei! Dabei ist es nur: **messen, rechnen,
spielen**.

Rechnen mit Sensor-Werten benutzen echte Maschinen ständig: Die Einparkhilfe im
Auto piept **schneller**, je **näher** die Wand kommt. Das ist ganz ähnlich wie
dein Theremin!

## Kleine Herausforderung 🌟

- **Andere Tonleiter:** Ändere die **20** in **10** oder in **40**. Wie klingt
  dein Instrument jetzt?
- **Doppel-Rechnung:** Lege einen **„( ) + ( )“**-Block in den Ton und rechne
  **(Entfernung · 20) + 200**. Jetzt fängt der tiefste Ton nicht so tief an.
  (Tipp: Den Mal-Block legst du **in** den Plus-Block.)
- **Farb-Theremin:** Lass auch die **Farbe** von der Hand abhängen. Lege in den
  Block **„Einschalten [alle] Licht mit Farbe Rot ( ) Grün ( ) Blau ( )“** bei
  **Rot** die Rechnung **Entfernung · 6** und bei Blau **0**. Je weiter die
  Hand, desto röter!
- **Sanft bremsen:** Bau einen mBot, der zur Wand fährt und **immer langsamer**
  wird, je näher er kommt. Tipp: **„[fahre vorwärts] mit ((Entfernung / 2) +
  30) % Leistung“** – und wenn die Entfernung **kleiner als 10** ist,
  **„stoppe Bewegung“**. Warum **+ 30**? Unter etwa 30 % Leistung bleibt der
  mBot stehen (das kennst du aus Lektion 7). So rollt er immer noch, auch kurz
  vor der Wand.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Rechen-Zauberer“** verdient! Du kannst jetzt mit
Zahlen, Sensoren und Rechen-Blöcken zaubern.

## Nächste Lektion

In **[Lektion 10](lektion-10-und-oder-nicht-nachtwaechter.md)** baust du einen
**Nachtwächter**, der nur **nachts** Alarm schlägt. Dafür lernst du, mehrere
Fragen zu verbinden – mit den Zauberwörtern **und**, **oder** und **nicht**. 🌙
