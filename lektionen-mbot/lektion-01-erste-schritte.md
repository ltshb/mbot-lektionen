# Lektion 1 – Erste Schritte: Licht und Ton 💡🎵

**Zeit:** etwa 30 Minuten

## Was du lernst

Heute lernst du die allerwichtigste Idee beim Programmieren:
Ein Programm ist eine **Liste von Befehlen**, die der Roboter **nacheinander**
abarbeitet – einen nach dem anderen, von oben nach unten.

Außerdem lernst du das **Start-Ereignis** kennen: den Block, der sagt
*„Hier fängt das Programm an.“*

## Was du brauchst

- Deinen mBot, verbunden mit dem Computer (siehe **[Vorbereitung](00-vorbereitung.md)**).
- mBlock auf Deutsch, mit dem Gerät „mBot“.

## Die neue Idee: Befehle nacheinander

Stell dir vor, du erklärst einem kleinen Kind, wie man ein Butterbrot macht:

1. Nimm das Brot.
2. Streiche Butter darauf.
3. Leg es auf den Teller.

Die **Reihenfolge** ist wichtig! Butter zuerst, dann auf den Teller – nicht
andersherum. Genau so ist es bei einem Roboter: Er macht die Befehle in der
Reihenfolge, in der du sie **untereinander** steckst.

> 🎲 **Spiel zum Aufwärmen:** Sag einem Freund oder einer Freundin ganz genaue
> Befehle: „Steh auf. Geh zwei Schritte. Dreh dich um. Klatsch in die Hände.“
> Er oder sie darf **nur genau das** tun, was du sagst. Merkst du, wie genau man
> sein muss? Ein Roboter ist genauso – er macht nur, was du ihm sagst.

## So liest du die Blöcke in diesen Lektionen

In den Lektionen schreiben wir die Blöcke mit Klammern auf:

| So steht es hier | Das bedeutet im Block |
|------------------|------------------------|
| `( )` oder `(1)` | ein **weißes Feld**, in das du eine Zahl schreibst |
| `[ ]` oder `[alle]` | ein **Feld zum Auswählen** – du klickst darauf und wählst aus einer Liste |
| `< >` | eine **sechseckige Lücke**, in die eine Frage hineinkommt (das kommt erst später) |

Die Blöcke für den mBot haben vorne ein **kleines Bildchen vom mBot**. So
erkennst du sie sofort.

Dein **fertiges Programm** siehst du immer auch als **Bild** mit bunten Blöcken.
Vergleiche es mit deinem Programm in mBlock. Ist ein Bild zu klein? Dann klicke
darauf. Unter dem Bild kannst du **„Das Programm als Text“** aufklappen.

## Schritt für Schritt

Wir bauen ein Programm, bei dem der mBot **rot leuchtet**, kurz **wartet**,
dann **grün leuchtet** und dazu einen **Ton** spielt.

1. Klicke links auf die Kategorie **Ereignisse** (die gelben Blöcke). Ziehe den
   Block **„wenn mBot (mCore) startet“** in die große Fläche in der Mitte. Er
   sieht aus wie ein **Hut** mit runder Oberseite. Unter diesem Hut hängt unser
   Programm.

2. Klicke auf die Kategorie **Zeigen**. Ziehe den Block
   **„LED [alle] in Farbe [ ] einschalten“** direkt **unter** den Hut. Lass los,
   wenn du einen grauen Schatten siehst – dann **rastet er ein** (es macht leise
   „klick“). Klicke auf das kleine **Farbfeld** im Block und wähle **Rot**.

3. Klicke auf die Kategorie **Steuerung**. Ziehe **„warte (1) Sekunde(n)“**
   darunter. In dem Feld steht schon eine **1** – das passt.

4. Gehe wieder zu **Zeigen**. Ziehe noch einmal
   **„LED [alle] in Farbe [ ] einschalten“** darunter und wähle diesmal **Grün**.

5. Bleibe bei **Zeigen**. Ziehe den Block
   **„spiele Note [C4] für (0.25) Schläge“** darunter. Schreibe bei den Schlägen
   **0.5** hinein (das ist ein halber Schlag – also ein kurzer Ton).

> 💡 **Achtung, Komma!** Am Computer schreibt man Kommazahlen mit einem
> **Punkt**: also **0.5** statt 0,5.

## Dein fertiges Programm

So sieht dein zusammengestecktes Programm aus:

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-01-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  LED [alle] in Farbe [rot] einschalten
  warte (1) Sekunde(n)
  LED [alle] in Farbe [grün] einschalten
  spiele Note [C4] für (0.5) Schläge
```

</details>

## Probier es aus!

Achte darauf, dass links im Geräte-Bereich **Live** eingestellt ist und
dein mBot **verbunden** ist. Klicke jetzt mit der Maus **auf den Hut-Block**
**„wenn mBot (mCore) startet“**. Ein Klick auf ein Programm startet es.

Dein mBot leuchtet zuerst **rot**, dann nach einer Sekunde **grün** und macht
**„Piep“**. Geschafft – dein erstes Roboter-Programm! 🎉

### Klappt es nicht? 🔍

- **Nichts passiert?** Hat mBlock „Gerät verbunden“ gemeldet? Ist der mBot eingeschaltet?
  Schau noch mal in die [Vorbereitung](00-vorbereitung.md).
- **Nur ein Teil passiert?** Dann ist ein Block nicht eingerastet. Zieh alle
  Blöcke noch einmal dicht unter den Hut, bis sie zusammenkleben.
- **Kein Ton?** Prüfe, ob du die Schläge richtig eingetippt hast: **0.5** mit Punkt.

## Was ist passiert?

Der Roboter hat deine Befehle **von oben nach unten** abgearbeitet:
erst rot, dann warten, dann grün, dann Ton. Genau wie beim Butterbrot war die
**Reihenfolge** entscheidend.

Der Hut-Block **„wenn mBot (mCore) startet“** heißt **Ereignis**. Ein Ereignis
ist ein Signal: *„Jetzt geht's los!“* Alles, was darunter hängt, gehört zu
diesem Programm.

Warum brauchen wir den Warte-Block? Probier es aus und nimm ihn heraus. Das
geht so:

1. Zieh den **grünen LED-Block** ein Stück nach unten weg. Der Ton-Block kommt
   mit, denn ein Block nimmt immer alles mit, was **unter** ihm hängt.
2. Zieh jetzt den **Warte-Block** weg und lass ihn an einer freien Stelle
   liegen.
3. Steck den grünen LED-Block (mit dem Ton) wieder unter den roten.

Klicke auf den Hut. Jetzt geht es so schnell von Rot zu Grün, dass du das Rot
gar nicht siehst! Roboter sind **blitzschnell** – ohne Warten merkst du gar
nicht, was sie tun. Steck den Warte-Block danach wieder an seinen Platz.

## Kleine Herausforderung 🌟

- Mach das Programm zu einer **Ampel**:
  Rot → warten → Gelb → warten → Grün. Füge dafür einfach mehr Farb-Blöcke und
  Warte-Blöcke hinzu.
- Spiele eine kleine **Melodie**: Hänge mehrere
  **„spiele Note [ ] für ( ) Schläge“** untereinander und wähle verschiedene
  Noten aus (zum Beispiel **C4, D4, E4, F4, G4**).
- In der Kategorie **Zeigen** gibt es auch den Block
  **„LED [alle] in Farbe [ ] für (1) Sekunden einschalten“**. Er leuchtet nur
  eine Weile und geht dann **von selbst wieder aus**. Probier ihn aus!
- Klicke im LED-Block auf **[alle]**. Dort kannst du auch **links** oder
  **rechts** auswählen. Kannst du die linke LED rot und die rechte LED blau
  leuchten lassen?

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Befehls-Geber“** verdient! Du weißt jetzt: Ein
Programm ist eine Reihe von Befehlen, und die Reihenfolge ist wichtig.

## Nächste Lektion

In **[Lektion 2](lektion-02-der-mbot-faehrt.md)** bringen wir den mBot dazu,
sich zu **bewegen** – er fährt los!
