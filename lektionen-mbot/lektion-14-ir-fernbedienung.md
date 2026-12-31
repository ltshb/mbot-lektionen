# Lektion 14 – Deine eigene Fernbedienung 📡🎮

**Zeit:** etwa 45 Minuten

## Was du lernst

Im mBot-Karton liegt eine kleine **Fernbedienung**. Heute **programmierst du sie
selbst**! Du bestimmst, was jede Taste macht: fahren, hupen, leuchten, tanzen –
alles, was du willst.

Die neue Idee: Dein mBot **lauscht** die ganze Zeit auf **unsichtbare
Lichtsignale** von der Fernbedienung. Damit das ohne Kabel klappt, lädst du das
Programm wieder auf den mBot hoch – das kennst du schon aus
[Lektion 11](lektion-11-warten-bis-startknopf-rennen.md).

## Was du brauchst

- Deinen mBot und das USB-Kabel (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Die **Fernbedienung** aus dem mBot-Karton (mit einer Knopfzelle als Batterie –
  manchmal ist da noch ein kleiner Plastikstreifen drin, den du herausziehen
  musst).
- Platz auf dem Boden.

## Die neue Idee: unsichtbare Signale

> 🎲 **Spiel zum Aufwärmen:** Verabredet geheime Zeichen ohne Worte:
> **Daumen hoch** = aufstehen, **Hand auf den Kopf** = hinsetzen, **winken** =
> einmal drehen. Jetzt „steuert“ eine Person die anderen nur mit Zeichen!

Die Fernbedienung macht genau das: Sie schickt **Zeichen** zum mBot. Aber nicht
mit der Hand, sondern mit **Infrarot-Licht** (kurz **IR**). Dieses Licht kann
dein Auge nicht sehen – aber der kleine **IR-Empfänger** auf dem Board des
mBot sieht es sehr gut.

> 🧪 **Geheimtrick:** Viele Handy-Kameras können Infrarot-Licht sehen! Schau
> durch die Kamera auf die Spitze der Fernbedienung und drück eine Taste.
> Siehst du ein kleines Licht blinken? Das ist das unsichtbare Signal! 🔦

In der Kategorie **Fühlen** gibt es die Frage:

> **„[A] der IR-Fernbedienung gedrückt?“**

Im ersten Feld wählst du die Taste aus: **A** bis **F**, die Pfeile
**nach oben**, **nach unten**, **links**, **rechts**, die Taste in der Mitte
(**setzen**) und die Zahlen **0** bis **9**.

> ⚠️ **Wichtig:** Die Fernbedienung funktioniert am zuverlässigsten, wenn dein
> Programm **hochgeladen** ist. Darum benutzen wir heute den Hut
> **„wenn mBot (mCore) startet“** und den Modus **Hochladen**.

## Der Plan

Der mBot soll **immer wieder** nachschauen, welche Taste gedrückt ist:

```text
Immer wieder:
    Pfeil nach oben?   -> vorwärts fahren
    Pfeil nach unten?  -> rückwärts fahren
    Pfeil links?       -> links drehen
    Pfeil rechts?      -> rechts drehen
    Mitte (setzen)?    -> anhalten
    A?                 -> hupen
    B?                 -> rotes Licht
    C?                 -> grünes Licht
```

## Schritt für Schritt

1. Kategorie **Ereignisse** → **„wenn mBot (mCore) startet“**.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.

3. **Die erste Taste:**
   - **Steuerung** → **„wenn < >, dann“** in die Schleife.
   - **Fühlen** → **„[A] der IR-Fernbedienung gedrückt?“** in die Lücke. Stell
     die Taste auf **nach oben**.
   - **Aktion** → **„[fahre vorwärts] mit (50) % Leistung“** ins Maul.

4. **Jetzt kopieren!** Klicke mit der rechten Maustaste auf den
   „wenn“-Block → **„Duplizieren“** → unten anhängen (noch in der Schleife).
   Ändere die Taste auf **nach unten** und die Richtung auf
   **rückwärts bewegen**.

5. Mach das Gleiche für:
   - **links** → **[drehe links]**
   - **rechts** → **[drehe rechts]**

6. **Die Bremse:** noch ein „wenn“-Block mit der Taste **setzen** und darin
   **Aktion** → **„stoppe Bewegung“**.

7. **Spaß-Tasten:**
   - **A** → **Zeigen** → **„spiele Note [C5] für (0.5) Schläge“** – die **Hupe**! 📯
   - **B** → **Zeigen** → **„LED [alle] in Farbe [rot] einschalten“**
   - **C** → **Zeigen** → **„LED [alle] in Farbe [grün] einschalten“**

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-14-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  wiederhole fortlaufend
    wenn < [nach oben] der IR-Fernbedienung gedrückt? >, dann
      [fahre vorwärts] mit (50) % Leistung
    wenn < [nach unten] der IR-Fernbedienung gedrückt? >, dann
      [rückwärts bewegen] mit (50) % Leistung
    wenn < [links] der IR-Fernbedienung gedrückt? >, dann
      [drehe links] mit (50) % Leistung
    wenn < [rechts] der IR-Fernbedienung gedrückt? >, dann
      [drehe rechts] mit (50) % Leistung
    wenn < [setzen] der IR-Fernbedienung gedrückt? >, dann
      stoppe Bewegung
    wenn < [A] der IR-Fernbedienung gedrückt? >, dann
      spiele Note [C5] für (0.5) Schläge
    wenn < [B] der IR-Fernbedienung gedrückt? >, dann
      LED [alle] in Farbe [rot] einschalten
    wenn < [C] der IR-Fernbedienung gedrückt? >, dann
      LED [alle] in Farbe [grün] einschalten
```

</details>

## Probier es aus!

1. mBot per USB **verbinden**.
2. Stelle im Geräte-Bereich auf **Hochladen** um und klicke **„Hochladen“**.
   Warte, bis es fertig ist.
3. Zieh das **Kabel ab**. Stell den mBot auf den Boden.
4. Richte die Fernbedienung **auf den mBot** und drück **Pfeil nach oben**. Er
   fährt! 🎉 Mit der **Mitte** hältst du ihn an. **A** hupt!

Bau einen **Parcours** und lade jemanden zu einem Rennen ein. Oder parke den
mBot rückwärts in eine „Garage“ aus zwei Büchern – gar nicht so leicht! 🅿️

### Klappt es nicht? 🔍

- **Er reagiert gar nicht?** Ist die Batterie in der Fernbedienung? Hast du den
  Plastikstreifen herausgezogen? Zielst du auf den mBot? Im hellen
  **Sonnenlicht** funktioniert Infrarot schlecht – probier es drinnen.
- **Er reagiert nur manchmal?** Geh näher heran. Der Empfänger sitzt auf dem
  Board – nicht verdecken!
- **Er fährt weiter, wenn ich loslasse?** Das ist richtig so! Du hast ihm nur
  gesagt, wann er **losfahren** soll. Zum Anhalten drückst du die **Mitte**.
  (Wie es anders geht, steht in der Herausforderung.)

> 💡 **Die eingebauten Spiele des mBot sind weg?** Ab Werk hatte dein mBot
> schon ein paar Fernbedienungs-Spiele eingebaut. Durch das Hochladen wurde
> **dein** Programm hineingespeichert. Willst du die alten Spiele zurück? Klicke
> im Geräte-Bereich auf **„Einstellungen“** ⚙️ → **„Firmware aktualisieren“** →
> **„Firmware der Fabrik“**. Für den Live-Modus wählst du stattdessen wieder
> **„Online Firmware“** (siehe
> [Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus)).

## Was ist passiert?

Die Schleife hat **viele Male pro Sekunde** alle acht Fragen gestellt: *„Wird
gerade nach oben gedrückt? Nach unten? Links? …“* Bei **Ja** hat der mBot das
Passende getan, bei **Nein** hat er die Frage übersprungen.

Die Fernbedienung und der mBot haben dabei **miteinander geredet** – mit
unsichtbarem Licht. Genau so funktionieren die Fernbedienungen von Fernsehern,
Klimaanlagen und Spielzeugautos.

Und das Beste: **Du** hast festgelegt, was jede Taste bedeutet. Willst du lieber,
dass **A** tanzt statt hupt? Dann programmier es einfach!

## Kleine Herausforderung 🌟

- **Gangschaltung:** Leg eine Variable **Tempo** an. Die Zahlentasten schalten
  den Gang: **1** → setze Tempo auf **30**, **2** → **60**, **3** → **100**.
  Setz in alle Fahr-Blöcke die Variable **(Tempo)** statt der 50. Wichtig:
  Leg direkt unter **„wenn mBot (mCore) startet“**, noch **vor** der Schleife,
  den Block **„setze [Tempo] auf (50)“**. Sonst ist Tempo am Anfang **0** und
  der mBot fährt keinen Millimeter. 🏎️
- **Tanz-Taste:** Lass die Taste **D** einen kleinen Tanz auslösen: links,
  rechts, links, rechts – mit buntem Licht.
- **Nur fahren, solange ich drücke:** Bau alle Fahr-Fragen mit
  **„wenn … dann … sonst“ ineinander** wie beim Linienfolger in Lektion 13. Ganz
  unten, im letzten **„sonst“**, steht **„stoppe Bewegung“**. Dann hält der mBot
  an, sobald du **keine** Pfeiltaste drückst.

### Bonus für zwei mBots: Roboter-Post 📨

Hast du einen Freund oder eine Freundin mit einem zweiten mBot? Dann können sich
die beiden Roboter **Nachrichten schicken**! In **Fühlen** gibt es dafür:

- **„IR-Nachricht [ ] senden“** – schickt ein Wort per Infrarot los.
- **„empfangene IR-Nachricht“** – der zuletzt empfangene Text.

**Sender-mBot:** wenn die Taste **A** gedrückt ist → **„IR-Nachricht [tanz]
senden“**.

**Empfänger-mBot:** **wenn < (empfangene IR-Nachricht) = (tanz) >, dann** … ein
kleiner Tanz!

Stellt die beiden mBots so hin, dass sie sich **anschauen** – und lasst sie
miteinander reden. Beide Programme müssen **hochgeladen** sein. Das ist ein
Forscher-Projekt: Probiert aus, wie weit die Roboter voneinander weg stehen
dürfen! 🔬

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Funk-Meister“** verdient! Du kannst jetzt Programme
hochladen und mit der Fernbedienung steuern.

## Nächste Lektion

Deine Programme werden immer länger. In
**[Lektion 15](lektion-15-eigene-bloecke-tanzschule.md)** lernst du einen
Profi-Trick: **eigene Blöcke erfinden**! Damit bringst du deinem mBot echte
**Tanzschritte** bei. 💃🕺
