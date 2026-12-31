# Lektion 2 – Die Figur bewegt sich 🐼➡️

**Zeit:** etwa 40 Minuten

## Was du lernst

Heute lernst du, deine Figur zu **bewegen**: vorwärts gehen, sich **drehen**
und an eine bestimmte Stelle springen. Die Zahlen in den Blöcken (die
**Parameter**) bestimmen, **wie weit** und **wie stark**.

## Was du brauchst

- mBlock auf Deutsch (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Den **Panda** als Figur.

## Die neue Idee: Bewegung mit Zahlen

Stell dir vor, du spielst „Schatzsuche“ und sagst einem Freund:
*„Geh 10 Schritte geradeaus, dreh dich nach rechts, geh 5 Schritte.“*

Die **Zahlen** sind wichtig: 10 Schritte sind weiter als 2 Schritte. Auch bei
der Drehung: **90 Grad** ist eine Vierteldrehung (wie eine Ecke im Zimmer),
**180 Grad** ist eine halbe Drehung, also einmal umdrehen.

> 🎲 **Spiel zum Aufwärmen:** Spiel selbst Figur! Ein Freund sagt: „Geh
> **3** Schritte. Dreh dich **eine Vierteldrehung** nach rechts.“ Und das
> viermal. Kommst du wieder genau am Start an?

## Schritt für Schritt

Wir lassen den Panda ein **Viereck** laufen.

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** in die große
   Fläche ziehen.

2. Kategorie **Bewegung** → **„gehe zu x: (0) y: (0)“** darunter. Schreibe
   **-100** und **-50**. So startet der Panda immer an derselben Stelle.

3. Kategorie **Bewegung** → **„zeige in Richtung (90)“** darunter. Die
   **90** passt schon (der Panda schaut nach rechts).

4. Kategorie **Bewegung** → **„gehe (10) Schritte“** darunter. Schreibe
   **100**.

5. Kategorie **Bewegung** → **„drehe ↻ um (15) Grad“** darunter.
   Schreibe **90**. (Statt ↻ siehst du im Block einen kleinen **Pfeil, der im
   Uhrzeigersinn** – also nach rechts – herumzeigt. Es gibt einen zweiten
   „drehe“-Block mit dem Pfeil nach links ↺. Nimm den nach **rechts**.)

6. Kategorie **Steuerung** → Steck **„warte (1) Sekunde(n)“** zwischen „gehe“
   und „drehe“ und schreibe **0.5** hinein. So kannst du gut zuschauen.

   > 💡 **Achtung, Komma!** Am Computer schreibt man Kommazahlen mit einem
   > **Punkt**: also **0.5** statt 0,5.

7. Jetzt hast du **eine Seite und eine Ecke**. Ein Viereck hat aber vier.
   Klicke mit der **rechten Maustaste** auf **„gehe (100) Schritte“** und wähle
   **„Duplizieren“**. Jetzt klebt eine Kopie an deiner Maus – der Block **und
   alles darunter**. Steck sie unten an. Mach das so lange, bis du **viermal**
   „gehen, warten, drehen“ hast.

   > 💡 **Zu viele Blöcke erwischt?** Kein Problem: Zieh die überzähligen
   > Blöcke einfach zurück zu den Blöcken in der Mitte. Dort lässt du sie los –
   > dann sind sie gelöscht.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-02-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gehe zu x: (-100) y: (-50)
  zeige in Richtung (90)
  gehe (100) Schritte
  warte (0.5) Sekunde(n)
  drehe ↻ um (90) Grad
  gehe (100) Schritte
  warte (0.5) Sekunde(n)
  drehe ↻ um (90) Grad
  gehe (100) Schritte
  warte (0.5) Sekunde(n)
  drehe ↻ um (90) Grad
  gehe (100) Schritte
  warte (0.5) Sekunde(n)
  drehe ↻ um (90) Grad
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁. Der Panda springt nach links unten und
läuft ein **Viereck**. Prima! 🎉

### Klappt es nicht? 🔍

- **Das Viereck ist schief oder bleibt offen?** Prüfe, ob du überall **90** und
  überall **100** eingetragen hast.
- **Der Panda läuft andersherum?** Dann hast du den „drehe“-Block mit dem Pfeil
  nach **links** ↺ erwischt. Das ist nicht schlimm – es wird trotzdem ein
  Viereck, nur in die andere Richtung.
- **Alles geht so schnell, dass du nichts siehst?** Steht in jedem
  Warte-Block **0.5** – mit Punkt?

## Was ist passiert?

Die Figur hat jeden Befehl der Reihe nach ausgeführt. Die **Zahlen** haben
bestimmt, wie weit sie geht und wie stark sie sich dreht. Vier Mal
Vierteldrehung (4 × 90 Grad) ergibt eine ganze Drehung – darum kommt der
Panda wieder am Anfang an.

## Kleine Herausforderung 🌟

- Lass den Panda ein **Dreieck** laufen. Tipp: Die Drehung ist dann nicht 90
  Grad, sondern **120** Grad, und du brauchst nur 3 Seiten.
- Lass ihn beim Laufen etwas **sagen**. (Tipp: **„gebe (Hallo!) für (2)
  Sekunden aus“** aus **Aussehen**.)

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Wegweiser“** verdient! Du weißt jetzt, wie du eine
Figur mit Zahlen gehen und drehen lässt.

## Nächste Lektion

Dein Viereck war ganz schön lang, oder? In **[Lektion 3](lektion-03-wiederholungen.md)**
lernst du einen Trick, mit dem das Programm **viel kürzer** wird: die
**Schleife**.
