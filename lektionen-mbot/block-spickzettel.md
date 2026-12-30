# Block-Spickzettel – alle mBot-Blöcke auf einen Blick 📋

Hier findest du **alle Blöcke**, die du für deinen mBot brauchst – sortiert nach
den Kategorien links in mBlock. Bei jedem Block steht, **in welcher Lektion** du
ihn kennenlernst. Schau hier nach, wenn du einen Block suchst oder vergessen
hast, was er macht.

**So liest du die Blöcke:**
`( )` = Feld für eine Zahl oder ein Wort · `[ ]` = Feld zum Auswählen ·
`< >` = sechseckige Lücke für eine Frage

**Abkürzungen:** **L3** = Lektion 3 · 🔌 = funktioniert **nur im Live-Modus** ·
🐱 = braucht das **Servo-Paket** (Zusatz-Paket)

---

## Ereignisse – wann etwas losgeht 🟡

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „wenn mBot (mCore) startet“ | Hut: startet beim Einschalten (Hochladen) oder beim Anklicken (Live) | [L1](lektion-01-erste-schritte.md) |
| „Wenn onboard-Taste [gedrückt]“ | Hut: startet, wenn der Knopf auf dem Board gedrückt (oder losgelassen) wird | [L11](lektion-11-warten-bis-startknopf-rennen.md) |
| „wenn [grüne Flagge] geklickt wird“ 🔌 | Hut: startet beim Klick auf die grüne Flagge | [L6](lektion-06-fernsteuerung-mit-tasten.md) |
| „wenn [Leertaste] Taste gedrückt wird“ 🔌 | Hut: startet, wenn eine Taste auf der Tastatur gedrückt wird | [L6](lektion-06-fernsteuerung-mit-tasten.md) |
| „wenn ich [Nachricht1] empfange“ | Hut: startet, wenn seine Nachricht gesendet wird | [L17](lektion-17-nachrichten-feuerwehr.md) |
| „sende [Nachricht1] an alle“ | ruft eine Nachricht und macht sofort weiter | [L17](lektion-17-nachrichten-feuerwehr.md) |
| „sende [Nachricht1] an alle und warte“ | ruft eine Nachricht und wartet, bis alle fertig sind | [L17](lektion-17-nachrichten-feuerwehr.md) |

## Zeigen – Licht und Ton 💡🎵

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „LED [alle] in Farbe [ ] einschalten“ | schaltet die LEDs in einer Farbe ein (alle, links oder rechts) | [L1](lektion-01-erste-schritte.md) |
| „LED [alle] in Farbe [ ] für (1) Sekunden einschalten“ | leuchtet eine Weile, dann wieder aus | [L1](lektion-01-erste-schritte.md) |
| „Einschalten [alle] Licht mit Farbe Rot (255) Grün (0) Blau (0)“ | mischt eine Farbe aus Rot, Grün und Blau (0 bis 255). **0, 0, 0 = aus** | [L8](lektion-08-zufall-flaschendrehen.md) |
| „spiele Note [C4] für (0.25) Schläge“ | spielt eine Musik-Note | [L1](lektion-01-erste-schritte.md) |
| „Spiele Ton in Frequenz (700) Hz für (1) Sek“ | spielt einen Ton mit einer bestimmten Höhe (kleine Zahl = tief, große Zahl = hoch) | [L9](lektion-09-rechnen-hand-theremin.md) |

## Aktion – fahren und drehen 🚗

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „mit (50)% Leistung für (1) Sekunden vorwärts fahren“ | fährt eine Zeit lang vorwärts | [L2](lektion-02-der-mbot-faehrt.md) |
| „Rückwärts fahren mit (50)% Leistung für (1) Sek“ | fährt eine Zeit lang rückwärts | [L2](lektion-02-der-mbot-faehrt.md) |
| „nach links drehen mit (50)% Leistung für (1) Sek.“ | dreht sich eine Zeit lang nach links | [L2](lektion-02-der-mbot-faehrt.md) |
| „nach rechts drehen mit (50)% Leistung für (1) sek“ | dreht sich eine Zeit lang nach rechts | [L2](lektion-02-der-mbot-faehrt.md) |
| „[fahre vorwärts] mit (50) % Leistung“ | fährt **ohne Ende**, bis ein anderer Befehl kommt (vorwärts, rückwärts, links, rechts) | [L6](lektion-06-fernsteuerung-mit-tasten.md) |
| „linkes Rad dreht mit (50)% der Leistung, rechtes Rad mit (50) %“ | steuert jedes Rad einzeln – für Kurven | [L13](lektion-13-linienfolger.md) |
| „stoppe Bewegung“ | hält sofort an | [L2](lektion-02-der-mbot-faehrt.md) |

## Fühlen – die Sensoren 👀

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „ultrasonic sensor [port3] distance(cm)“ | Ultraschall: Entfernung zum Hindernis in cm | [L4](lektion-04-sensoren-und-bedingungen.md) |
| „Licht-Sensor [on-board] Lichtstärke“ | wie hell es ist (große Zahl = hell) | [L10](lektion-10-und-oder-nicht-nachtwaechter.md) |
| „Ist Linien-Verfolgungs-Sensor [port2] [linke Seite] auf [schwarz] gesetzt?“ | Frage: Sieht der Linienfolger Schwarz (oder Weiß)? | [L13](lektion-13-linienfolger.md) |
| „Linien-Verfolgungs-Sensor [port2] gebe Wert“ | Linienfolger als Zahl 0, 1, 2 oder 3 | [L13](lektion-13-linienfolger.md) |
| „wenn OnBoard Taste [gedrückt]?“ | Frage: Wird der Knopf auf dem Board gedrückt? | [L11](lektion-11-warten-bis-startknopf-rennen.md) |
| „[A] der IR-Fernbedienung gedrückt?“ | Frage: Wird diese Taste der Fernbedienung gedrückt? | [L14](lektion-14-ir-fernbedienung.md) |
| „IR-Nachricht [ ] senden“ | schickt ein Wort per Infrarot an einen anderen mBot | [L14](lektion-14-ir-fernbedienung.md) |
| „empfangene IR-Nachricht“ | das Wort, das ein anderer mBot geschickt hat | [L14](lektion-14-ir-fernbedienung.md) |
| „Stoppuhr“ | Sekunden seit dem letzten Zurücksetzen | [L12](lektion-12-stoppuhr-reaktionsspiel.md) |
| „setze Stoppuhr zurück“ | stellt die Stoppuhr auf 0 | [L12](lektion-12-stoppuhr-reaktionsspiel.md) |

## Steuerung – Warten, Schleifen, Entscheiden 🔁

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „warte (1) Sekunde(n)“ | wartet eine Zeit lang | [L1](lektion-01-erste-schritte.md) |
| „wiederhole (10)“ | wiederholt die Blöcke im Maul so oft wie angegeben | [L3](lektion-03-wiederholungen.md) |
| „wiederhole fortlaufend“ | wiederholt für immer | [L3](lektion-03-wiederholungen.md) |
| „wenn < >, dann“ | macht etwas nur, wenn die Antwort Ja ist | [L4](lektion-04-sensoren-und-bedingungen.md) |
| „wenn < >, dann … sonst“ | bei Ja das obere Maul, bei Nein das untere | [L5](lektion-05-selbststaendig-fahren.md) |
| „warte bis < >“ | wartet, bis die Antwort Ja ist | [L11](lektion-11-warten-bis-startknopf-rennen.md) |
| „wiederhole bis < >“ | wiederholt, bis die Antwort Ja ist – dann geht es weiter | [L11](lektion-11-warten-bis-startknopf-rennen.md) |
| „stopp [alle / alles]“ | hält Programme an | [L12](lektion-12-stoppuhr-reaktionsspiel.md) |

## Operatoren – Rechnen, Vergleichen, Zufall 🧮

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „( ) + ( )“, „( ) - ( )“, „( ) * ( )“, „( ) / ( )“ | plus, minus, mal, geteilt | [L9](lektion-09-rechnen-hand-theremin.md) |
| „zufällige Zahl zwischen (1) und (10)“ | würfelt eine Zahl | [L8](lektion-08-zufall-flaschendrehen.md) |
| „( ) < (50)“ | Frage: kleiner als? | [L4](lektion-04-sensoren-und-bedingungen.md) |
| „( ) > (50)“ | Frage: größer als? | [L4](lektion-04-sensoren-und-bedingungen.md) |
| „( ) = (50)“ | Frage: gleich? | [L8](lektion-08-zufall-flaschendrehen.md), [L18](lektion-18-listen-schatzsuche.md) |
| „< > und < >“ | Ja, wenn **beide** Fragen Ja sind | [L10](lektion-10-und-oder-nicht-nachtwaechter.md) |
| „< > oder < >“ | Ja, wenn **mindestens eine** Frage Ja ist | [L10](lektion-10-und-oder-nicht-nachtwaechter.md) |
| „nicht < >“ | dreht Ja und Nein um | [L10](lektion-10-und-oder-nicht-nachtwaechter.md) |
| „runde ( )“ | rundet auf eine ganze Zahl | [L12](lektion-12-stoppuhr-reaktionsspiel.md) |
| „( ) mod ( )“ | Rest beim Teilen – zum Zählen im Kreis | [L19](lektion-19-zustaende-alleskoenner.md) |

**Für Forscher:** In **Operatoren** gibt es noch mehr Blöcke. Klicke sie einfach
an und schau, was herauskommt:

| Block | Was er macht |
|-------|--------------|
| „verbinde (Apfel) mit (Banane)“ | klebt zwei Wörter zusammen: *ApfelBanane* |
| „Zeichen (1) von (Apfel)“ | ein Buchstabe aus einem Wort: *A* |
| „Länge von (Apfel)“ | wie viele Buchstaben ein Wort hat: *5* |
| „(Apfel) enthält (a)?“ | Frage: Steckt das eine Wort im anderen? |
| „[Betrag] von ( )“ | besondere Rechnungen, zum Beispiel **Betrag** (macht aus −5 eine 5), **Wurzel**, **abrunden**, **aufrunden** |

## Variablen – Merk-Kästchen und Listen 📦

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| Knopf „Neue Variable“ | legt eine neue Variable an | [L7](lektion-07-variablen-das-gaspedal.md) |
| „(Tempo)“ (rund) | der Wert, der gerade in der Variable liegt | [L7](lektion-07-variablen-das-gaspedal.md) |
| „setze [Tempo] auf (0)“ | legt einen neuen Wert hinein | [L7](lektion-07-variablen-das-gaspedal.md) |
| „ändere [Tempo] um (1)“ | zählt etwas dazu (oder mit Minus weg) | [L7](lektion-07-variablen-das-gaspedal.md) |
| „zeige Variable [Tempo]“ 🔌 / „Variable [Tempo] ausblenden“ 🔌 | Anzeige auf der Bühne ein-/ausschalten | [L7](lektion-07-variablen-das-gaspedal.md) |
| Knopf „Neue Liste“ 🔌 | legt eine neue Liste an | [L18](lektion-18-listen-schatzsuche.md) |
| „füge (Objekt) zu [Liste] hinzu“ 🔌 | schreibt etwas unten an die Liste | [L18](lektion-18-listen-schatzsuche.md) |
| „lösche (1) von [Liste]“ 🔌 | löscht eine Zeile | [L18](lektion-18-listen-schatzsuche.md) |
| „lösche alle Elemente von [Liste]“ 🔌 | macht die Liste leer | [L18](lektion-18-listen-schatzsuche.md) |
| „füge (Objekt) an Position (1) von [Liste] ein“ 🔌 | schiebt etwas an einer bestimmten Stelle ein | [L18](lektion-18-listen-schatzsuche.md) |
| „ersetze Element (1) von [Liste] durch (Objekt)“ 🔌 | tauscht eine Zeile aus | [L18](lektion-18-listen-schatzsuche.md) |
| „Element (1) von [Liste]“ 🔌 | was in dieser Zeile steht | [L18](lektion-18-listen-schatzsuche.md) |
| „Element # von (Objekt) in [Liste]“ 🔌 | in welcher Zeile etwas steht | [L18](lektion-18-listen-schatzsuche.md) |
| „Länge von [Liste]“ 🔌 | wie viele Zeilen die Liste hat | [L18](lektion-18-listen-schatzsuche.md) |
| „[Liste] enthält (Objekt)?“ 🔌 | Frage: Steht das in der Liste? | [L18](lektion-18-listen-schatzsuche.md) |

## Meine Blöcke – deine Erfindungen 🧩

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| Knopf „Neuer Block“ | erfindet einen neuen Block | [L15](lektion-15-eigene-bloecke-tanzschule.md) |
| „definiere …“ | Hut: hier steht, was dein Block tun soll | [L15](lektion-15-eigene-bloecke-tanzschule.md) |
| „Eingabefeld hinzufügen“ (Zahl, Text, boolean) | gibt deinem Block ein Feld für eine Zahl, ein Wort oder eine Frage | [L16](lektion-16-bloecke-mit-eingabe-wuerfel.md) |
| „Beschriftung hinzufügen“ | schreibt Text in deinen Block | [L16](lektion-16-bloecke-mit-eingabe-wuerfel.md) |

## Servo Pack – Servo und Rücklicht 🐱

Diese Kategorie siehst du erst, wenn du die **Erweiterung „Servo Pack“** geholt
hast. Wie das geht, steht in
[Lektion 20](lektion-20-servo-kopfschuettel-katze.md#vorher-die-servo-blöcke-holen).

| Block | Was er macht | Lektion |
|-------|--------------|---------|
| „Servo [port4] [slot2] auf (90) Grad eingestellt“ 🐱 | dreht den Servo auf einen Winkel. Bei der Katze nur von **15 bis 165**, sonst stößt der Kopf an | [L20](lektion-20-servo-kopfschuettel-katze.md) |
| „RGB-LED [port1] leuchtet an Position [alle / alles] in den Farben Rot (255) Grün (0) Blau (0)“ 🐱 | mischt eine Farbe für das RGB-LED-Modul mit den 4 Lichtern. **0, 0, 0 = aus** | [L20](lektion-20-servo-kopfschuettel-katze.md) |

---

## Blöcke, die du **nicht** brauchst 🚫

In mBlock siehst du beim mBot noch mehr Blöcke. Die sind für **Zusatz-Teile**,
die **nicht** im normalen mBot-Karton sind. Ohne diese Teile tun die Blöcke
nichts:

- **Aussehen**: alle Blöcke mit **„LED-Panel“** oder **„LED-Matrix“** (ein
  Zusatz-Bildschirm für Gesichter und Text).
- Blöcke für **Ventilator (Fan)**, **Gleichstrommotor** an weiteren
  Anschlüssen, **LED-Streifen**, **Sieben-Segment-Anzeige**, **Temperatur-**,
  **Feuchtigkeits-**, **Schall-**, **Gas-**, **Flammen-** und
  **Bewegungs-Sensor**, **Joystick**, **Potentiometer**, **Kompass** und
  **Gyroskop**.

Die Blöcke mit 🐱 aus der Kategorie **Servo Pack** brauchst du nur mit dem
**Servo-Paket**, ab [Lektion 20](lektion-20-servo-kopfschuettel-katze.md).

Hast du später mal so ein Zusatz-Teil, kannst du diese Blöcke genauso benutzen
wie die anderen – du weißt ja jetzt, wie es geht! 😉

## Live oder Hochladen? 🔌

| Das geht … | Live | Hochladen |
|------------|------|-----------|
| „wenn mBot (mCore) startet“ | ✅ (anklicken) | ✅ |
| „wenn [grüne Flagge] geklickt wird“ und Tasten-Hüte | ✅ | ❌ |
| Listen | ✅ | ❌ |
| Variablen auf der Bühne anzeigen | ✅ | ❌ |
| Fernbedienung | am besten ❌ | ✅ |
| ohne Kabel fahren | ❌ | ✅ |

Wie du nach dem Hochladen wieder zu Live zurückkommst, steht in der
**[Vorbereitung](00-vorbereitung.md#zurück-zum-live-modus)**.
