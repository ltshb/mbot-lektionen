# Lektion 8 – Die Anzeigetafel: Variablen 📟

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute lernst du die **Variable** kennen. Eine Variable ist ein
**Merk-Kästchen**, in dem sich der Computer eine Zahl merkt. Die Zahl darin
kann sich **verändern**, während das Programm läuft.

Damit baust du eine **Anzeigetafel**: Bei jedem Tor zählt sie eins dazu. ⚽ → 1 → 2 → 3 …

## Was du brauchst

- Dein Fußball-Projekt aus **[Lektion 7](lektion-07-spielfeld-koordinaten.md)**
  mit **Spieler**, **Ball** und **Tor**.
- Für das Aufwärm-Spiel: eine kleine **Schachtel**, Zettel und einen Stift.

## Die neue Idee: die Variable

> 🎲 **Spiel zum Aufwärmen:** Klebe einen Zettel auf eine Schachtel und schreib
> darauf: **Tore**. Das ist das **Namensschild**. Leg einen Zettel mit einer
> **0** hinein.
>
> Jetzt wirft jemand einen Papierball in einen Papierkorb. Bei jedem
> Treffer holst du den Zettel heraus, rechnest **+1** und legst einen neuen
> Zettel mit der neuen Zahl hinein. Am Ende weißt du genau, wie viele Tore es
> waren – ohne mitzuzählen!

Genau das ist eine **Variable**:

- Sie hat einen **Namen** (das Namensschild – bei uns **Tore**).
- Sie hat einen **Wert** (die Zahl in der Schachtel – zum Beispiel **3**).
- Der Wert kann sich **ändern**. Darum heißt sie „Variable“ – das bedeutet
  „veränderlich“.

Auf einer echten Anzeigetafel im Stadion steht auch eine Variable: der
Spielstand!

## Die Variable anlegen

1. Klicke auf den **Ball** (er wird gleich die Tore zählen).
2. Klicke auf die Kategorie **Variablen**.
3. Klicke auf den Knopf **„Neue Variable“**.
4. Schreib bei **Variablenname** das Wort **Tore**. Lass die Auswahl **für
   alle Figuren** (alle Sprites) eingestellt. Klicke auf **„OK“**.

Jetzt hast du neue Blöcke:

| Block | Was er macht | Wie mit der Schachtel |
|-------|--------------|------------------------|
| **„(Tore)“** (rund) | gibt die Zahl heraus, die gerade drin ist | in die Schachtel schauen |
| **„setze [Tore] auf (0)“** | legt eine neue Zahl hinein | alten Zettel weg, neuen hinein |
| **„ändere [Tore] um (1)“** | zählt etwas dazu | herausnehmen, +1 rechnen, zurücklegen |

Neben dem runden Block **(Tore)** ist ein **Häkchen** ☑️. Ist es an, siehst du
die Variable oben links auf der **Bühne**. Das ist deine **Anzeigetafel**! Lass
das Häkchen **an**.

> 💡 Steht in einem Block ein anderer Name als **Tore**? Klicke auf das kleine
> Dreieck ▾ im Block und wähle **Tore**.

> 🧪 **Forscher-Aufgabe:** Klicke ein paarmal auf den Block **„ändere [Tore] um
> (1)“** links bei den Blöcken. Schau auf die Anzeigetafel! Dann klicke auf
> **„setze [Tore] auf (0)“**. Was passiert?

## Schritt für Schritt

Alle Schritte machst du beim **Ball**.

1. Suche das **erste** Programm des Balls (das mit dem Dribbeln). Steck
   **„setze [Tore] auf (0)“** aus **Variablen** direkt unter den grünen
   Fahnen-Hut, also noch **vor** die Schleife. So beginnt jedes Spiel bei 0.
   (Steht im Block ein anderer Name? Klicke auf das Feld und wähle **Tore**.)
2. Suche das **zweite** Programm des Balls (das mit **„berührt [Tor]?“**).
   Steck **„ändere [Tore] um (1)“** ganz oben in die Öffnung von „dann“, noch
   **vor** „gebe (Tor!) für (1) Sekunden aus“.
3. Jetzt soll der Ball den **Spielstand** verkünden. Ziehe den runden Block
   **„(Tore)“** aus **Variablen** genau auf das Wort **Tor!** im „gebe“-Block.
   Lass los, wenn das Feld weiß aufleuchtet. Jetzt steht dort **(Tore)** statt
   „Tor!“.

Das war's schon! Drei Blöcke – und dein Spiel hat eine Anzeigetafel.

## Dein fertiges Programm

Die Figuren **Tor** und **Spieler** bleiben wie in Lektion 7.

Figur **Ball** (zwei Programme). Im Bild stehen sie untereinander. In mBlock ist
es egal, wo sie liegen:

![Die zwei Programme vom Ball als mBlock-Blöcke](bilder/lektion-08-ball.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  setze [Tore] auf (0)
  gehe zu x: (0) y: (0)
  wiederhole fortlaufend
    wenn <berührt [Spieler]?>, dann
      zeige auf [Spieler]
      drehe ↻ um (180) Grad
      gehe (30) Schritte
      pralle vom Rand ab

wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn <berührt [Tor]?>, dann
      ändere [Tore] um (1)
      gebe (Tore) für (1) Sekunden aus
      gehe zu x: (0) y: (0)
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Oben links auf der Bühne steht **Tore 0**.
Dribble den Ball ins Tor – die Anzeige springt auf **1**, und der Ball ruft
**„1“**! Noch ein Tor: **2**! 🎉

Klickst du wieder auf die grüne Fahne, geht es von vorne los: **Tore 0**.

### Klappt es nicht? 🔍

- **Keine Anzeige auf der Bühne?** Setz das Häkchen ☑️ vor dem runden Block
  **(Tore)** in der Kategorie **Variablen**.
- **Die Zahl zählt immer weiter, auch ohne Tor?** Dann steht „ändere [Tore]
  um (1)“ **außerhalb** des „wenn“. Es muss **in** der Öffnung von „dann“
  stehen.
- **Die Zahl wird nie wieder 0?** Fehlt **„setze [Tore] auf (0)“** am Anfang?
- **Der Ball sagt „Tore“ statt einer Zahl?** Dann hast du das Wort **Tore**
  eingetippt. Du musst den **runden Block** aus **Variablen** hineinziehen.

## Was ist passiert?

Die Variable **Tore** ist wie die Schachtel aus dem Aufwärm-Spiel. Am Anfang
legt **„setze [Tore] auf (0)“** eine 0 hinein. Bei jedem Tor nimmt **„ändere
[Tore] um (1)“** die Zahl heraus, rechnet **+1** und legt sie zurück. Und
der runde Block **(Tore)** schaut in die Schachtel und sagt, was gerade
drinliegt.

Du benutzt Variablen übrigens schon dein ganzes Leben:

- Der **Punktestand** in jedem Spiel ist eine Variable.
- Die **Lautstärke** am Fernseher ist eine Variable.
- Dein **Alter** ist eine Variable – jedes Jahr kommt **1** dazu! 🎂

## Kleine Herausforderung 🌟

- **Ballkontakte zählen:** Lege eine zweite Variable **Kontakte** an. Sie soll
  jedes Mal um 1 größer werden, wenn der Spieler den Ball berührt. (Tipp: Das
  passiert im **ersten** Ball-Programm. Und vergiss nicht, sie am Anfang auf 0
  zu setzen!)
- **Anzeigetafel verstecken:** Nimm das Häkchen ☑️ vor **(Tore)** weg. Jetzt
  verrät nur noch der Ball den Spielstand.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Anzeigetafel-Profi“** verdient! Du kannst jetzt
Variablen anlegen, verändern und anzeigen.

## Nächste Lektion

Bis jetzt ist das Tor leer – zu einfach! In
**[Lektion 9](lektion-09-zufall-torwart.md)** stellst du einen **Torwart** vor
das Tor. Und der bewegt sich so, dass niemand weiß, wohin er als Nächstes
gleitet: mit **Zufall**! 🧤🎲
