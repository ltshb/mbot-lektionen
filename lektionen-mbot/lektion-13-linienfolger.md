# Lektion 13 – Der Linienfolger: Fragen in Fragen 🚂〰️

**Zeit:** etwa 60 Minuten

## Was du lernst

Heute lernt dein mBot, einer **schwarzen Linie** zu folgen – ganz allein, wie
ein Zug auf seinen Schienen. Dafür benutzt du den **Linienfolger-Sensor** unter
dem mBot.

Die neue Programmier-Idee: Du steckst einen **„wenn … dann … sonst“**-Block
**in** einen anderen. So kann der mBot zwischen **mehr als zwei** Möglichkeiten
wählen. Das nennt man **verschachtelte Bedingungen**.

## Was du brauchst

- Deinen mBot mit dem **Linienfolger-Sensor**. Das ist das Teil **vorne unten**
  am mBot, das auf den Boden schaut. Er steckt meistens am **Anschluss 2**.
- Eine **schwarze Linie** auf hellem Untergrund:
  - die **Linien-Karte** mit der schwarzen Acht, die beim mBot dabei war, **oder**
  - schwarzes **Isolierband**, das du auf einen hellen Boden oder auf große
    weiße Papierbögen klebst (frag vorher, ob du darfst). Mach die Kurven schön
    **rund**, nicht eckig!
- USB-Kabel, **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).

## Den Linienfolger-Sensor kennenlernen

Der Sensor hat **zwei Augen** nebeneinander: ein **linkes** und ein **rechtes**.
Jedes Auge schickt Licht nach unten und schaut, ob es zurückkommt:

- Ein **weißer** Boden wirft viel Licht zurück. → „Ich sehe **weiß**!“
- Eine **schwarze** Linie schluckt das Licht. → „Ich sehe **schwarz**!“

In der Kategorie **Fühlen** gibt es dafür die Frage:

> **„Ist Linien-Verfolgungs-Sensor [port2] [linke Seite] auf [schwarz] gesetzt?“**

Ein langer Name! Er bedeutet: *„Sieht der Linienfolger an Anschluss 2 mit der
**linken Seite** **Schwarz**?“* Im mittleren Feld kannst du wählen:

| Auswahl | Bedeutung |
|---------|-----------|
| **linke Seite** | das linke Auge sieht Schwarz |
| **rechte Seite** | das rechte Auge sieht Schwarz |
| **alle / alles** | **beide** Augen sehen Schwarz |
| **keine** | **kein** Auge sieht Schwarz |

> 🧪 **Forscher-Aufgabe:** Halte den mBot so über die Linie, dass **beide**
> Augen über Schwarz sind. Stell das mittlere Feld auf **[alle / alles]** und
> klicke auf den Block: **true** (Ja)! Jetzt verschieb den mBot ein bisschen
> nach rechts, sodass nur noch ein Auge über der Linie ist. Was sagen
> **[linke Seite]** und **[rechte Seite]** jetzt?
>
> Schau dabei auch auf den Sensor selbst: Er hat **kleine Lämpchen**, die sich
> ändern, je nachdem, ob ein Auge Schwarz oder Weiß sieht.

## Die neue Idee: Fragen in Fragen

> 🎲 **Spiel zum Aufwärmen:** Was ziehst du heute an? Beantworte die Fragen der
> Reihe nach:
>
> ```
> Regnet es?
>   JA   -> Regenjacke! ☔
>   NEIN -> Ist es kalt?
>             JA   -> Pulli! 🧥
>             NEIN -> T-Shirt! 👕
> ```
>
> Die zweite Frage stellst du nur, wenn die erste mit **Nein** beantwortet
> wurde. Die Frage steckt **in** der ersten Frage – wie eine Puppe in der Puppe.
> 🪆

Für unseren Linienfolger gibt es **vier** Möglichkeiten. Mit einem einzigen
„wenn … sonst“ geht das nicht – dafür stecken wir drei ineinander:

```text
Sehen beide Augen Schwarz?
  JA   -> Die Linie ist genau unter mir: geradeaus! ⬆️
  NEIN -> Sieht nur das linke Auge Schwarz?
            JA   -> Die Linie ist links: nach links lenken! ↖️
            NEIN -> Sieht nur das rechte Auge Schwarz?
                      JA   -> Die Linie ist rechts: nach rechts lenken! ↗️
                      NEIN -> Ich habe die Linie verloren: zurück! ⬇️
```

## Lenken mit zwei Rädern

Zum Lenken benutzen wir den Block aus **Aktion**:

> **„linkes Rad dreht mit (50)% der Leistung, rechtes Rad mit (50) %“**

Damit steuerst du jedes Rad **einzeln** – wie bei einem Panzer oder einem
Rollstuhl:

| Links | Rechts | Der mBot … |
|-------|--------|------------|
| 40 | 40 | fährt **geradeaus** |
| 0 | 40 | dreht sich nach **links** (nur das rechte Rad schiebt) |
| 40 | 0 | dreht sich nach **rechts** (nur das linke Rad schiebt) |

## Schritt für Schritt

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.

3. **Erste Frage:** **Steuerung** → **„wenn < >, dann … sonst“** in die
   Schleife. In die Lücke: **Fühlen** →
   **„Ist Linien-Verfolgungs-Sensor [port2] [alle / alles] auf [schwarz]
   gesetzt?“** (mittleres Feld auf **alle / alles** stellen).
   - **dann:** **Aktion** → **„linkes Rad dreht mit (40)% der Leistung, rechtes
     Rad mit (40) %“**.

4. **Zweite Frage** – **in das „sonst“-Maul** der ersten:
   - Noch ein **„wenn < >, dann … sonst“**. In die Lücke: die
     Linienfolger-Frage mit **[linke Seite]**.
   - **dann:** Rad-Block mit links **0**, rechts **40**.

5. **Dritte Frage** – **in das „sonst“-Maul** der zweiten:
   - Noch ein **„wenn < >, dann … sonst“**. In die Lücke: die
     Linienfolger-Frage mit **[rechte Seite]**.
   - **dann:** Rad-Block mit links **40**, rechts **0**.
   - **sonst:** **Aktion** → **„[rückwärts bewegen] mit (30) % Leistung“**. So
     sucht der mBot die Linie, wenn er sie verloren hat.

> 💡 **Achte auf die Treppe!** Jeder neue „wenn“-Block sitzt **eine Stufe
> weiter rechts** im „sonst“ des vorherigen. Wenn du dein Programm von links
> anschaust, sieht es aus wie eine Treppe.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-13-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn < Ist Linien-Verfolgungs-Sensor [port2] [alle / alles] auf [schwarz] gesetzt? >, dann
      linkes Rad dreht mit (40)% der Leistung, rechtes Rad mit (40) %
    sonst
      wenn < Ist Linien-Verfolgungs-Sensor [port2] [linke Seite] auf [schwarz] gesetzt? >, dann
        linkes Rad dreht mit (0)% der Leistung, rechtes Rad mit (40) %
      sonst
        wenn < Ist Linien-Verfolgungs-Sensor [port2] [rechte Seite] auf [schwarz] gesetzt? >, dann
          linkes Rad dreht mit (40)% der Leistung, rechtes Rad mit (0) %
        sonst
          [rückwärts bewegen] mit (30) % Leistung
```

</details>

## Probier es aus!

1. Stell den mBot **auf die Linie**, sodass beide Augen über Schwarz sind.
2. **Live**-Modus, verbunden. Klick auf die **grüne Flagge** 🏁.
3. Der mBot fährt los und folgt der Linie! Wenn er nach links oder rechts
   abrutscht, lenkt er zurück. 🚂

Zum Beenden: **Stopp** ⏹️.

### Klappt es nicht? 🔍

- **Der mBot fährt von der Linie weg statt zurück?** Dann sind links und rechts
  bei deinem mBot vertauscht. Tausch in den **beiden Lenk-Blöcken** die Zahlen
  (also **40 und 0** statt **0 und 40** und umgekehrt).
- **Er wackelt stark hin und her und verliert die Linie?** Im Live-Modus reist
  jeder Befehl erst durch das Kabel – das dauert ein bisschen. Mach die Leistung
  kleiner (**30** statt 40) oder lade das Programm hoch (siehe Bonus).
- **Er fährt nur rückwärts?** Prüfe mit der Forscher-Aufgabe, ob der Sensor die
  Linie überhaupt sieht. Ist **port2** eingestellt? Steckt das Kabel in
  Buchse **2**? Ist die Linie dunkel genug?
- **In engen Kurven fliegt er raus?** Mach die Kurven runder oder die Leistung
  kleiner.

### Bonus: ohne Kabel fahren

Ohne Kabel fährt der Linienfolger **viel flüssiger**, weil er nicht auf den
Computer warten muss:

1. Tausch den Hut aus: Nimm **„wenn mBot (mCore) startet“** statt der grünen
   Flagge. (Die grüne Flagge funktioniert nur im Live-Modus.)
2. Stelle auf **Hochladen** um und klicke **„Hochladen“**.
3. Kabel ab, mBot auf die Linie, **aus- und einschalten** – los geht's! 🎉

(Für Live danach die Firmware erneuern – siehe
[Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus).)

## Was ist passiert?

In jeder Runde der Schleife hat der mBot **so viele Fragen gestellt wie nötig**:

- Sahen beide Augen Schwarz? Dann war er fertig – **geradeaus**. Die anderen
  Fragen hat er gar nicht mehr gestellt.
- Wenn nicht, hat er die **nächste** Frage gestellt … und so weiter.

Am Ende hat **genau eine** der vier Möglichkeiten gepasst, und der mBot hat
genau das Richtige getan. Das ist die Kraft von **verschachtelten
Bedingungen**: Damit kann ein Programm zwischen **beliebig vielen**
Möglichkeiten wählen.

Echte Roboter in Fabriken und Lagerhallen fahren übrigens oft genauso: Sie
folgen Linien auf dem Boden! 🏭

## Kleine Herausforderung 🌟

- **Wettrennen:** Wie schnell darf dein Linienfolger fahren, ohne die Linie zu
  verlieren? Stopp die Zeit für eine Runde auf der Acht!
- **Lichtsignale:** Lass den mBot beim Geradeausfahren **grün**, beim Lenken
  **gelb** und beim Suchen **rot** leuchten.
- **Die Zahlen des Sensors:** In **Fühlen** gibt es auch
  **„Linien-Verfolgungs-Sensor [port2] gebe Wert“**. Klicke ihn an, während du
  den mBot auf verschiedene Stellen hältst. Er gibt die Zahlen **0, 1, 2** oder
  **3** aus. Finde heraus, welche Zahl was bedeutet, und schreib es auf!
- **Sanftes Lenken:** Statt **0** kannst du beim Lenken auch **15** nehmen. Dann
  fährt der mBot weichere Kurven. Was ist besser?

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Lokführer“** verdient! Du kannst jetzt Bedingungen
ineinander stecken und zwischen vielen Möglichkeiten wählen.

## Nächste Lektion

In **[Lektion 14](lektion-14-ir-fernbedienung.md)** holst du die **Fernbedienung**
aus dem mBot-Karton und programmierst sie selbst. Jede Taste macht genau das,
was **du** willst! 📡
