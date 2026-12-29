# Lektion 4 – Der mBot fühlt: Sensoren und „wenn … dann“ 👀

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute bekommt dein mBot einen **Sinn**! Mit dem **Ultraschallsensor** kann er
messen, wie weit ein Hindernis entfernt ist – fast wie eine Fledermaus, die im
Dunkeln „sieht“.

Und du lernst die zweite große Idee beim Programmieren: die **Bedingung**, den
Block **„wenn < >, dann“**. Damit kann der Roboter **selbst entscheiden**, was
zu tun ist.

## Was du brauchst

- Deinen mBot, verbunden (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Den **Ultraschallsensor** – das ist das Teil vorne am mBot, das aussieht wie
  **zwei große Augen**. Er steckt meistens am **Anschluss 3** (auf dem Board
  steht eine kleine **3** neben der Buchse). Prüfe kurz, ob das Kabel fest
  sitzt.

## Die neue Idee: der Sensor und die Bedingung

Ein **Sensor** ist ein Teil, mit dem der Roboter etwas über die Welt erfährt –
so wie deine Augen, Ohren und deine Haut. Der Ultraschallsensor schickt einen
ganz hohen Ton los, den du nicht hören kannst. Der Ton prallt an einem Hindernis
ab und kommt zurück – wie ein **Echo**. Daraus berechnet der Sensor die
**Entfernung** in Zentimetern (cm). Hältst du deine Hand nah davor, ist die Zahl
klein. Ist alles weit weg, ist die Zahl groß.

Eine **Bedingung** ist eine Frage, auf die es nur **Ja** oder **Nein** als
Antwort gibt:

> *Wenn* ein Hindernis näher als 15 cm ist, *dann* piepse.

Das kennst du aus dem echten Leben:
*„**Wenn** es regnet, **dann** nimm einen Regenschirm.“*
Wenn es nicht regnet, machst du einfach nichts. Genau so funktioniert der Block
**„wenn < >, dann“**: Er führt die Befehle in seinem Maul **nur aus, wenn die
Antwort auf die Frage Ja ist**.

> 🎲 **Spiel zum Aufwärmen:** „Wenn ich die Hand hebe, dann klatschst du!“
> Spiel das mit jemandem. Hebst du die Hand **nicht**, passiert **nichts**.
> Genau so denkt der Block „wenn … dann“.

## Zuerst: den Sensor testen

Bevor wir programmieren, schauen wir uns die Zahl des Sensors an:

1. Kategorie **Fühlen** → Suche den Block
   **„ultrasonic sensor [port3] distance(cm)“**. Ja, dieser Block ist auf
   **Englisch**! Das heißt übersetzt:
   *„Ultraschall-Sensor am Anschluss 3: Entfernung in Zentimetern“*.
   (**port** heißt **Anschluss**, **distance** heißt **Entfernung**.)
2. Steht im Block **port3**? Gut. Wenn nicht, klicke darauf und wähle **port3**.
3. Setze **kein** Programm zusammen, sondern **klicke einfach direkt auf diesen
   Block**. Es erscheint eine kleine Sprechblase mit einer Zahl – das ist die
   Entfernung!
4. Halte deine Hand vor die „Augen“ und klicke wieder. Die Zahl wird **kleiner**.
   Nimm die Hand weg und klicke: Die Zahl wird **größer**. Cool, oder?

> 🧪 **Forscher-Aufgabe:** Halte ein Lineal neben den mBot. Halte deine Hand
> genau **10 cm** vor die Augen und klicke auf den Block. Stimmt die Zahl
> ungefähr? Der Sensor ist ein richtiges Messgerät!

## Schritt für Schritt

Wir bauen einen mBot, der **piept und rot leuchtet**, sobald du die Hand (oder
eine Wand) davor hältst.

1. Kategorie **Ereignisse** → **„wenn mBot (mCore) startet“** in die Mitte ziehen.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter. (Der mBot
   soll **die ganze Zeit** aufpassen, deshalb eine Dauerschleife.)

3. Kategorie **Steuerung** → Ziehe **„wenn < >, dann“** **in** die fortlaufende
   Schleife. Der Block hat oben eine **sechseckige Lücke** – dort kommt unsere
   Frage hinein.

   > ⚠️ In der Kategorie **Steuerung** gibt es **zwei** ähnliche Blöcke. Nimm
   > den **kleineren** mit **einem** Maul (ohne das Wort „sonst“).

4. Jetzt bauen wir die Frage „Ist das Hindernis näher als 15 cm?“:
   - Kategorie **Operatoren** → Ziehe den Block **„( ) < (50)“** in die
     sechseckige Lücke des „wenn“-Blocks. Das Zeichen **<** heißt
     „**kleiner als**“.
   - Kategorie **Fühlen** → Ziehe **„ultrasonic sensor [port3] distance(cm)“**
     in das **linke** Feld des „<“-Blocks.
   - In das **rechte** Feld schreibst du **15**.
   - Zusammen liest sich das: **wenn Entfernung kleiner als 15, dann …**

   > 💡 **Eselsbrücke für < :** Das Zeichen ist wie ein Krokodil-Maul 🐊. Das
   > Krokodil will immer die **größere** Zahl fressen. Bei „Entfernung < 15“
   > frisst es die 15 – also ist die Entfernung die **kleinere** Zahl.

5. In das Maul des „wenn“-Blocks kommen die Befehle, die **nur bei einem
   Hindernis** passieren sollen:
   - Kategorie **Zeigen** → **„LED [alle] in Farbe [rot] einschalten“**.
   - Kategorie **Zeigen** → **„spiele Note [C4] für (0.25) Schläge“**.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-04-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn mBot (mCore) startet
  wiederhole fortlaufend
    wenn < (ultrasonic sensor [port3] distance(cm)) < (15) >, dann
      LED [alle] in Farbe [rot] einschalten
      spiele Note [C4] für (0.25) Schläge
```

</details>

## Probier es aus!

**Live**-Modus, mBot **verbunden**, auf **„wenn mBot (mCore) startet“** klicken.

Halte langsam deine Hand vor die „Augen“ des mBot: Er **leuchtet rot und
piept**! Bewege die Hand hin und her – der mBot reagiert wie ein kleiner
Wächter. 🚨

Zum Beenden oben auf **Stopp** ⏹️ klicken.

### Klappt es nicht? 🔍

- **Er piept die ganze Zeit, auch ohne Hand?** Steht der mBot vielleicht direkt
  vor einer Wand? Dreh ihn so, dass vor ihm Platz ist.
- **Er piept nie?** Prüfe, ob im Sensor-Block **port3** steht und ob das Kabel
  wirklich in Buchse **3** steckt. Prüfe auch das Zeichen: Es muss **<**
  (kleiner als) sein, nicht **>**.
- **Die LED bleibt rot, obwohl die Hand weg ist?** Das ist richtig so! Wir haben
  dem mBot nie gesagt, dass er wieder eine andere Farbe nehmen soll. Wie du das
  änderst, steht in der Herausforderung unten.

## Was ist passiert?

Die **fortlaufende Schleife** hat dafür gesorgt, dass der mBot **immer wieder
nachschaut** – viele Male pro Sekunde. Jedes Mal hat der **„wenn“**-Block die
Frage gestellt: *„Ist etwas näher als 15 cm?“*

- War die Antwort **Ja**, hat er geleuchtet und gepiepst.
- War die Antwort **Nein**, hat er die Befehle in seinem Maul **übersprungen**.

Das ist der Moment, in dem dein Roboter anfängt, **selbst zu entscheiden**!

## Kleine Herausforderung 🌟

- Lass den mBot **grün** leuchten, wenn nichts in der Nähe ist. Tipp: Setz einen
  Block **„LED [alle] in Farbe [grün] einschalten“** **in die Schleife, aber über
  den „wenn“-Block**. Dann wird er bei jeder Runde zuerst grün – und nur bei
  einem Hindernis gleich danach rot.
- Ändere die **15** in eine andere Zahl. Ab welcher Entfernung soll dein Wächter
  Alarm schlagen?
- In der Kategorie **Operatoren** gibt es auch **„( ) > (50)“** (größer als).
  Kannst du einen mBot bauen, der piept, wenn die Hand **weit weg** ist?

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Sensor-Detektiv“** verdient! Dein mBot kann jetzt
fühlen und selbst entscheiden.

## Nächste Lektion

Jetzt kann dein mBot fühlen **und** entscheiden. In
**[Lektion 5](lektion-05-selbststaendig-fahren.md)** bringen wir alles zusammen:
Dein mBot fährt **ganz allein** durch den Raum und **weicht Hindernissen aus** –
wie ein echter Staubsauger-Roboter!
