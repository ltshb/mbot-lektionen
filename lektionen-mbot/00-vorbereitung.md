# 00 – Vorbereitung: alles startklar machen 🛠️

Bevor du deinen mBot programmierst, richten wir einmal alles ein. Das dauert
nur ein paar Minuten, und das meiste machst du **nur ein einziges Mal**. Danach
kannst du jede Lektion sofort starten.

## Was du brauchst

- Einen **mBot-Roboter** mit Batterien oder aufgeladenem Akku.
- Einen **Computer** (Windows, Mac oder Chromebook) mit Internet.
- Das **USB-Kabel**, das beim mBot dabei war.

## Schritt 1: mBlock im Browser öffnen

Öffne deinen Internet-Browser (am besten **Chrome** oder **Edge**) und gehe zu:

> **https://ide.mblock.cc/**

Das ist unser Programm. Es heißt **mBlock**. Hier bauen wir alle Roboter-
Programme.

## Schritt 2: Die Sprache auf Deutsch stellen

Damit alles genau so aussieht wie in den Lektionen, stellen wir mBlock auf
Deutsch:

1. Klicke oben in der Menüleiste auf das kleine **Erdkugel-Symbol** 🌐.
2. Wähle in der Liste **„Deutsch“** aus.

Jetzt sind alle Blöcke auf Deutsch. 👍 (Ein paar wenige Blöcke sind trotzdem
noch auf Englisch – zum Beispiel der Ultraschall-Block. Das erklären wir dir in
der Lektion, wenn es so weit ist.)

## Schritt 3: Den mBot als Gerät hinzufügen

mBlock muss wissen, dass du einen **mBot** hast:

1. Unten links siehst du zwei Reiter: **„Geräte“** und **„Figuren“**. Klicke auf
   **„Geräte“**.
2. Ist dort schon ein anderer Roboter? Fahre mit der Maus über sein Bild und
   klicke auf das kleine **×** (oder **Löschen**), um ihn zu entfernen.
3. Klicke auf **„+ hinzufügen“**.
4. Suche in der Liste den **„mBot“** (mit dem blauen oder rosa Roboter-Bild),
   klicke ihn an und dann auf **„OK“**.

Jetzt erscheinen links neue Kategorien mit den besonderen mBot-Blöcken:

| Kategorie | Was du dort findest |
|-----------|---------------------|
| **Zeigen** | die zwei Lichter (LEDs) und Töne |
| **Aktion** | Fahren, Drehen, Anhalten |
| **Fühlen** | alle Sensoren: Ultraschall, Licht, Linienfolger, Knopf, Fernbedienung, Stoppuhr |
| **Ereignisse** | Start-Blöcke (die „Hüte“) und Nachrichten |
| **Steuerung** | Warten, Schleifen, „wenn … dann“ |
| **Operatoren** | Rechnen, Vergleichen, Zufall |
| **Variablen** | eigene Merk-Kästchen und Listen |
| **Meine Blöcke** | deine selbst erfundenen Blöcke |

> 💡 Es gibt auch eine Kategorie **Aussehen** mit Blöcken für ein
> **LED-Panel**. Das ist ein Zusatz-Bildschirm, der **nicht** im normalen
> mBot-Karton ist. Diese Blöcke brauchen wir nicht.

## Schritt 4: mLink installieren (nur einmal)

Damit der Browser mit dem mBot sprechen darf, braucht dein Computer ein kleines
Hilfsprogramm. Es heißt **mLink 2**.

1. Klicke unten im Geräte-Bereich auf **„Verbinden“**.
2. Wenn mBlock meldet, dass **mLink 2** fehlt, klicke auf den Knopf zum
   **Herunterladen** und installiere es.
3. Starte danach den Browser einmal neu und öffne wieder https://ide.mblock.cc/.

> 🙋 Fragt der Computer beim Installieren nach einem **Passwort**? Dann hol
> kurz einen Erwachsenen dazu, dem der Computer gehört.

## Schritt 5: Den mBot mit dem Computer verbinden

1. Stecke das **USB-Kabel** in den mBot und in den Computer.
2. Schalte den mBot **ein** (der kleine Schalter am Roboter).
3. Klicke in mBlock unten im Geräte-Bereich auf **„Verbinden“**.
4. Ein Fenster geht auf. Wähle den Reiter **USB**, dann den Anschluss, der
   angezeigt wird (meistens gibt es nur einen), und klicke auf **„Verbinden“**.

Wenn mBlock **„Gerät verbunden“** meldet, hat alles geklappt! 🎉

> **Klappt es nicht?** Prüfe, ob der mBot eingeschaltet ist und das Kabel
> richtig steckt. Läuft mLink 2? Manchmal hilft es, den mBot aus- und wieder
> einzuschalten oder das Kabel in eine andere USB-Buchse zu stecken.

> **mBlock will die Firmware aktualisieren?** Die **Firmware** ist das kleine
> Grund-Programm, das im mBot wohnt. Klicke einfach auf **„Aktualisieren“** und
> warte, bis es fertig ist. Zieh in dieser Zeit **nicht** das Kabel ab.

## Zwei Arten, dein Programm zu starten

Im Geräte-Bereich gibt es einen Schalter mit zwei Möglichkeiten:

- **Live** – Der Roboter macht sofort mit, während er am Kabel hängt. Du klickst
  auf ein Programm, und der mBot führt es aus. Das ist super zum Ausprobieren
  und Lernen. **In den Lektionen benutzen wir meistens Live.**
- **Hochladen** – Das Programm wird fest in den mBot gespeichert. Dann kannst du
  das Kabel abziehen, und der mBot fährt **ganz allein** herum. Bei jedem
  Einschalten startet dein Programm von vorn.

Merke dir einfach: Zum **Testen → Live**. Wenn der mBot **frei fahren** soll →
**Hochladen**.

> ⚠️ **Wichtig beim Hochladen:** Im Hochladen-Modus funktioniert nur der
> Start-Block **„wenn mBot (mCore) startet“**. Start-Blöcke wie „wenn grüne
> Flagge geklickt wird“ oder „wenn Taste gedrückt wird“ gehen nur im
> **Live**-Modus – der mBot hat ja keine Tastatur! 😉 Und **Listen**
> funktionieren auch nur im Live-Modus.

## Zurück zum Live-Modus

Wenn du ein Programm **hochgeladen** hast, wohnt jetzt dein Programm im mBot –
statt der Firmware, die für den Live-Modus nötig ist. Damit Live wieder
funktioniert:

1. Stecke das USB-Kabel ein und **verbinde** den mBot.
2. Stelle den Schalter auf **Live**.
3. Wenn mBlock fragt, ob es die Firmware aktualisieren soll: **„Aktualisieren“**
   klicken und warten.
4. Fragt mBlock **nicht** von selbst? Dann klicke im Geräte-Bereich auf
   **„Einstellungen“** (das Zahnrad ⚙️) → **„Firmware aktualisieren“** → wähle
   **„Online Firmware“** → **„Aktualisieren“**.

Fertig – jetzt klappt Live wieder.

## Dein Programm speichern

Damit deine Arbeit nicht verloren geht:

- Oben im Menü **Datei** → **„Auf Computer speichern“**. Gib deinem Programm
  einen guten Namen, zum Beispiel `lektion-03-disco`.
- Später kannst du es mit **Datei** → **„Datei vom Computer öffnen“** wieder
  laden.

## Fertig!

Alles eingerichtet? Dann los zu **[Lektion 1 – Erste Schritte](lektion-01-erste-schritte.md)**.
