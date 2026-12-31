# Lektion 12 – Wer ist am schnellsten? Die Stoppuhr ⏱️⚡

**Zeit:** etwa 45 Minuten

## Was du lernst

Dein mBot hat eine eingebaute **Stoppuhr**! Heute lernst du, wie man damit
**Zeit misst**. Und weil Messen allein langweilig ist, baust du daraus ein
**Reaktionsspiel**:

Der mBot leuchtet irgendwann **grün** – und du musst so schnell wie möglich
deine Hand vor seine Augen halten. Der mBot misst, wie schnell du warst. Wer in
deiner Familie hat die schnellsten Hände? 🏆

## Was du brauchst

- Deinen mBot mit **Ultraschallsensor** (Anschluss 3), verbunden, im
  **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Mitspieler für den **Wettkampf**!

## Die neue Idee: die Stoppuhr

> 🎲 **Spiel zum Aufwärmen:** Schließ die Augen und versuch zu fühlen, wann
> **10 Sekunden** um sind. Jemand anderes stoppt mit einer Uhr oder einem
> Handy. Wie nah warst du dran? Unser Gefühl für Zeit ist ziemlich ungenau –
> eine Stoppuhr ist viel besser!

Eine Stoppuhr kennst du vom Sport: **Zurücksetzen** auf 0, dann läuft sie, und
am Ende liest du ab, wie viel Zeit vergangen ist.

Die Stoppuhr des mBot findest du in der Kategorie **Fühlen**:

| Block | Was er macht |
|-------|--------------|
| **„Stoppuhr“** (rund) | sagt, wie viele **Sekunden** seit dem letzten Zurücksetzen vergangen sind |
| **„setze Stoppuhr zurück“** | stellt die Stoppuhr wieder auf **0** – und sie läuft sofort von vorn los |

> 🧪 **Forscher-Aufgabe:** Klicke auf den runden Block **„Stoppuhr“**. Du siehst
> eine Zahl wie **37.52**. Klicke nochmal – sie ist größer geworden! Jetzt klicke
> auf **„setze Stoppuhr zurück“** und gleich danach wieder auf **„Stoppuhr“**.
> Die Zahl ist ganz klein. Die Stoppuhr läuft **immer** – du kannst sie nur auf
> 0 zurückstellen.

## Millisekunden – super kleine Zeit

Deine Reaktion ist **blitzschnell**: meistens weniger als eine Sekunde. Die
Stoppuhr zeigt dann so etwas wie **0.4528**. Das ist schwer zu lesen.

Darum rechnen wir in **Millisekunden** um. Eine Millisekunde ist ein
**Tausendstel** einer Sekunde. Eine Sekunde hat also **1000** Millisekunden.

> **Sekunden · 1000 = Millisekunden**
> 0.4528 · 1000 = **452.8** Millisekunden

Und weil uns die Stelle hinter dem Punkt egal ist, **runden** wir: Aus **452.8**
wird **453**. Dafür gibt es in **Operatoren** den Block **„runde ( )“**.

## Schritt für Schritt

### Vorbereitung: eine Variable für das Ergebnis

1. Kategorie **Variablen** → **„Neue Variable“** → Name: **Reaktionszeit** →
   **„OK“**. Lass das **Häkchen** an, damit du die Zeit auf der Bühne siehst.

### Das Spiel bauen

2. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.

3. Kategorie **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot (0) Grün (0)
   Blau (0)“**. Alles dunkel – mach dich bereit!

4. Kategorie **Steuerung** → **„warte (1) Sekunde(n)“**. Damit niemand das
   Startsignal erraten kann, würfeln wir die Wartezeit:
   **Operatoren** → **„zufällige Zahl zwischen (2) und (6)“** in das Zahlenfeld
   von „warte“.

5. Kategorie **Zeigen** → **„LED [alle] in Farbe [grün] einschalten“**. Das ist
   das **Startsignal**!

6. Kategorie **Fühlen** → **„setze Stoppuhr zurück“**. Genau jetzt beginnt die
   Messung.

7. Kategorie **Steuerung** → **„warte bis < >“**. In die Lücke:
   **„( ) < (50)“** mit **„ultrasonic sensor [port3] distance(cm)“** links und
   **10** rechts. Der mBot wartet, bis deine Hand ankommt.

8. Kategorie **Variablen** → **„setze [Reaktionszeit] auf (0)“**. Jetzt die
   Rechnung ins Zahlenfeld bauen – von außen nach innen:
   - **Operatoren** → **„runde ( )“** ins Feld.
   - **Operatoren** → **„( ) * ( )“** in das Feld von „runde“.
   - **Fühlen** → **„Stoppuhr“** ins **linke** Feld von „*“.
   - **1000** ins **rechte** Feld.

9. Zum Schluss: **Zeigen** → **„spiele Note [C5] für (0.25) Schläge“** und
   **„Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)“**.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-12-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)
  warte (zufällige Zahl zwischen (2) und (6)) Sekunde(n)
  LED [alle] in Farbe [grün] einschalten
  setze Stoppuhr zurück
  warte bis < (ultrasonic sensor [port3] distance(cm)) < (10) >
  setze [Reaktionszeit] auf (runde ((Stoppuhr) * (1000)))
  spiele Note [C5] für (0.25) Schläge
  Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)
```

</details>

## Probier es aus!

1. Stell den mBot an die Tischkante oder auf den Boden, mit **freiem Platz**
   vor ihm.
2. Halte deine Hand etwa **30 cm** vor seine Augen – nicht näher!
3. Klick auf die **grüne Flagge** 🏁 und **pass gut auf** …
4. **GRÜN!** Schnell die Hand **ganz nah** vor die Augen! ✋💨
5. Piep! Schau auf die **Bühne**: Dort steht deine **Reaktionszeit** in
   Millisekunden.

### Wettkampf! 🏆

Spielt mehrere Runden und schreibt die Zeiten auf:

| Name | Runde 1 | Runde 2 | Runde 3 | Beste Zeit |
|------|---------|---------|---------|------------|
| | | | | |
| | | | | |

Wer die **kleinste** Zahl hat, hat gewonnen – denn kleine Zahl heißt: **schnell**!

> 💡 Der mBot braucht im Live-Modus selbst ein bisschen Zeit, um zu messen und
> die Nachricht durch das Kabel zu schicken. Darum sind die Zeiten etwas länger
> als bei einer Profi-Messung. Für euren Wettkampf ist das egal – es ist ja für
> alle gleich.

### Klappt es nicht? 🔍

- **Es piept sofort, wenn es grün wird?** Deine Hand war schon näher als 10 cm.
  Halte sie weiter weg.
- **Es piept nie?** Ist die Hand **näher als 10 cm**? Probier es auch mal mit
  einem Buch – das „sieht“ der Ultraschall besonders gut.
- **Die Reaktionszeit zeigt 0?** Prüfe die Reihenfolge: Erst
  **„setze Stoppuhr zurück“**, dann **„warte bis“**, dann **„setze
  [Reaktionszeit] auf …“**.

## Was ist passiert?

Der mBot hat drei Dinge gemacht, die du schon kennst – und eine neue:

1. Er hat eine **zufällige Zeit** gewartet (Zufall, Lektion 8).
2. Beim grünen Licht hat er die **Stoppuhr auf 0 gestellt** (neu!).
3. Er hat **gewartet, bis** deine Hand da war (Lektion 11).
4. Dann hat er auf die Stoppuhr geschaut, **umgerechnet** (Lektion 9) und das
   Ergebnis in die **Variable** gelegt (Lektion 7).

Siehst du, wie die Ideen jetzt zusammenpassen wie Puzzleteile? 🧩

## Kleine Herausforderung 🌟

- **Mogeln verboten:** Manche halten die Hand schon **vorher** ganz nah hin! 😏
  Baue direkt **vor** dem grünen Licht eine Kontrolle ein:
  **wenn** die Entfernung **kleiner als 10** ist, **dann** leuchte **rot**,
  spiele einen **tiefen** Ton (**C3**) und beende alles mit dem Block
  **„stopp [alle / alles]“** aus **Steuerung**. Der Block **„stopp [alle / alles]“** hält
  sofort **alle** Programme an – wie die rote Stopp-Taste, nur von innen.
- **Rekord-Halter:** Leg eine zweite Variable **Rekord** an. Setz sie **einmal**
  auf **9999**: Zieh **„setze [Rekord] auf (9999)“** auf eine freie Stelle und
  klicke **einmal** darauf. Steck ihn **nicht** ins Programm, sonst fängt der
  Rekord jede Runde wieder bei 9999 an. Nach jeder Runde: **wenn**
  Reaktionszeit **kleiner als** Rekord ist, **dann** setze Rekord auf
  Reaktionszeit – und spiele eine Siegermelodie! 🥇
- **10-Sekunden-Gefühl:** Baue ein Spiel: Die Stoppuhr startet bei grün. Du
  musst **ohne** auf die Uhr zu schauen nach genau **10 Sekunden** die Hand vor
  den mBot halten. Wer kommt am nächsten an 10000 Millisekunden?

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Zeit-Messer“** verdient! Du kannst jetzt mit der
Stoppuhr Zeiten messen und umrechnen.

## Nächste Lektion

In **[Lektion 13](lektion-13-linienfolger.md)** lernt dein mBot, einer
**schwarzen Linie** zu folgen – wie ein Zug auf Schienen. Dafür stecken wir
Fragen **ineinander**. 🚂
