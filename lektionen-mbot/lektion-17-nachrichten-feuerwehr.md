# Lektion 17 – Feuerwehr-Einsatz: Nachrichten senden 🚒📢

**Zeit:** etwa 50 Minuten

## Was du lernst

Deine Programme sind schon richtig groß geworden. Heute lernst du, wie
**mehrere Programme im Team arbeiten**: Ein Programm schickt eine
**Nachricht**, und andere Programme reagieren darauf.

Damit spielst du **Feuerwehr**: Der Einsatzleiter ruft „**Blaulicht!**“, und
sofort blinkt der mBot blau, während er zum Einsatzort rast. Dort heißt es
„**Löschen!**“ – Sirene an, Wasser marsch! 💦

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Platz auf dem Boden. Wenn du magst: ein „brennendes Haus“ aus einem Karton
  oder Bauklötzen. 🏠🔥

## Die neue Idee: Nachrichten

> 🎲 **Spiel zum Aufwärmen:** Eine Person ist der **Schiedsrichter**. Alle
> anderen bekommen eine Aufgabe: „Wenn ich **Pfiff** rufe, dann **hüpfst du**.“
> „Wenn ich **Pfiff** rufe, dann **klatschst du**.“ Jetzt ruft der
> Schiedsrichter: **„Pfiff!“** – und **alle** machen **gleichzeitig** ihre
> Aufgabe!

So funktionieren Nachrichten in mBlock:

- Ein Programm **ruft** eine Nachricht – wie eine Durchsage über einen
  Lautsprecher: *„Achtung, an alle: Blaulicht!“* 📢
- Jedes Programm, das auf **genau diese** Nachricht wartet, **startet**.
- Programme, die auf eine **andere** Nachricht warten, bleiben ruhig.

In der Kategorie **Ereignisse** findest du drei Blöcke dafür:

| Block | Was er macht |
|-------|--------------|
| **„sende [Nachricht1] an alle“** | ruft die Nachricht – und macht **sofort weiter** |
| **„sende [Nachricht1] an alle und warte“** | ruft die Nachricht – und **wartet**, bis alle, die reagieren, **fertig** sind |
| **„wenn ich [Nachricht1] empfange“** | ein Hut: startet, wenn **seine** Nachricht gerufen wird |

Der Unterschied zwischen den beiden „sende“-Blöcken ist wichtig:

- **„sende … an alle“** ist wie: „Fang du schon mal an, ich mach auch weiter.“
  → Beide arbeiten **gleichzeitig**.
- **„sende … an alle und warte“** ist wie: „Mach du das, ich warte so lange.“
  → Erst wenn der andere fertig ist, geht es weiter.

## Der Einsatz-Plan

```text
EINSATZLEITER (grüne Flagge):
    ruft "Blaulicht"           -> und fährt GLEICHZEITIG los
    fährt zum Feuer
    ruft "Löschen" und WARTET  -> bis das Löschen fertig ist
    ruft "Blaulicht"           -> und fährt GLEICHZEITIG zurück
    hält an

BLAULICHT-Programm (wenn ich "Blaulicht" empfange):
    blinkt 7-mal blau

LÖSCH-Programm (wenn ich "Löschen" empfange):
    Sirene und Wasser spritzen (hin und her wackeln)
```

## Schritt für Schritt

### Teil 1: Das Blaulicht-Programm

1. Kategorie **Ereignisse** → **„wenn ich [Nachricht1] empfange“** in die Mitte.
2. Klicke auf **[Nachricht1]** → wähle **„Neue Nachricht“** → schreib
   **Blaulicht** → **„OK“**.
3. Darunter:
   - **Steuerung** → **„wiederhole (7)“**
   - in die Schleife: **Zeigen** → **„LED [alle] in Farbe [blau] einschalten“**
   - **Steuerung** → **„warte (0.25) Sekunde(n)“**
   - **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau
     (0)“**
   - **Steuerung** → **„warte (0.25) Sekunde(n)“**

> 🧪 **Ausprobieren:** Klicke auf den Hut. Der mBot blinkt blau! 🔵

### Teil 2: Das Lösch-Programm

4. **Ereignisse** → noch ein **„wenn ich [Nachricht1] empfange“** (vielleicht
   steht dort schon **Blaulicht** – das ist egal). Klicke auf das Feld, wähle
   **„Neue Nachricht“** → **Löschen** → **„OK“**.
5. Darunter:
   - **Steuerung** → **„wiederhole (3)“**
   - in die Schleife, abwechselnd Sirene und Wasserstrahl:
     - **Zeigen** → **„Spiele Ton in Frequenz (900) Hz für (0.3) Sek“**
     - **Aktion** → **„nach links drehen mit (50)% Leistung für (0.2) Sek.“**
     - **Zeigen** → **„Spiele Ton in Frequenz (600) Hz für (0.3) Sek“**
     - **Aktion** → **„nach rechts drehen mit (50)% Leistung für (0.2) sek“**

### Teil 3: Der Einsatzleiter

6. **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.
7. **Ereignisse** → **„sende [Blaulicht] an alle“** (wähle **Blaulicht** aus).
8. **Aktion** → **„mit (60)% Leistung für (2) Sekunden vorwärts fahren“**.
9. **Aktion** → **„nach rechts drehen mit (50)% Leistung für (0.5) sek“**.
10. **Aktion** → **„mit (60)% Leistung für (1) Sekunden vorwärts fahren“**.
    Jetzt ist die Feuerwehr am Einsatzort.
11. **Ereignisse** → **„sende [Löschen] an alle und warte“** (wähle **Löschen**).
12. Die Rückfahrt:
    - **Ereignisse** → **„sende [Blaulicht] an alle“**
    - **Aktion** → **„Rückwärts fahren mit (60)% Leistung für (1) Sek“**
    - **Aktion** → **„nach links drehen mit (50)% Leistung für (0.5) Sek.“**
    - **Aktion** → **„Rückwärts fahren mit (60)% Leistung für (2) Sek“**
    - **Aktion** → **„stoppe Bewegung“**

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-17-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  sende [Blaulicht] an alle
  mit (60)% Leistung für (2) Sekunden vorwärts fahren
  nach rechts drehen mit (50)% Leistung für (0.5) sek
  mit (60)% Leistung für (1) Sekunden vorwärts fahren
  sende [Löschen] an alle und warte
  sende [Blaulicht] an alle
  Rückwärts fahren mit (60)% Leistung für (1) Sek
  nach links drehen mit (50)% Leistung für (0.5) Sek.
  Rückwärts fahren mit (60)% Leistung für (2) Sek
  stoppe Bewegung

wenn ich [Blaulicht] empfange
  wiederhole (7)
    LED [alle] in Farbe [blau] einschalten
    warte (0.25) Sekunde(n)
    Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)
    warte (0.25) Sekunde(n)

wenn ich [Löschen] empfange
  wiederhole (3)
    Spiele Ton in Frequenz (900) Hz für (0.3) Sek
    nach links drehen mit (50)% Leistung für (0.2) Sek.
    Spiele Ton in Frequenz (600) Hz für (0.3) Sek
    nach rechts drehen mit (50)% Leistung für (0.2) sek
```

</details>

## Probier es aus!

1. Stell den mBot an seine **Feuerwache** (den Startplatz). Bau das „brennende
   Haus“ ein Stück vor ihm und etwas rechts auf.
2. **Live**-Modus, verbunden. **Grüne Flagge** 🏁!
3. **Tatütata!** Der mBot fährt mit **Blaulicht** los, kommt am Feuer an,
   **löscht** mit Sirene – und fährt mit Blaulicht zurück zur Wache. 🚒

Beobachte ganz genau:

- Während der **Hinfahrt** blinkt es **gleichzeitig**. Das kommt von
  **„sende … an alle“** (ohne Warten).
- Beim **Löschen** wartet der Einsatzleiter brav, bis das Lösch-Programm
  **fertig** ist. Erst dann fährt er zurück. Das kommt von **„sende … an alle
  und warte“**.

### Klappt es nicht? 🔍

- **Es blinkt nicht?** Hast du im „sende“-Block wirklich **Blaulicht**
  ausgewählt – und beim Hut auch? Die Namen müssen **genau gleich** sein.
- **Der mBot fährt schon zurück, während er noch löscht?** Dann hast du
  **„sende [Löschen] an alle“** ohne **„und warte“** erwischt. Tausch den Block
  aus.
- **Die Feuerwache passt nicht zum Haus?** Ändere die Zeiten und Drehungen, bis
  der Weg stimmt. Jede Wohnung ist anders! 😉

## Was ist passiert?

Du hattest **drei** Programme, und alle haben **zusammengearbeitet**:

1. Der **Einsatzleiter** hat **Blaulicht** gerufen. Sofort ist das
   **Blaulicht-Programm** aufgewacht und hat geblinkt – **gleichzeitig** mit der
   Fahrt.
2. Am Feuer hat der Einsatzleiter **Löschen** gerufen **und gewartet**. Das
   **Lösch-Programm** hat seine Arbeit gemacht. Erst als es fertig war, ging
   es weiter.
3. Für die Rückfahrt hat der Einsatzleiter **noch einmal** Blaulicht gerufen.
   Eine Nachricht kann man **so oft** senden, wie man will!

Mit Nachrichten kannst du ein großes Programm in **kleine Team-Mitglieder**
aufteilen. Jedes kümmert sich um **eine** Aufgabe. Genau wie bei einer echten
Feuerwehr: Einer fährt, einer funkt, einer löscht. 🧑‍🚒

## Kleine Herausforderung 🌟

- **Rot-blaues Blaulicht:** Lass die **linke** LED blau und die **rechte** LED
  rot leuchten – und dann umgekehrt. (Im LED-Block **[links]** und **[rechts]**
  auswählen.)
- **Polizei-Einsatz:** Erfinde einen zweiten Einsatz mit der Taste **„p“**: Ein
  Programm ruft die Nachricht **Verfolgung**, und der mBot fährt im Zickzack.
- **Funkspruch:** Bau eine Nachricht **Ankunft**, die der Einsatzleiter am Ende
  ruft. Ein Programm, das darauf wartet, spielt eine kleine Melodie: „Einsatz
  beendet!“ 🎺

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Einsatzleiter“** verdient! Du kannst jetzt mehrere
Programme mit Nachrichten zusammenarbeiten lassen.

## Nächste Lektion

In **[Lektion 18](lektion-18-listen-schatzsuche.md)** bekommt dein mBot
ein **Gedächtnis**: eine **Liste**, in der er sich viele Dinge merken kann. Du
programmierst ihn dann mit den Pfeiltasten – Schritt für Schritt – und er fährt
alles nach! 🧠
