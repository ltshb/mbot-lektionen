# Lektion 1 – Erste Schritte: Sprechen und Klingen 💬🎵

**Zeit:** etwa 30 Minuten

## Was du lernst

Heute lernst du die allerwichtigste Idee beim Programmieren:
Ein Programm ist eine **Liste von Befehlen**, die die Figur **nacheinander**
abarbeitet – einen nach dem anderen, von oben nach unten.

Außerdem lernst du das **Start-Ereignis** kennen: den Block, der sagt
*„Hier fängt das Programm an.“*

## Was du brauchst

- mBlock im Browser, auf Deutsch (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Den **Panda** als Figur: Reiter **„Figuren“** und der Panda sind ausgewählt.

## Die neue Idee: Befehle nacheinander

Stell dir vor, du erklärst einem kleinen Kind, wie man ein Butterbrot macht:

1. Nimm das Brot.
2. Streiche Butter darauf.
3. Leg es auf den Teller.

Die **Reihenfolge** ist wichtig! Butter zuerst, dann auf den Teller – nicht
andersherum. Genau so ist es bei deiner Figur: Sie macht die Befehle in der
Reihenfolge, in der du sie **untereinander** steckst.

> 🎲 **Spiel zum Aufwärmen:** Sag einem Freund oder einer Freundin ganz genaue
> Befehle: „Steh auf. Geh zwei Schritte. Dreh dich um. Klatsch in die Hände.“
> Er oder sie darf **nur genau das** tun, was du sagst. Merkst du, wie genau man
> sein muss? Eine Figur im Computer ist genauso – sie macht nur, was du ihr
> sagst.

## So liest du die Blöcke in diesen Lektionen

In den Lektionen schreiben wir die Blöcke mit Klammern auf:

| So steht es hier | Das bedeutet im Block |
|------------------|------------------------|
| `( )` oder `(1)` | ein **weißes Feld**, in das du eine Zahl oder ein Wort schreibst |
| `[ ]` oder `[meow]` | ein **Feld zum Auswählen** – du klickst darauf und wählst aus einer Liste |
| `< >` | eine **sechseckige Lücke**, in die eine Frage hineinkommt (das kommt erst später) |

Dein **fertiges Programm** siehst du immer auch als **Bild** mit bunten Blöcken.
Vergleiche es mit deinem Programm in mBlock. Ist ein Bild zu klein? Dann klicke
darauf. Unter dem Bild kannst du **„Das Programm als Text“** aufklappen.

## Schritt für Schritt

Wir bauen ein Programm, bei dem der Panda **Hallo sagt**, kurz **wartet**,
dann etwas anderes sagt und dazu einen **Klang** abspielt.

1. Klicke auf die Kategorie **Ereignisse**. Ziehe den Block
   **„wenn [grüne Flagge] geklickt wird“** in die große Fläche rechts. Das ist
   der Hut, unter dem unser Programm hängt.

2. Klicke auf die Kategorie **Aussehen**. Ziehe den Block
   **„gebe (Hallo!) für (2) Sekunden aus“** direkt **unter** den Start-Block,
   sodass er einrastet. Schreibe **Hallo! Ich bin der Panda.** in das erste Feld.
   Die **2** im zweiten Feld passt schon. (Mit diesem Block **sagt** die Figur
   etwas in einer **Sprechblase** – wie in einem Comic. 💬)

3. Klicke auf die Kategorie **Steuerung**. Ziehe **„warte (1) Sekunde(n)“**
   darunter. Die **1** im Feld passt.

4. Gehe wieder zu **Aussehen**. Ziehe noch einmal
   **„gebe (Hallo!) für (2) Sekunden aus“** darunter. Schreibe
   **Ich kann sogar miauen!** hinein.

5. Klicke auf die Kategorie **Klang**. Ziehe den Block **„spiele [meow] ganz“**
   darunter. **meow** ist der Klang des Pandas („meow“ ist Englisch und heißt
   „Miau“). Lass ihn so.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-01-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  gebe (Hallo! Ich bin der Panda.) für (2) Sekunden aus
  warte (1) Sekunde(n)
  gebe (Ich kann sogar miauen!) für (2) Sekunden aus
  spiele [meow] ganz
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁 unter der Bühne.

Der Panda sagt zuerst „Hallo!“, wartet, sagt „Ich kann sogar miauen!“ und
miaut wirklich. (Mach den Ton am Computer an!) Geschafft – dein erstes
Programm! 🎉

### Klappt es nicht? 🔍

- **Du findest die Kategorien Aussehen und Klang nicht?** Dann ist noch der
  Reiter **„Geräte“** ausgewählt. Klicke unter der Bühne auf **„Figuren“** und
  dann auf den Panda (siehe
  [Vorbereitung](00-vorbereitung.md#schritt-4-die-figur-auswählen)).
- **Nur ein Teil passiert?** Dann ist ein Block nicht eingerastet. Zieh alle
  Blöcke noch einmal dicht unter den Hut, bis sie zusammenkleben.
- **Kein Ton?** Ist der Ton am Computer an? Steht im Klang-Block **meow**?

## Was ist passiert?

Die Figur hat deine Befehle **von oben nach unten** abgearbeitet. Genau wie
beim Butterbrot war die **Reihenfolge** entscheidend. Der Block „wenn [grüne
Flagge] geklickt wird“ war das Signal: *„Jetzt geht's los!“*

## Kleine Herausforderung 🌟

Baue ein kleines **Gespräch**: Der Panda sagt etwas, wartet, sagt etwas
anderes, wartet wieder … Denk dir eine kurze Geschichte aus!

Und trau dich: Ändere die Wörter und die Zahlen und schau, was passiert.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Befehls-Geber“** verdient! Du weißt jetzt: Ein
Programm ist eine Reihe von Befehlen, und die Reihenfolge ist wichtig.

## Nächste Lektion

In **[Lektion 2](lektion-02-die-figur-bewegt-sich.md)** bringen wir die Figur
dazu, sich zu **bewegen** – sie läuft über die Bühne!
