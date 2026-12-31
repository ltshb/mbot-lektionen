# Lektion 5 – Katz und Maus: „wenn … sonst“ 🐼🐭

**Zeit:** etwa 50 Minuten

## Was du lernst

Heute lernst du **„wenn < >, dann … sonst“**. Damit hat deine Figur **zwei
Wege**: einen, wenn die Bedingung stimmt, und einen anderen, wenn sie **nicht**
stimmt. Zusammen mit der Schleife wird die Figur **selbstständig**.

## Was du brauchst

- mBlock auf Deutsch (siehe **[Vorbereitung](00-vorbereitung.md)**).
- Den **Panda** als Figur. Heute spielt er die Katze! 😺
- Deine Maus (oder das Touchpad) als „Beute“.

## Die neue Idee: sonst

Stell dir vor, du sagst:
*„**Wenn** es regnet, **dann** bleibe ich drinnen, **sonst** gehe ich
raus.“*

Es passiert **immer genau eins** von beiden. Nie beides, nie keins.

Bei „wenn … dann“ (Lektion 4) hat die Figur bei „falsch“ **nichts** getan.
Mit **„sonst“** tut sie dann etwas **anderes**.

> 🎲 **Spiel zum Aufwärmen:** Spielt Fangen mit einer Regel: „**Wenn** ich dich
> berühre, **dann** rufe ich *Gefangen!*, **sonst** laufe ich dir weiter
> hinterher.“ Merkst du? Der Fänger macht immer genau eins von beiden.

## Schritt für Schritt

Der Panda läuft **immer** auf den Mauszeiger zu. **Wenn** er ihn berührt,
**dann** ruft er „Gefangen!“, **sonst** läuft er weiter.

1. Kategorie **Ereignisse** → **„wenn [grüne Flagge] geklickt wird“** in die
   große Fläche.

2. Kategorie **Steuerung** → **„wiederhole fortlaufend“** darunter.

3. Kategorie **Steuerung** → **„wenn < >, dann … sonst“** **in die
   Schleife**. (Das ist der Block mit **zwei** Öffnungen.)

4. Kategorie **Fühlen** → **„berührt [Mauszeiger]?“** in die sechseckige
   Lücke bei „wenn“.

5. **Dann-Teil** (der Panda hat die Maus): Kategorie **Aussehen** →
   **„gebe (Hallo!) für (2) Sekunden aus“** in die **obere** Öffnung. Schreibe
   **Gefangen!** und **1** hinein.

6. **Sonst-Teil** (der Panda jagt noch): Kategorie **Bewegung** →
   **„zeige auf [Mauszeiger]“** in die **untere** Öffnung, und
   direkt darunter **„gehe (10) Schritte“**. Schreibe **5** hinein.

## Dein fertiges Programm

![Dein fertiges Programm als mBlock-Blöcke](bilder/lektion-05-programm.svg)

<details>
<summary>Das Programm als Text</summary>

```
wenn [grüne Flagge] geklickt wird
  wiederhole fortlaufend
    wenn <berührt [Mauszeiger]?>, dann
      gebe (Gefangen!) für (1) Sekunden aus
    sonst
      zeige auf [Mauszeiger]
      gehe (5) Schritte
```

</details>

## Probier es aus!

Klicke auf die grüne **Fahne** 🏁 und bewege die Maus über die Bühne. Der
Panda **jagt** den Mauszeiger! Erwischt er ihn, ruft er **„Gefangen!“**.
Bewege die Maus schnell weg – dann läuft er wieder hinterher. 🎉

Zum Beenden: roter **Stopp** ⏹️.

### Klappt es nicht? 🔍

- **Der Panda bewegt sich nicht?** Liegen „zeige auf“ und „gehe“ in der
  **unteren** Öffnung (bei „sonst“)? Und bewegst du die Maus **auf der Bühne**?
- **Er ruft nie „Gefangen!“?** Steht im „berührt“-Block wirklich
  **Mauszeiger**?
- **Der Panda dreht sich auf den Kopf?** Das ist richtig so! „zeige auf“ dreht
  die ganze Figur zur Maus – auch wenn die Maus über ihm ist.

## Was ist passiert?

Die Schleife hat **immer wieder** gefragt: „Berühre ich den Mauszeiger?“

- **Ja** → der Panda ruft „Gefangen!“ (der „dann“-Weg).
- **Nein** → er dreht sich zur Maus und macht 5 Schritte (der „sonst“-Weg).

So entscheidet der Panda **ganz allein**, was er tut – du musst nichts
drücken. Das ist die Grundidee hinter jedem Spiel und jedem Roboter, der
selbstständig handelt.

> **Übrigens:** Beim mBot funktioniert das genauso. Dort fragt der Roboter
> den Ultraschallsensor: „Ist ein Hindernis vor mir?“ – und entscheidet dann
> zwischen Ausweichen und Weiterfahren. Schau dir die
> **[mBot-Lektionen](../lektionen-mbot/README.md)** an!

## Kleine Herausforderung 🌟

- Mach den Panda **schneller** oder **langsamer**, indem du die Schrittzahl
  änderst. Was ist besser zum Spielen?
- Lass den Panda zusätzlich **miauen**, wenn er die Maus fängt.

## Dein Abzeichen 🏅

Du hast das Abzeichen **„Spiele-Erfinder“** verdient! Du kennst jetzt die fünf
wichtigsten Bausteine: **Befehle nacheinander**, **Bewegung**, **Schleifen**,
**Bedingungen** und **„wenn … sonst“**. Damit kannst du schon richtige kleine
Spiele bauen. Bravo!

## Nächste Lektion

In **[Lektion 6](lektion-06-anpfiff-zwei-figuren.md)** fängst du ein großes
Projekt an: Du baust in fünf Lektionen ein eigenes **Fußballspiel**! ⚽
