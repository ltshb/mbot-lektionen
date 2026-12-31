# Lektion 10 – Toooor! Nachrichten an alle 📣🏆

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute lernst du, wie Figuren sich gegenseitig **Nachrichten** schicken. Eine
Figur ruft etwas – und alle anderen Figuren hören es und reagieren darauf.

Wenn ein Tor fällt, ruft der Ball **„Tor!“** an alle: Der Spieler **jubelt**
und läuft zurück, der Torwart ist **traurig**. Damit ist dein Fußballspiel
**fertig**! 🏆

## Was du brauchst

- Dein Fußball-Projekt aus **[Lektion 9](lektion-09-zufall-torwart.md)** mit
  **Spieler**, **Ball**, **Tor**, **Torwart** und der Anzeigetafel **Tore**.

## Die neue Idee: Nachrichten

> 🎲 **Spiel zum Aufwärmen:** Ihr seid mindestens zu dritt. Eine Person ist der
> **Schiedsrichter**. Alle anderen bekommen ein geheimes Kommando, was sie tun
> sollen, wenn sie ein bestimmtes Wort hören. Zum Beispiel:
>
> - **Spieler:** Bei **„Tor!“** → Arme hochreißen und jubeln.
> - **Torwart:** Bei **„Tor!“** → hinsetzen und traurig gucken.
>
> Der Schiedsrichter ruft nur **ein Wort**: „Tor!“ Und jeder macht **seine
> eigene** Sache. Der Schiedsrichter muss gar nicht wissen, was die anderen
> tun!

In mBlock geht das mit zwei Blöcken aus **Ereignisse**:

| Block | Was er macht |
|-------|--------------|
| **„sende [Tor] an alle“** | ruft die Nachricht **Tor** laut über das ganze Spielfeld |
| **„wenn ich [Tor] empfange“** | ein Hut: Das Programm darunter startet, sobald jemand **Tor** ruft |

Bis jetzt hat jede Figur nur **selbst nachgeschaut**, ob sie etwas berührt.
Mit Nachrichten können Figuren sich gegenseitig **Bescheid sagen**.

## Schritt für Schritt

### Teil 1: Der Ball ruft „Tor!“

1. Klicke auf den **Ball** und suche sein Programm mit **„berührt [Tor]?“**.
2. Nimm den Block **„gebe (Tore) für (1) Sekunden aus“** heraus und wirf ihn
   weg (ganz nach links zu den Blöcken ziehen). Jubeln macht ab jetzt der
   Spieler!
3. Kategorie **Ereignisse** → Ziehe **„sende [Nachricht1] an alle“** in das
   „dann“, direkt **unter** „ändere [Tore] um (1)“.
4. Klicke auf das kleine Dreieck ▾ im Block und wähle **„Neue Nachricht“**.
   Schreib **Tor** und klicke auf **„OK“**.

### Teil 2: Der Spieler jubelt

5. Klicke auf den **Spieler**.
6. Kategorie **Ereignisse** → **„wenn ich [Tor] empfange“** an eine freie
   Stelle. (Steht im Block ein anderer Name? Klicke auf das Feld und wähle
   **Tor**.)
7. Darunter:
   - **„gebe (Toooor!) für (2) Sekunden aus“** (Aussehen)
   - **„gehe zu x: (-150) y: (0)“** (Bewegung) – zurück an den Startplatz

### Teil 3: Der Torwart ist traurig

8. Klicke auf den **Torwart**.
9. **„wenn ich [Tor] empfange“** an eine freie Stelle, darunter
   **„gebe (Oh nein!) für (2) Sekunden aus“**.

## Dein fertiges Programm

**Tor** bleibt wie in Lektion 7.

Figur **Ball** – das erste und das dritte Programm bleiben wie in Lektion 9.
Das zweite sieht jetzt so aus:

![Das zweite Programm vom Ball als mBlock-Blöcke](bilder/lektion-10-ball.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn <berührt [Tor]?>, dann
      ändere [Tore] um (1)
      sende [Tor] an alle
      gehe zu x: (0) y: (0)
```

</details>

Figur **Spieler** – das Programm aus Lektion 7 bleibt. Dazu kommt:

![Das neue Programm vom Spieler als mBlock-Blöcke](bilder/lektion-10-spieler.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn ich [Tor] empfange
  gebe (Toooor!) für (2) Sekunden aus
  gehe zu x: (-150) y: (0)
```

</details>

Figur **Torwart** – das Programm aus Lektion 9 bleibt. Dazu kommt:

![Das neue Programm vom Torwart als mBlock-Blöcke](bilder/lektion-10-torwart.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn ich [Tor] empfange
  gebe (Oh nein!) für (2) Sekunden aus
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁 und dribble den Ball ins Tor! In dem Moment,
in dem der Ball das Tor berührt, passiert alles gleichzeitig:

- Die Anzeigetafel zählt **+1**.
- Der Ball springt zum Anstoßpunkt.
- Der Spieler ruft **„Toooor!“**. 🙌
- Der Torwart sagt **„Oh nein!“**. 😢

**Herzlichen Glückwunsch – du hast ein echtes Fußballspiel programmiert!** ⚽🏆
Zeig es deiner Familie oder deinen Freunden. Wer schafft die meisten Tore?

### Klappt es nicht? 🔍

- **Niemand jubelt?** Steht in allen Blöcken genau dieselbe Nachricht
  **Tor**? Wenn du aus Versehen zwei Nachrichten angelegt hast (zum Beispiel
  „Tor“ und „tor“), hören die Figuren nicht aufeinander.
- **Nur der Spieler jubelt, der Torwart nicht?** Hast du den „wenn ich [Tor]
  empfange“-Hut auch wirklich beim **Torwart** gebaut? Klicke ihn an und schau
  nach.
- **Der Ball sagt immer noch den Spielstand?** Dann hast du den alten
  „gebe“-Block noch nicht weggeworfen. Das ist aber nicht schlimm. 😄

## Was ist passiert?

Der Ball hat gemerkt, dass er das Tor berührt. Dann hat er mit **„sende [Tor]
an alle“** gerufen: *„Tor!“* Diese Nachricht hören **alle** Figuren.

Jede Figur, die einen **„wenn ich [Tor] empfange“**-Hut hat, startet das
Programm darunter. Der Spieler jubelt, der Torwart ist traurig. Der Ball muss
gar nicht wissen, was die anderen tun – er ruft nur. Genau wie der
Schiedsrichter im Aufwärm-Spiel!

So bleibt jedes Programm klein und übersichtlich. Und wenn du später eine neue
Figur dazu baust, zum Beispiel einen Fan auf der Tribüne, gibst du ihr einfach
auch einen „wenn ich [Tor] empfange“-Hut.

## Kleine Herausforderung 🌟

- **Die Fans:** Füge eine neue Figur hinzu, die bei jedem Tor
  **„Olé, olé!“** ruft oder hüpft (Tipp: **„ändere y um (20)“**, kurz warten,
  **„ändere y um (-20)“**).
- **Stadion-Jubel:** Auch die **Bühne** kann Nachrichten empfangen! Klicke auf
  **Hintergrund** und baue dort **„wenn ich [Tor] empfange“** mit einem Klang
  aus der Kategorie **Klang**.
- **Abpfiff nach einer Minute:** ⏱️ Baue beim Ball ein neues Programm. Unter den
  grünen Fahnen-Hut kommen:
  - **„setze Stoppuhr zurück“** (Fühlen)
  - **„warte bis < >“** (Steuerung) mit **„( ) > (50)“** (Operatoren). Links
    kommt der runde Block **(Stoppuhr)** aus **Fühlen** hinein, rechts **60**.
  - **„sende [Abpfiff] an alle und warte“** (Ereignisse, mit einer neuen
    Nachricht **Abpfiff**). „und warte“ heißt: Der Ball wartet, bis alle mit
    ihrer Reaktion fertig sind.
  - **„stopp [alle / alles]“** (Steuerung) – das Spiel ist aus.

  Welche Figur soll beim Abpfiff was tun? Vielleicht sagt der Spieler für 2
  Sekunden die Anzahl der Tore. (Tipp: der runde Block **(Tore)** im
  „gebe“-Block, wie in Lektion 8.)

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Stadionsprecher“** verdient! Du kannst jetzt Figuren
miteinander sprechen lassen.

## Geschafft! 🏆⚽

Du hast in zehn Lektionen gelernt: **Befehle nacheinander**, **Bewegung**,
**Schleifen**, **Bedingungen**, **„wenn … sonst“**, **mehrere Figuren**,
**Koordinaten**, **Variablen**, **Zufall** und **Nachrichten**. Und du hast
damit ein ganzes **Fußballspiel** gebaut – ganz allein!

Was baust du als Nächstes? Ein Basketball-Spiel? Ein Wettrennen? Du hast jetzt
alle Werkzeuge dafür. Und wenn du einen **mBot** hast, warten die
**[mBot-Lektionen](../lektionen-mbot/README.md)** auf dich – dort fährt dein
Programm durchs echte Zimmer! 🤖
