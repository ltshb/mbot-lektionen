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

Schau dir zuerst den Bildschirm an: **Links oben** ist die **Bühne**, ein weißes
Bild, meistens mit einem Panda darauf. **Unter** der Bühne gibt es drei Reiter:
**„Geräte“**, **„Figuren“** und **„Hintergrund“**.

mBlock muss wissen, dass du einen **mBot** hast:

1. Klicke auf den Reiter **„Geräte“**.
2. Steht dort schon ein **mBot**? Super, dann geht es gleich mit Schritt 4
   weiter. Ist dort ein anderer Roboter? Fahre mit der Maus über sein Bild und
   klicke auf das kleine **×**, um ihn zu entfernen.
3. Klicke auf **„Hinzufügen“** (das Plus-Zeichen).
4. Suche in der Liste den **„mBot“**, klicke ihn an und dann auf **„OK“**.

In der Spalte mit den bunten Punkten siehst du jetzt die Kategorien mit den
besonderen mBot-Blöcken:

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

## Schritt 4: Den mBot mit dem Computer verbinden

1. Stecke das **USB-Kabel** in den mBot und in den Computer.
2. Schalte den mBot **ein** (der kleine Schalter am Roboter).
3. Schau im Geräte-Bereich unter **„Verbindung“**. Dort gibt es zwei Knöpfe:
   **„Bluetooth“** und **„Seriennummer“**. Klicke auf **„Seriennummer“**. (Das
   Wort ist ein bisschen komisch. Gemeint ist: verbinden über das **Kabel**.)
4. Der Browser zeigt dir eine kleine Liste mit Anschlüssen. Wähle den Anschluss
   aus (meistens gibt es nur einen) und klicke auf **„Verbinden“**.

Wenn mBlock **„Gerät verbunden“** meldet, hat alles geklappt! 🎉

> **Klappt es nicht?** Prüfe, ob der mBot eingeschaltet ist und das Kabel
> richtig steckt. Benutzt du **Chrome** oder **Edge**? Andere Browser können
> das nicht. Manchmal hilft es, den mBot aus- und wieder einzuschalten oder das
> Kabel in eine andere USB-Buchse zu stecken.

### Plan B: das Hilfsprogramm mLink 2

Klappt es über „Seriennummer“ gar nicht? Dann gibt es noch einen zweiten Weg,
mit einem kleinen Hilfsprogramm. Es heißt **mLink 2** und muss einmal auf dem
Computer installiert werden. Hol dafür einen Erwachsenen dazu, dem der Computer
gehört.

1. Klicke im Geräte-Bereich auf **„Zu mLink wechseln“**.
2. Klicke auf **„Verbinden“**. Läuft mLink 2 noch nicht, sagt dir mBlock, dass
   du es zuerst einschalten musst.
3. Der Erwachsene lädt mLink 2 von der Seite von Makeblock herunter, installiert
   es und startet es.
4. Klicke wieder auf **„Verbinden“**. Wähle im Fenster den Reiter **USB**, dann
   den Anschluss (meistens gibt es nur einen), und klicke auf **„Verbinden“**.

Zurück zum ersten Weg kommst du mit **„Zur direkten Verbindung wechseln“**.

> **mBlock will die Firmware aktualisieren?** Die **Firmware** ist das kleine
> Grund-Programm, das im mBot wohnt. Klicke einfach auf **„Aktualisieren“** und
> warte, bis es fertig ist. Zieh in dieser Zeit **nicht** das Kabel ab.

## Zwei Arten, dein Programm zu starten

Im Geräte-Bereich gibt es unter **„Modus wechseln“** einen Schalter mit zwei
Möglichkeiten:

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
