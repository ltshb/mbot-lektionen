# Lektion 15 – Die Tanzschule: eigene Blöcke erfinden 💃🕺

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute wirst du zum **Block-Erfinder**! Du lernst, wie du **eigene Blöcke**
baust. Ein eigener Block ist wie ein **Zauberwort**: Ein einziger Block steht
für **viele** Befehle.

Damit eröffnest du eine **Tanzschule** für deinen mBot: Du bringst ihm
Tanzschritte mit Namen bei – **Hüftschwung**, **Pirouette**, **Hin und her** –
und dann tanzt er eine ganze Choreografie. 🎶

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Platz auf dem Boden – die Tanzfläche! 🪩
- Wenn du magst: Musik zum Mittanzen.

## Die neue Idee: ein Name für viele Befehle

> 🎲 **Spiel zum Aufwärmen:** Erfinde einen eigenen Tanzschritt und gib ihm
> einen Namen, zum Beispiel **„Der Flamingo“**: auf einem Bein stehen, Arme
> hoch, einmal drehen. Bring ihn jemandem bei. Ab jetzt reicht es, wenn du rufst:
> **„Flamingo!“** – und alle wissen, was zu tun ist. 🦩

Genau so funktionieren **eigene Blöcke**:

1. **Einmal beibringen:** Du sagst dem mBot, **was** zu einem Tanzschritt
   gehört. Das nennt man **definieren**.
2. **Immer wieder benutzen:** Danach reicht **ein** Block mit dem Namen, und der
   mBot macht alles, was dazugehört.

Das hat drei Vorteile:

- Dein Hauptprogramm wird **kurz** und **leicht zu lesen** – wie eine Liste von
  Tanzschritten.
- Du musst nichts doppelt bauen.
- Willst du einen Schritt verbessern, änderst du ihn nur **an einer Stelle** –
  und überall, wo er benutzt wird, ist er sofort besser.

Echte Programmierer nennen eigene Blöcke **Funktionen**. Sie benutzen sie
ständig!

## Schritt für Schritt

### Tanzschritt 1: der Hüftschwung

1. Klicke auf die Kategorie **Meine Blöcke**.
2. Klicke auf den Knopf **„Neuer Block“**. Ein Fenster geht auf. In der Mitte
   siehst du einen rosa Block, auf dem **„Block-Name“** steht.
3. Klick in den rosa Block und schreib **Hüftschwung**.
4. Klicke auf **„OK“**.

Zwei Dinge sind passiert:

- In der Mitte ist ein neuer rosa Hut aufgetaucht: **„definiere Hüftschwung“**.
  Darunter kommt alles, was zum Hüftschwung gehört.
- Links in **Meine Blöcke** gibt es jetzt einen neuen Block: **„Hüftschwung“**.

5. Bring dem mBot den Hüftschwung bei. Hänge unter **„definiere Hüftschwung“**:
   - **Steuerung** → **„wiederhole (2)“** (schreib eine **2** hinein)
   - in die Schleife: **Aktion** → **„nach links drehen mit (60)% Leistung für
     (0.2) Sek.“**
   - darunter, auch in der Schleife: **Aktion** → **„nach rechts drehen mit
     (60)% Leistung für (0.2) sek“**

> 🧪 **Ausprobieren:** Klicke auf den Hut **„definiere Hüftschwung“**. Der mBot
> wackelt mit der Hüfte! 💃

### Tanzschritt 2: Hin und her

6. **Meine Blöcke** → **„Neuer Block“** → Name: **Hin und her** → **„OK“**.
7. Unter **„definiere Hin und her“**:
   - **Aktion** → **„mit (50)% Leistung für (0.4) Sekunden vorwärts fahren“**
   - **Aktion** → **„Rückwärts fahren mit (50)% Leistung für (0.4) Sek“**

### Tanzschritt 3: die Pirouette

8. **Meine Blöcke** → **„Neuer Block“** → Name: **Pirouette** → **„OK“**.
9. Unter **„definiere Pirouette“**:
   - **Zeigen** → **„LED [alle] in Farbe [lila] einschalten“**
   - **Aktion** → **„nach rechts drehen mit (70)% Leistung für (1.5) sek“**

### Tanzschritt 4: der Tusch

10. **Meine Blöcke** → **„Neuer Block“** → Name: **Tusch** → **„OK“**.
11. Unter **„definiere Tusch“** (alles aus **Zeigen**):
    - **„spiele Note [C5] für (0.25) Schläge“**
    - **„spiele Note [E5] für (0.25) Schläge“**
    - **„spiele Note [G5] für (0.5) Schläge“**

### Die Choreografie

12. Jetzt kommt das Beste. **Ereignisse** → **„wenn [grüne Flagge] geklickt
    wird“**. Darunter steckst du nur noch deine eigenen Blöcke aus **Meine
    Blöcke** – in der Reihenfolge, die dir gefällt:
    - **„Hüftschwung“**
    - **„Hin und her“**
    - **„Pirouette“**
    - **„Hüftschwung“**
    - **„Tusch“**

## Dein fertiges Programm

Diesmal besteht dein Programm aus **fünf** Teilen: vier Tanzschritten und der
Choreografie.

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-15-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
definiere Hüftschwung
  wiederhole (2)
    nach links drehen mit (60)% Leistung für (0.2) Sek.
    nach rechts drehen mit (60)% Leistung für (0.2) sek

definiere Hin und her
  mit (50)% Leistung für (0.4) Sekunden vorwärts fahren
  Rückwärts fahren mit (50)% Leistung für (0.4) Sek

definiere Pirouette
  LED [alle] in Farbe [lila] einschalten
  nach rechts drehen mit (70)% Leistung für (1.5) sek

definiere Tusch
  spiele Note [C5] für (0.25) Schläge
  spiele Note [E5] für (0.25) Schläge
  spiele Note [G5] für (0.5) Schläge

wenn [grüne Flagge] geklickt wird
  Hüftschwung
  Hin und her
  Pirouette
  Hüftschwung
  Tusch
```

</details>

Schau dir die Choreografie an: Man kann sie lesen wie ein **Tanz-Rezept**!
Jeder versteht sofort, was der mBot tun wird.

## Probier es aus!

**Live**-Modus, mBot auf der Tanzfläche, **grüne Flagge** 🏁 – Bühne frei für
deinen Tanz-Roboter! 🕺

Tanz doch mit! Mach jeden Schritt gleichzeitig mit dem mBot.

### Klappt es nicht? 🔍

- **Der mBot macht bei einem Schritt nichts?** Klicke auf den Hut **„definiere
  …“** von diesem Schritt. Tanzt er? Wenn nicht, hängen die Blöcke vielleicht
  nicht richtig unter dem Hut.
- **Ich finde meinen Block nicht?** Er ist ganz unten in der Kategorie **Meine
  Blöcke**.
- **Ich habe mich beim Namen vertippt?** Klicke mit der rechten Maustaste auf
  den Hut **„definiere …“** und wähle **„Bearbeiten“**. Dann kannst du den
  Namen ändern.
- **Im Fenster „Neuer Block“ gibt es noch mehr Knöpfe?** Die brauchen wir erst
  in der nächsten Lektion. Lass auch das Häkchen bei **„Ohne
  Bildschirmaktualisierung laufen lassen“** einfach aus.

## Was ist passiert?

Als der mBot in der Choreografie den Block **„Hüftschwung“** gefunden hat, ist er
**zu „definiere Hüftschwung“ gesprungen**, hat alles darunter ausgeführt und ist
dann **zurückgesprungen** – zum nächsten Block in der Choreografie.

Du hast dem mBot also **neue Wörter beigebracht**. Vorher kannte er nur Wörter
wie „drehen“ und „fahren“. Jetzt kennt er auch „Hüftschwung“ und „Pirouette“.

> 💡 **Der Verbesserungs-Trick:** Ändere in **„definiere Hüftschwung“** die
> **2** in eine **4**. Starte die Choreografie noch einmal. **Beide**
> Hüftschwünge sind jetzt länger – obwohl du nur **eine** Zahl geändert hast!

## Kleine Herausforderung 🌟

- **Eigene Tanzschritte:** Erfinde zwei neue Schritte, zum Beispiel
  **„Roboter-Zittern“** (ganz schnell links-rechts) oder **„Disco-Blitz“**
  (fünfmal bunt blinken).
- **Die lange Choreografie:** Steck die ganze Choreografie in eine
  **„wiederhole (3)“**-Schleife. Oder in **„wiederhole fortlaufend“** für eine
  Dauer-Party!
- **Tanzen auf Kommando:** Kombiniere eigene Blöcke mit Tasten (Lektion 6):
  Taste **1** = Hüftschwung, Taste **2** = Pirouette … Jetzt kannst du live
  zur Musik tanzen lassen – wie ein DJ! 🎧
- **Aufräumen:** Erinnerst du dich an den Hindernis-Ausweicher aus Lektion 5?
  Bau dort einen eigenen Block **„Ausweichen“**. Wie viel leichter ist das
  Programm jetzt zu lesen?

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Block-Erfinder“** verdient! Du kannst jetzt eigene
Blöcke definieren und benutzen.

## Nächste Lektion

Dein Hüftschwung wackelt immer genau **zweimal**. Was, wenn du beim Benutzen
sagen könntest, **wie oft**? In
**[Lektion 16](lektion-16-bloecke-mit-eingabe-wuerfel.md)** bekommen deine
eigenen Blöcke **Eingabefelder** – und du baust einen **Würfel-Roboter** für
Brettspiele! 🎲
