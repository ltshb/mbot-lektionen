# Lektion 10 – Der Nachtwächter: „und“, „oder“, „nicht“ 🌙🚨

**Zeit:** etwa 50 Minuten

## Was du lernst

Bis jetzt hat dein mBot immer **eine** Frage gestellt, zum Beispiel: *„Ist
etwas näher als 15 cm?“* Heute lernst du, **zwei Fragen zu verbinden**. Dafür
gibt es drei Zauberwörter: **und**, **oder**, **nicht**.

Damit baust du einen **Nachtwächter**: Er schlägt nur Alarm, wenn es **dunkel
ist UND sich jemand anschleicht**. Am Tag bleibt er ganz ruhig. 🕵️

Dabei lernst du auch einen neuen Sensor kennen: den **Lichtsensor**.

## Was du brauchst

- Deinen mBot mit **Ultraschallsensor** (Anschluss 3), verbunden, im
  **Live**-Modus (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Eine Möglichkeit, es **dunkel** zu machen: das Zimmerlicht ausschalten, den
  Vorhang zuziehen oder einen kleinen **Karton** wie ein Dach über den mBot
  stellen (die Ultraschall-Augen müssen frei bleiben).

## Ein neuer Sensor: der Lichtsensor

Oben auf dem Board des mBot sitzt ein winziger **Lichtsensor**. Er misst, **wie
hell** es ist – so wie deine Augen merken, ob es Tag oder Nacht ist.

1. Kategorie **Fühlen** → Ziehe **„Licht-Sensor [on-board] Lichtstärke“** in die
   Mitte. (**on-board** heißt: der Sensor, der fest auf dem Board sitzt.)
2. **Klicke** auf den Block. Die Sprechblase zeigt eine Zahl, zum Beispiel
   **450**.
3. Halte deine **Hand flach über** den mBot, ohne ihn zu berühren, und klicke
   noch einmal. Die Zahl wird **kleiner**!

> 🧪 **Forscher-Aufgabe:** Schreib dir die Zahlen auf:
>
> | Wie ist es? | Meine Zahl |
> |-------------|------------|
> | hell (Licht an) | ____ |
> | Hand drüber | ____ |
> | ganz dunkel (Licht aus oder Karton) | ____ |
>
> Such dir eine **Grenze** zwischen hell und dunkel aus. Bei vielen mBots passt
> **100** ganz gut. Wenn deine Zahlen anders sind, nimm deine eigene Grenze!

## Die neue Idee: Fragen verbinden

> 🎲 **Spiel zum Aufwärmen:** Stellt euch alle hin. Eine Person ruft Regeln:
> - „Setz dich, wenn du **Socken anhast UND** einen Pulli trägst!“
> - „Setz dich, wenn du **eine Schwester ODER einen Bruder** hast!“
> - „Setz dich, wenn du **NICHT** zehn Jahre alt bist!“
>
> Achtet genau darauf, wer sich bei **und** setzen darf und wer bei **oder**!

In der Kategorie **Operatoren** gibt es drei sechseckige Blöcke:

### „und“ – beide müssen stimmen

> **„< > und < >“**

Die Antwort ist nur **Ja**, wenn **beide** Fragen mit Ja beantwortet werden.

*„Ich gehe raus spielen, wenn die Hausaufgaben fertig sind **und** es nicht
regnet.“* – Sind die Hausaufgaben fertig, aber es regnet? Dann **nicht**
raus. ☔

### „oder“ – eine reicht schon

> **„< > oder < >“**

Die Antwort ist **Ja**, wenn **mindestens eine** Frage mit Ja beantwortet wird.

*„Ich bekomme Nachtisch, wenn ich Gemüse esse **oder** den Tisch decke.“* –
Eins davon reicht schon. 🍨

### „nicht“ – dreht die Antwort um

> **„nicht < >“**

Macht aus **Ja** ein **Nein** und aus **Nein** ein **Ja**. Wie ein
Spiegel-Zauber. 🪞

*„Wenn es **nicht** hell ist, mach das Nachtlicht an.“*

## Der Wächter-Plan

```text
Immer wieder:
    Ist es dunkel (Licht kleiner als 100)  UND  ist jemand nah (näher als 20 cm)?
        JA   -> Alarm! Rot-blaues Licht und Sirene
        NEIN -> Lichter aus und ganz still sein
```

## Schritt für Schritt

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“**.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.

3. Kategorie **Steuerung** → **„wenn < >, dann … sonst“** in die Schleife (der
   Block mit **zwei** Mäulern).

4. Kategorie **Operatoren** → Ziehe **„< > und < >“** in die sechseckige Lücke
   des „wenn“-Blocks. Jetzt hat er **zwei kleine** sechseckige Lücken.

5. **Linke Lücke – „Ist es dunkel?“**
   - **Operatoren** → **„( ) < (50)“** in die **linke** Lücke von „und“.
   - **Fühlen** → **„Licht-Sensor [on-board] Lichtstärke“** in das linke Feld.
   - **100** (oder deine eigene Grenze) ins rechte Feld.

6. **Rechte Lücke – „Ist jemand nah?“**
   - **Operatoren** → noch ein **„( ) < (50)“** in die **rechte** Lücke von
     „und“.
   - **Fühlen** → **„ultrasonic sensor [port3] distance(cm)“** in das linke Feld.
   - **20** ins rechte Feld.

   > 💡 Das ist ein ganz schön langer Block geworden! Wenn es zu fummelig ist:
   > Bau die beiden Fragen **erst daneben** zusammen und schieb sie dann in die
   > Lücken.

7. **Oberes Maul („dann“) – der Alarm** (alles aus **Zeigen**):
   - **„LED [alle] in Farbe [rot] einschalten“**
   - **„spiele Note [C5] für (0.25) Schläge“**
   - **„LED [alle] in Farbe [blau] einschalten“**
   - **„spiele Note [G4] für (0.25) Schläge“**

8. **Unteres Maul („sonst“) – ganz still**:
   - **Zeigen** → **„Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau
     (0)“**. Du erinnerst dich: **0, 0, 0** heißt **aus**.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-10-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn < < (Licht-Sensor [on-board] Lichtstärke) < (100) > und < (ultrasonic sensor [port3] distance(cm)) < (20) > >, dann
      LED [alle] in Farbe [rot] einschalten
      spiele Note [C5] für (0.25) Schläge
      LED [alle] in Farbe [blau] einschalten
      spiele Note [G4] für (0.25) Schläge
    sonst
      Einschalten [alle] Licht mit Farbe Rot (0) Grün (0) Blau (0)
```

</details>

## Probier es aus!

Klick auf die **grüne Flagge** 🏁 und mach diese vier Tests. Sag **vorher**
voraus, was passieren wird!

| Test | Dunkel? | Jemand nah? | Was passiert? |
|------|---------|-------------|---------------|
| 1. Licht an, keine Hand | Nein | Nein | ? |
| 2. Licht an, Hand vor die Augen | Nein | **Ja** | ? |
| 3. Dunkel, keine Hand | **Ja** | Nein | ? |
| 4. Dunkel, Hand vor die Augen | **Ja** | **Ja** | ? |

Nur bei **Test 4** schlägt der Wächter Alarm! 🚨 Bei allen anderen bleibt er
still. Genau das bedeutet **und**: **beide** Antworten müssen Ja sein.

### Klappt es nicht? 🔍

- **Er schlägt nie Alarm?** Zieh einen neuen **„Licht-Sensor [on-board]
  Lichtstärke“** aus **Fühlen** auf eine freie Stelle und klicke darauf, während
  es dunkel ist. Ist die Zahl wirklich **kleiner** als deine Grenze? Wenn nicht,
  mach die Grenze größer.
- **Der Alarm stottert?** Das kann passieren: Die hellen LEDs leuchten auch auf
  den Lichtsensor, und für einen Moment ist es für ihn „hell“. Für einen Wächter
  ist das nicht schlimm – ein stotternder Alarm ist auch ein Alarm! 😄
- **Er schlägt schon bei Licht Alarm?** Dann ist deine Grenze zu groß. Mach sie
  kleiner.
- **Unter dem Karton funktioniert der Ultraschall nicht?** Die Augen müssen frei
  nach vorne schauen können. Schneide ein Loch in den Karton oder stell ihn nur
  hinten über das Board.

## Was ist passiert?

Der Block **„und“** hat **zwei Fragen** auf einmal gestellt und **eine**
Antwort daraus gemacht. Nur wenn **beide** Fragen Ja ergeben, sagt auch „und“
Ja.

So denken echte Alarmanlagen: Eine Garagenlampe geht nur an, wenn es **dunkel
ist UND sich etwas bewegt**. Sonst würde sie am Tag sinnlos leuchten.

## Kleine Herausforderung 🌟

- **„oder“ ausprobieren:** Tausch den „und“-Block gegen **„< > oder < >“**.
  (Zieh die beiden Fragen heraus, wirf „und“ weg und steck sie in „oder“.)
  Mach die vier Tests noch einmal. Bei welchen Tests gibt es jetzt Alarm?
- **Nachtlicht mit „nicht“:** Bau ein Nachtlicht, das **weiß** leuchtet, wenn es
  **nicht hell** ist: **wenn < nicht < (Licht-Sensor [on-board] Lichtstärke) >
  (100) > >, dann** Licht an (Rot 255, Grün 255, Blau 255), **sonst** aus.
  Flackert dein Nachtlicht an und aus? Dann blendet sein eigenes Licht den
  Lichtsensor, und er denkt, es ist hell. Nimm schwächeres Licht, zum Beispiel
  Rot **50**, Grün **50**, Blau **50**.
- **Super-Wächter:** Mach den Alarm lauter und wilder: Lass den mBot beim Alarm
  kurz nach links und rechts **wackeln**.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Nachtwächter“** verdient! Du kannst jetzt Fragen mit
**und**, **oder** und **nicht** verbinden.

## Nächste Lektion

In **[Lektion 11](lektion-11-warten-bis-startknopf-rennen.md)** baust du einen
**Rennwagen mit Startknopf**: Der mBot **wartet**, bis du seinen Knopf drückst,
und fährt dann los – **bis** er die Ziel-Wand erreicht. Ganz ohne Kabel! 🏁
