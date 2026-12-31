# Lektion 9 – Der Torwart: Zufall 🧤🎲

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute lernst du den **Zufall** kennen. Mit Zufall kann der Computer eine Zahl
**selbst auswählen** – und vorher weiß niemand, welche es wird. Nicht einmal
du!

Damit baust du einen **Torwart**, der vor dem Tor auf und ab gleitet. Weil er
sich zufällig bewegt, weißt du nie, wo er gleich ist. So wird dein Spiel richtig
spannend! ⚽🧤

## Was du brauchst

- Dein Fußball-Projekt aus **[Lektion 8](lektion-08-variablen-anzeigetafel.md)**
  mit **Spieler**, **Ball**, **Tor** und der Anzeigetafel **Tore**.
- Für das Aufwärm-Spiel: einen **Würfel**.

## Die neue Idee: Zufall

> 🎲 **Spiel zum Aufwärmen:** Stell dich wie ein Torwart hin. Würfle, bevor du
> dich bewegst:
>
> - **1 oder 2** → spring nach **links**
> - **3 oder 4** → bleib in der **Mitte**
> - **5 oder 6** → spring nach **rechts**
>
> Jemand anderes versucht vorher zu raten, wohin du springst. Klappt das? Fast
> nie! Denn nicht du entscheidest, sondern der **Würfel**.

Der Computer hat auch einen Würfel. Er steckt im Block
**„zufällige Zahl zwischen (1) und (10)“** aus der Kategorie **Operatoren**.
Dieser Würfel kann aber noch mehr als ein echter: Du bestimmst selbst, welche
Zahlen er würfeln darf. Zwischen **1 und 6**? Zwischen **1 und 100**? Sogar
zwischen **-70 und 70**!

Der Block ist **rund**. Das heißt: Du kannst ihn überall dort hineinstecken, wo
sonst eine Zahl steht.

> 🧪 **Forscher-Aufgabe:** Ziehe **„zufällige Zahl zwischen (1) und (10)“** in
> die Mitte und **klicke darauf**. Eine kleine Blase zeigt dir die gewürfelte
> Zahl. Klicke noch ein paarmal. Kommt immer dieselbe Zahl?

## Schritt für Schritt

### Teil 1: Der Torwart betritt das Feld

1. Klicke im Bereich **Figuren** auf **Hinzufügen** ➕. Tippe in der
   **Figurenbibliothek** **goal** ins Suchfeld. Dann findest du den **Goalie**
   – das ist Englisch und heißt **Torwart**. Du kannst aber auch ein Tier oder
   einen Menschen nehmen. Klicke deine Figur an und dann auf **OK**.
2. Nenne die neue Figur **Torwart**.

### Teil 2: Das Programm des Torwarts

3. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.
4. Kategorie **Aussehen** → **„setze Größe auf (50) %“** darunter. (Ist dein
   Torwart dann immer noch riesig, nimm eine kleinere Zahl.)
5. Kategorie **Bewegung** → **„gehe zu x: (170) y: (0)“** darunter. So steht der
   Torwart vor dem Tor.
6. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.
7. Kategorie **Bewegung** → **„gleite in (1) Sekunden nach x: (170) y: (0)“** in
   die Schleife. „Gleiten“ heißt: Die Figur rutscht langsam an den neuen Platz,
   statt dorthin zu springen.
8. Jetzt der Zufall: Kategorie **Operatoren** → Ziehe
   **„zufällige Zahl zwischen (1) und (10)“** genau auf die **0** bei **y** im
   Gleiten-Block. Lass los, wenn das Feld aufleuchtet.
9. Schreib in den Zufallsblock **-70** und **70**.

Der Torwart bleibt also immer bei **x: 170** (vor dem Tor). Nur **y** – wie weit
oben oder unten – wird jedes Mal neu gewürfelt.

### Teil 3: Der Ball prallt am Torwart ab

Klicke auf den **Ball**. Er bekommt ein **drittes** Programm.

10. Ein neuer **„wenn [grüne Flagge] geklickt wird“** an eine freie Stelle.
11. Darunter **„wiederhole fortlaufend“**, darin **„wenn < >, dann“** mit
    **„berührt [Torwart]?“**.
12. In die Öffnung von „dann“ kommt ein Abpraller – genau wie beim Dribbeln,
    nur vom **Torwart** weg und ein Stück weiter:
    - **„zeige auf [Torwart]“**
    - **„drehe ↻ um (180) Grad“**
    - **„gehe (60) Schritte“**
    - **„pralle vom Rand ab“**

> 💡 **Tipp zum Abkürzen:** Mach einen **Rechtsklick** auf den Block „zeige auf
> [Spieler]“ im ersten Ball-Programm und wähle **Duplizieren**. Jetzt hängen
> alle Blöcke darunter an deiner Maus. Leg sie in das neue „dann“, ändere
> **Spieler** in **Torwart** und **30** in **60**.

## Dein fertiges Programm

**Spieler** und **Tor** bleiben wie in Lektion 7.

Figur **Torwart**:

![Das Programm vom Torwart als mBlock-Blöcke](bilder/lektion-09-torwart.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  setze Größe auf (50) %
  gehe zu x: (170) y: (0)
  wiederhole fortlaufend
    gleite in (1) Sekunden nach x: (170) y: (zufällige Zahl zwischen (-70) und (70))
```

</details>

Figur **Ball** – die ersten zwei Programme bleiben wie in Lektion 8. Dazu kommt:

![Das dritte Programm vom Ball als mBlock-Blöcke](bilder/lektion-09-ball.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn <berührt [Torwart]?>, dann
      zeige auf [Torwart]
      drehe ↻ um (180) Grad
      gehe (60) Schritte
      pralle vom Rand ab
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Der Torwart gleitet im Tor auf und ab –
jedes Mal an einen anderen Platz. Dribble aufs Tor! Erwischt der Torwart den
Ball, prallt der Ball zurück. Findest du eine Lücke, gibt es ein **Tor!** 🎉

Spiel ein paar Runden. Merkst du, dass du nie genau weißt, wohin der Torwart
als Nächstes gleitet?

### Klappt es nicht? 🔍

- **Der Torwart bewegt sich nicht?** Liegt der Zufallsblock wirklich **im**
  Gleiten-Block bei **y**? Und hast du **-70** und **70** eingetragen, nicht
  zweimal dieselbe Zahl?
- **Der Torwart gleitet aus dem Tor heraus?** Schau, ob im Gleiten-Block bei
  **x** die **170** steht.
- **Der Ball hüpft durch den Torwart durch?** Steht im dritten Ball-Programm
  wirklich **„berührt [Torwart]?“**?
- **Es zählt ein Tor, obwohl der Torwart den Ball berührt?** Dann stehen
  Torwart und Tor zu nah beieinander. Schreib beim Torwart in **beide** Blöcke
  **150** statt 170 bei x, oder mach das Tor kleiner (**„setze Größe auf (50)
  %“** beim Tor).
- **Viel zu schwer?** Mach den Torwart kleiner oder schreib **(2)** Sekunden
  statt **(1)** – dann gleitet er langsamer.

## Was ist passiert?

Jedes Mal, wenn die Schleife eine neue Runde dreht, „würfelt“ der
Zufallsblock eine neue Zahl zwischen -70 und 70. Diese Zahl wird das neue **y**
für den Torwart. Mal ist es 52, mal -13, mal 0 …

Der Computer hat dem Torwart also keinen festen Weg vorgegeben. Darum kann ihn
niemand vorhersagen. Genau so machen das echte Spiele: Gegner, die sich immer
gleich bewegen, wären schnell langweilig!

## Kleine Herausforderung 🌟

- **Launischer Torwart:** Ersetze auch die **(1)** Sekunden im Gleiten-Block
  durch einen Zufallsblock, zum Beispiel **zwischen (0.5) und (2)**. Jetzt ist
  der Torwart mal schnell und mal langsam!
- **Zufalls-Anstoß:** Lass den Ball nach einem Tor nicht immer in die Mitte,
  sondern an ein zufälliges **y** springen.
- **Torwart-Spruch:** Lass den Ball **„Gehalten!“** sagen, wenn er vom Torwart
  abprallt. (Tipp: **„gebe (Hallo!) für (2) Sekunden aus“** aus **Aussehen**.
  Probiere aus, ob es besser **vor** oder **nach** dem Abpraller passt!)

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Glücksfee“** verdient! Du kannst jetzt den Computer
würfeln lassen.

## Nächste Lektion

Wenn ein Tor fällt, sagt bis jetzt nur der Ball etwas. In
**[Lektion 10](lektion-10-nachrichten-torjubel.md)** lernst du, wie Figuren sich
gegenseitig **Nachrichten** schicken. Dann jubelt das ganze Spiel – und dein
Fußballspiel ist fertig! 🏆
