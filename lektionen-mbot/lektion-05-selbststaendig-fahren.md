# Lektion 5 – Ganz allein fahren: der Hindernis-Ausweicher 🤖🚧

**Zeit:** etwa 60 Minuten

## Was du lernst

Das ist die große Lektion, in der **alles zusammenkommt**! Dein mBot wird zu
einem echten kleinen Roboter, der **von allein** durch den Raum fährt und
**Hindernissen ausweicht**.

Du lernst die Erweiterung der Bedingung: **„wenn < >, dann … sonst“**. Damit
sagst du dem Roboter: *„Mach das Eine, **sonst** mach das Andere.“* Und du
kombinierst zum ersten Mal **Sensor + Bedingung + Bewegung + Schleife** in einem
Programm.

## Was du brauchst

- Deinen mBot mit **Ultraschallsensor** (Anschluss 3), verbunden.
- **Viel Platz auf dem Boden** und ein paar Hindernisse (Bücher, Kartons, eine
  Wand). Kein Tisch – der mBot fährt jetzt frei herum!

## Die neue Idee: „wenn … dann … sonst“

In Lektion 4 hast du gelernt: *„**Wenn** es regnet, **dann** nimm einen
Schirm.“* Aber was, wenn es **nicht** regnet? Dann willst du vielleicht die
Sonnenbrille nehmen:

> *„**Wenn** es regnet, **dann** nimm den Schirm, **sonst** nimm die Sonnenbrille.“*

Der Block **„wenn < >, dann … sonst“** hat deshalb **zwei** Mäuler:
- Das obere Maul (**dann**) läuft, wenn die Antwort **Ja** ist.
- Das untere Maul (**sonst**) läuft, wenn die Antwort **Nein** ist.

Es läuft **immer genau eins** der beiden – nie beide, nie keins. Wie an einer
Weggabelung: Du gehst entweder links oder rechts.

Für unseren Roboter heißt das:

> **Wenn** ein Hindernis nah ist → **dann** ausweichen (zurück und drehen).
> **Sonst** (der Weg ist frei) → einfach **weiterfahren**.

> 🎲 **Spiel zum Aufwärmen:** Spiel „Roboter mit verbundenen Augen“. Ein Freund
> führt dich mit Worten: „Wenn eine Wand vor dir ist, dann dreh dich, sonst geh
> einen Schritt.“ (Bitte nur ganz langsam und vorsichtig!)

## So denkt unser Roboter

Bevor wir bauen, sagen wir den Plan in einfachen Worten. Das machen echte
Programmierer auch – sie nennen es den **Ablauf**:

```text
Immer wieder:
    Schau nach vorne.
    Ist ein Hindernis näher als 15 cm?
        JA   -> anhalten, rückwärts, dann wegdrehen
        NEIN -> ein kleines Stück geradeaus fahren
```

## Schritt für Schritt

1. Kategorie **Ereignisse** → **„wenn mBot (mCore) startet“** in die Mitte ziehen.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter. Der Roboter
   soll ja **die ganze Zeit** fahren und aufpassen.

3. Kategorie **Steuerung** → Ziehe **„wenn < >, dann … sonst“** in die
   fortlaufende Schleife. (Achte darauf, dass es der Block mit **zwei**
   Mäulern ist – mit dem Wort **„sonst“** in der Mitte.)

4. Baue wieder die Frage in die sechseckige Lücke (genau wie in Lektion 4):
   - **Operatoren** → **„( ) < (50)“** in die Lücke.
   - **Fühlen** → **„ultrasonic sensor [port3] distance(cm)“** ins linke Feld.
   - **15** ins rechte Feld.

5. In das **obere Maul („dann“)** kommt das **Ausweichen**. Alle drei Blöcke
   findest du in **Aktion**:
   - **„stoppe Bewegung“**
   - **„Rückwärts fahren mit (40)% Leistung für (0.5) Sek“**
   - **„nach rechts drehen mit (40)% Leistung für (0.6) sek“**

6. In das **untere Maul („sonst“)** kommt das **Weiterfahren**:
   - **Aktion** → **„mit (40)% Leistung für (0.2) Sekunden vorwärts fahren“**

   > **Warum nur 0.2 Sekunden?** So fährt der mBot immer nur ein kleines Stück
   > und schaut dann sofort wieder nach. Dadurch merkt er Hindernisse früh genug
   > und fährt nicht mit Volldampf dagegen.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-05-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  wiederhole fortlaufend
    wenn < (ultrasonic sensor [port3] distance(cm)) < (15) >, dann
      stoppe Bewegung
      Rückwärts fahren mit (40)% Leistung für (0.5) Sek
      nach rechts drehen mit (40)% Leistung für (0.6) sek
    sonst
      mit (40)% Leistung für (0.2) Sekunden vorwärts fahren
```

</details>

## Probier es aus!

Stell den mBot auf den **Boden** in einen freien Bereich. **Live**-Modus, mBot
**verbunden**, auf **„wenn mBot (mCore) startet“** klicken.

Dein mBot fährt los! Kommt er einer Wand oder einem Buch zu nah, **hält er an,
fährt zurück und dreht weg** – und sucht sich einen neuen Weg. Er fährt ganz
**allein**! 🎉🎉

Zum Stoppen oben auf **Stopp** ⏹️ klicken.

### Klappt es nicht? 🔍

- **Der mBot fährt ruckelig?** Das ist im Live-Modus normal: Jeder Befehl reist
  erst durch das Kabel. Probier den Bonus unten aus – ohne Kabel fährt er
  flüssiger.
- **Er knallt trotzdem gegen die Wand?** Mach die **15** größer (zum Beispiel
  **25**) oder die Leistung kleiner.
- **Er erkennt Stuhlbeine nicht?** Dünne Dinge sind für den Ultraschall schwer
  zu „sehen“ – so wie für eine Fledermaus ein dünner Faden. Große, flache
  Hindernisse klappen am besten.

### Bonus: ohne Kabel fahren lassen

Wenn dein Programm gut läuft, mach es zum echten freien Roboter:

1. Stelle unten links im Geräte-Bereich von **Live** auf **Hochladen** um.
2. Klicke auf **„Hochladen“** und warte, bis es fertig ist.
3. Zieh das **USB-Kabel ab** und schalte den mBot einmal **aus und wieder an**.
   Der mBot fährt jetzt **ganz ohne Computer** los – du kannst ihn frei durch
   das Zimmer fahren lassen! 🏠

> 💡 Wenn du danach wieder im **Live**-Modus arbeiten willst, musst du die
> Firmware erneuern. Wie das geht, steht in der
> **[Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus)**.

## Was ist passiert?

Du hast zum ersten Mal **alles kombiniert**, was du gelernt hast:

- Die **Schleife** lässt den mBot immer wieder nachdenken (Lektion 3).
- Der **Sensor** misst die Entfernung (Lektion 4).
- Die Bedingung **„wenn … dann … sonst“** entscheidet zwischen **ausweichen**
  und **weiterfahren**.
- Die **Fahr-Befehle** bewegen den Roboter (Lektion 2), alle **nacheinander**
  in der richtigen Reihenfolge (Lektion 1).

Das ist echtes Roboter-Programmieren. Genau so funktionieren auch
Staubsauger-Roboter und Rasenmäher-Roboter – nur mit mehr Sensoren.

## Kleine Herausforderung 🌟

- Lass den mBot beim Ausweichen **rot leuchten und piepen** und beim Fahren
  **grün leuchten**, damit man merkt: „Achtung, Hindernis!“
- Baue eine kleine **Arena** aus Büchern und Kartons und schau zu, wie sich der
  mBot allein darin zurechtfindet. Schafft er es aus einem Labyrinth heraus?
- Wie schnell darf der mBot fahren, ohne gegen die Wand zu stoßen? Probier
  verschiedene Leistungen aus.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Roboter-Erfinder“** verdient! Du kennst jetzt die
wichtigsten Ideen beim Programmieren:

- **Befehle nacheinander** (Sequenz)
- **Ereignisse** (wann etwas losgeht)
- **Bewegung** mit Einstellungen (Leistung, Zeit)
- **Schleifen** (Wiederholungen)
- **Sensoren** (fühlen)
- **Bedingungen** „wenn … dann … sonst“ (entscheiden)

Damit kannst du schon **eine Menge** eigener Roboter-Programme erfinden. Aber
es gibt noch viel mehr zu entdecken!

## Nächste Lektion

In **[Lektion 6](lektion-06-fernsteuerung-mit-tasten.md)** machst du aus deinem
mBot ein **ferngesteuertes Auto**: Du lenkst ihn mit den **Pfeiltasten** deiner
Tastatur!
