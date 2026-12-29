# Lektion 2 – Der mBot fährt 🚗

**Zeit:** etwa 45 Minuten

## Was du lernst

Heute bringst du deinen mBot dazu, sich zu **bewegen**: vorwärts fahren,
rückwärts fahren, drehen und anhalten. Dabei lernst du eine wichtige Sache
kennen: Manche Blöcke haben **Felder zum Einstellen** – zum Beispiel **wie
schnell** und **wie lange** der mBot fährt.

## Was du brauchst

- Deinen mBot, verbunden mit dem Computer (siehe **[Vorbereitung](00-vorbereitung.md)**).
- **Platz auf dem Boden!** Am besten der Fußboden, wo der mBot ein Stück fahren
  kann.

> ⚠️ **Achtung:** Lass den mBot nicht von der Tischkante fallen. Auf dem Boden
> ist es am sichersten. Und pass auf, dass das USB-Kabel lang genug ist – im
> Live-Modus hängt der mBot am Kabel wie ein Hund an der Leine.

## Die neue Idee: Blöcke mit Einstellungen

In Lektion 1 haben die Befehle einfach nur *etwas gemacht*. Fahr-Blöcke sind
schlauer: Du kannst ihnen sagen,

- **wie stark** die Motoren arbeiten sollen – das heißt **Leistung**, in Prozent
  von 0 bis 100. Viel Leistung = schnell, wenig Leistung = langsam.
- **wie lange** sie fahren sollen – in **Sekunden**.

Denk an ein Rennauto: Du kannst nicht nur „Fahr!“ sagen, sondern auch
„Fahr **halb so schnell** und das **2 Sekunden lang**“. Genau diese Zahlen
stellst du in den Feldern der Blöcke ein.

> 🎲 **Spiel zum Aufwärmen:** Spiel selbst Roboter! Ein Freund sagt: „Geh mit
> **halber** Kraft **3 Sekunden** vorwärts.“ Dann: „Geh mit **voller** Kraft
> **1 Sekunde**.“ Wie weit kommst du jeweils?

## Die Fahr-Blöcke kennenlernen

Klicke auf die Kategorie **Aktion**. Dort findest du unter anderem:

| Block | Was der mBot macht |
|-------|--------------------|
| **„mit (50)% Leistung für (1) Sekunden vorwärts fahren“** | fährt geradeaus nach vorn |
| **„Rückwärts fahren mit (50)% Leistung für (1) Sek“** | fährt nach hinten |
| **„nach links drehen mit (50)% Leistung für (1) Sek.“** | dreht sich auf der Stelle nach links |
| **„nach rechts drehen mit (50)% Leistung für (1) sek“** | dreht sich auf der Stelle nach rechts |
| **„stoppe Bewegung“** | hält sofort an |

> 🧪 **Forscher-Aufgabe:** Klicke einfach einmal **direkt auf** den Block
> **„mit (50)% Leistung für (1) Sekunden vorwärts fahren“**, ohne ihn
> irgendwo anzustecken. Der mBot fährt eine Sekunde! So kannst du jeden Block
> einzeln ausprobieren.

## Schritt für Schritt

Wir lassen den mBot ein **Viereck** abfahren: immer ein Stück geradeaus, dann
eine Vierteldrehung, und das viermal.

1. Kategorie **Ereignisse** → Ziehe **„wenn mBot (mCore) startet“** in die Mitte.

2. Kategorie **Aktion** → Ziehe
   **„mit (50)% Leistung für (1) Sekunden vorwärts fahren“** darunter.
   Die Leistung **50** und die Zeit **1** sind schon richtig.

3. Kategorie **Aktion** → Ziehe
   **„nach rechts drehen mit (50)% Leistung für (1) sek“** darunter.
   Ändere die Zeit auf **0.5** Sekunden.
   (Mit etwa 0.5 Sekunden dreht sich der mBot ungefähr um eine
   **Vierteldrehung** – so wie die Ecke eines Vierecks. Vielleicht musst du die
   Zahl später ein bisschen anpassen.)

4. Jetzt haben wir **eine Seite und eine Ecke**. Ein Viereck hat aber vier
   Seiten. Klicke mit der **rechten Maustaste** auf den Fahr-Block und wähle
   **„Duplizieren“**. Jetzt klebt eine Kopie an deiner Maus – der Fahr-Block
   **und alles darunter**, also „fahren + drehen“. Steck sie unten an. Mach das
   so lange, bis du **viermal** „fahren + drehen“ hast.

   > 💡 **Zu viele Blöcke erwischt?** Kein Problem: Zieh die überzähligen
   > Blöcke einfach zurück nach **links** in die Block-Liste. Dort lässt du sie
   > los – dann sind sie gelöscht.

5. Zum Schluss soll der mBot ganz sicher anhalten. Kategorie **Aktion** →
   Ziehe **„stoppe Bewegung“** ganz unten an.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-02-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  mit (50)% Leistung für (1) Sekunden vorwärts fahren
  nach rechts drehen mit (50)% Leistung für (0.5) sek
  mit (50)% Leistung für (1) Sekunden vorwärts fahren
  nach rechts drehen mit (50)% Leistung für (0.5) sek
  mit (50)% Leistung für (1) Sekunden vorwärts fahren
  nach rechts drehen mit (50)% Leistung für (0.5) sek
  mit (50)% Leistung für (1) Sekunden vorwärts fahren
  nach rechts drehen mit (50)% Leistung für (0.5) sek
  stoppe Bewegung
```

</details>

## Probier es aus!

Stell den mBot auf den Boden, sorge für **Live**-Modus und dass er
**verbunden** ist. Klicke auf **„wenn mBot (mCore) startet“**.

Dein mBot fährt jetzt ein Viereck ab und bleibt am Ende stehen! 🟦

### Klappt es nicht? 🔍

- **Der mBot dreht sich zu viel oder zu wenig?** Das ist normal! Jeder mBot ist
  ein bisschen anders, und auf Teppich dreht er sich anders als auf Fliesen.
  Ändere die **0.5** in **0.4** oder **0.6**, bis die Ecken schön werden.
- **Der mBot fährt rückwärts statt vorwärts?** Dann sind vielleicht die beiden
  Motor-Stecker vertauscht. Schalte den mBot **aus**. Auf der Platine stecken
  zwei Motor-Kabel in den Buchsen **M1** und **M2**. Zieh beide vorsichtig
  heraus und steck sie **andersherum** wieder ein: das Kabel von M1 in M2 und
  das von M2 in M1. Schalte den mBot wieder an und probiere es noch einmal.
- **Die Räder drehen sich in der Luft?** Der mBot muss auf dem Boden stehen. 😉

## Was ist passiert?

Der mBot hat vier Mal das Gleiche gemacht: ein Stück fahren, dann drehen. Vier
Seiten, vier Ecken – fertig ist das Viereck. Die **Zahlen** in den Blöcken haben
bestimmt, wie weit er fährt und wie weit er sich dreht.

Ist dein Viereck krumm geworden? Kein Problem! Genau so arbeiten echte
Programmierer: **ausprobieren, anschauen, verbessern**. Das nennt man
**testen**.

## Kleine Herausforderung 🌟

- Lass den mBot statt eines Vierecks ein **Dreieck** fahren (Tipp: ein Dreieck
  hat nur **drei** Ecken, und die Drehung muss dann etwas größer sein).
- Baue einen **Rückweg**: Lass ihn nach dem Viereck mit
  **„Rückwärts fahren mit (50)% Leistung für (1) Sek“** ein Stück zurückfahren.
- Probiere **„nach links drehen …“** statt nach rechts. Fährt er das Viereck
  jetzt andersherum?
- Wie schnell ist **100 %**? Und wie langsam ist **20 %**? Probier es aus! Was
  passiert bei ganz wenig Leistung, zum Beispiel **10 %**? (Manchmal ist das zu
  schwach, und die Räder brummen nur.)

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Fahrlehrer“** verdient! Du weißt jetzt, wie du den
mBot fahren, drehen und anhalten lässt.

## Nächste Lektion

Ist dir aufgefallen, wie oft wir die **gleichen** Blöcke kopiert haben? Das war
ganz schön viel Arbeit! In **[Lektion 3](lektion-03-wiederholungen.md)** lernst
du einen Trick, mit dem der Roboter Dinge **von allein wiederholt** – mit nur
einem einzigen Block.
