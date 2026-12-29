# Lektion 16 – Der Würfel-Roboter: Blöcke mit Eingabefeld 🎲🤖

**Zeit:** etwa 50 Minuten

## Was du lernst

In Lektion 15 hast du eigene Blöcke erfunden. Aber sie machen immer **genau
das Gleiche**: Der Hüftschwung wackelt immer zweimal. Heute bekommen deine
Blöcke ein **Eingabefeld** – ein weißes Feld, in das du beim Benutzen eine
**Zahl** schreibst. So kann **ein** Block viele verschiedene Dinge tun.

Damit baust du einen **Würfel-Roboter** für Brettspiele: Der mBot würfelt und
**piept** die Zahl – du musst nur mitzählen! 🎲

## Was du brauchst

- Deinen mBot, verbunden, im **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Wenn du magst: ein **Brettspiel**, für das du einen Würfel brauchst.

## Die neue Idee: Eingabefelder

> 🎲 **Spiel zum Aufwärmen:** Spiel „Hüpf-Befehl“. Eine Person ruft:
> **„Hüpf 3-mal!“** – „**Hüpf 7-mal!**“ – „**Hüpf 1-mal!**“
> Der Befehl ist immer derselbe: **hüpfen**. Nur die **Zahl** ändert sich.

Kennst du das schon? Ja! Fast alle mBot-Blöcke haben Eingabefelder:

> **„warte (1) Sekunde(n)“** – du sagst, **wie lange**.
> **„wiederhole (10)“** – du sagst, **wie oft**.

Heute baust du **selbst** so einen Block:

> **„piepe ( ) mal“**

Und dann kannst du schreiben: **piepe (3) mal**, **piepe (5) mal** … Der Block
ist immer derselbe, nur die Zahl ändert sich.

Im Inneren des Blocks gibt es dafür ein **Platzhalter-Wort**. Wir nennen es
**Anzahl**. Beim Benutzen wird **Anzahl** durch die Zahl ersetzt, die du
hineinschreibst. Wie ein Lückentext: „Hüpf **___**-mal.“ ✏️

## Schritt für Schritt

### Teil 1: Den Block „piepe ( ) mal“ bauen

1. Kategorie **Meine Blöcke** → **„Neuer Block“**.
2. Klick in den rosa Block und schreib **piepe**.
3. Unter dem rosa Block gibt es mehrere Knöpfe. Klicke auf den Knopf
   **„Eingabefeld hinzufügen“**, unter dem **„Zahl“** steht.
   Im rosa Block erscheint ein **weißes Oval**. Darin ist ein Name markiert.
   Schreib stattdessen **Anzahl**.
4. Klicke auf den Knopf **„Beschriftung hinzufügen“** und schreib **mal**. (Eine
   Beschriftung ist nur Text, damit sich der Block schön lesen lässt.)
5. Der rosa Block sieht jetzt so aus: **piepe (Anzahl) mal**. Klicke auf
   **„OK“**.

In der Mitte ist der Hut **„definiere piepe (Anzahl) mal“** aufgetaucht. Schau
genau hin: Im Hut steckt ein kleines rundes Feld **(Anzahl)**. Das ist der
**Platzhalter**.

### Teil 2: Dem Block beibringen, was er tun soll

6. Hänge unter **„definiere piepe (Anzahl) mal“**:
   **Steuerung** → **„wiederhole (10)“**.
7. Jetzt der Trick: **Zieh das runde (Anzahl) aus dem Hut heraus** und lass es
   auf die **10** in „wiederhole“ fallen. (Keine Sorge, im Hut bleibt es
   trotzdem stehen – du ziehst eine **Kopie** heraus.)
8. In die Schleife kommen:
   - **Zeigen** → **„LED [alle] in Farbe [grün] einschalten“**
   - **Zeigen** → **„spiele Note [C5] für (0.25) Schläge“**
   - **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau
     (0)“** (Licht aus)
   - **Steuerung** → **„warte (0.3) Sekunde(n)“**

> 🧪 **Ausprobieren:** Links in **Meine Blöcke** gibt es jetzt den Block
> **„piepe ( ) mal“**. Zieh ihn in die Mitte, schreib eine **3** hinein und
> **klicke** darauf. Piep – piep – piep! Jetzt mit **5**. Funktioniert's? 🎉

### Teil 3: Der Würfel-Roboter

9. **Variablen** → **„Neue Variable“** → Name: **Wurf** → **„OK“**. Lass das
   Häkchen an – so kannst du zur Kontrolle auf der Bühne nachschauen.
10. **Ereignisse** → **„wenn [Leertaste] Taste gedrückt wird“**.
11. Erst wird der Würfel **geschüttelt** (alles aus **Aktion**):
    - **„nach links drehen mit (60)% Leistung für (0.3) Sek.“**
    - **„nach rechts drehen mit (60)% Leistung für (0.3) sek“**
12. Dann wird **gewürfelt**: **Variablen** → **„setze [Wurf] auf (0)“**. In das
    Zahlenfeld: **Operatoren** → **„zufällige Zahl zwischen (1) und (6)“**.
13. Eine kleine Spannungs-Pause: **Steuerung** → **„warte (1) Sekunde(n)“**.
14. Und jetzt dein eigener Block: **Meine Blöcke** → **„piepe ( ) mal“**. Zieh
    die Variable **(Wurf)** aus **Variablen** in sein Eingabefeld.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-16-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
definiere piepe (Anzahl) mal
  wiederhole (Anzahl)
    LED [alle] in Farbe [grün] einschalten
    spiele Note [C5] für (0.25) Schläge
    Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)
    warte (0.3) Sekunde(n)

wenn [Leertaste] Taste gedrückt wird
  nach links drehen mit (60)% Leistung für (0.3) Sek.
  nach rechts drehen mit (60)% Leistung für (0.3) sek
  setze [Wurf] auf (zufällige Zahl zwischen (1) und (6))
  warte (1) Sekunde(n)
  piepe (Wurf) mal
```

</details>

## Probier es aus!

1. **Live**-Modus, mBot verbunden.
2. Drück die **Leertaste**. Der mBot schüttelt sich … wartet … und piept!
3. **Zähl mit!** Wie viele Pieps waren es? Schau zur Kontrolle auf die Bühne:
   Dort steht der **Wurf**.

Jetzt spielt ein **echtes Brettspiel** mit dem mBot als Würfel! Wer dran ist,
drückt die Leertaste und zählt die Pieps. 🎲

### Klappt es nicht? 🔍

- **Er piept immer 10-mal?** Dann liegt in „wiederhole“ noch die **10** statt
  **(Anzahl)**. Zieh das runde **(Anzahl)** aus dem Hut **„definiere …“** auf die
  10.
- **Ich finde das runde (Anzahl) nicht?** Es ist **nur** im Hut **„definiere
  piepe (Anzahl) mal“** zu finden, nicht links in der Block-Liste. Zieh es
  direkt aus dem Hut heraus.
- **Die Pieps sind zu schnell zum Zählen?** Mach die Pause im Block größer, zum
  Beispiel **0.5**.

## Was ist passiert?

Als der mBot zu **„piepe (Wurf) mal“** kam, hat er:

1. In die Variable **Wurf** geschaut – sagen wir, da lag eine **4**.
2. Ist zu **„definiere piepe (Anzahl) mal“** gesprungen und hat dabei die **4**
   mitgenommen.
3. Dort hat er überall, wo **(Anzahl)** steht, die **4** eingesetzt – also
   **wiederhole (4)**.
4. Viermal gepiept – und ist zurückgesprungen.

**Anzahl** ist also wie ein **Briefumschlag**: Wer den Block benutzt, legt eine
Zahl hinein. Der Block macht den Umschlag auf und arbeitet mit dieser Zahl. ✉️

Fast alle Blöcke, die du kennst, funktionieren genau so. Der Block
**„warte (1) Sekunde(n)“** hat innen auch so einen Umschlag für die Sekunden!

## Kleine Herausforderung 🌟

- **Besserer Hüftschwung:** Geh zurück zur Tanzschule aus Lektion 15. Mach aus
  „Hüftschwung“ einen Block **„Hüftschwung ( ) mal“** mit einem Eingabefeld.
  (Rechtsklick auf **„definiere Hüftschwung“** → **„Bearbeiten“** → dann
  **„Eingabefeld hinzufügen“**.)
- **Zwei Eingabefelder:** Baue einen Block **„blinke ( ) mal mit ( ) Sekunden
  Pause“**. (Tipp: einfach zweimal **„Eingabefeld hinzufügen“** und dazwischen
  eine **Beschriftung**.)
- **Großer Würfel:** Manche Spiele brauchen Zahlen bis **12**. Ändere den Würfel
  – ohne den Block „piepe“ anzufassen!
- **Würfel-Fahrt:** Baue einen Block **„fahre ( ) Felder“**, der für **jedes**
  Feld ein kleines Stück vorwärts fährt. Dann würfelt der mBot und **fährt** so
  viele Felder auf deinem Spielbrett!

> 💡 Im Fenster **„Neuer Block“** gibt es drei Arten von Eingabefeldern:
> **Zahl** (rund, für Zahlen), **Text** (für Wörter) und **boolean**
> (sechseckig, für Ja-oder-Nein-Fragen). Für den mBot brauchst du meistens
> **Zahl**.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Baumeister“** verdient! Deine eigenen Blöcke können
jetzt Zahlen entgegennehmen – wie die Profi-Blöcke.

## Nächste Lektion

In **[Lektion 17](lektion-17-nachrichten-feuerwehr.md)** spielen wir
**Feuerwehr**: Mehrere Programme schicken sich **Nachrichten** und arbeiten im
Team – Blaulicht, Fahrt und Löscheinsatz! 🚒
