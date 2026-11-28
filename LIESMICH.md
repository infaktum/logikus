# Logikus — Emulation des Spielcomputers

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![pygame 2](https://img.shields.io/badge/pygame-2-brightgreen)](https://www.pygame.org/news)
[![Lizenz: MIT](https://img.shields.io/github/license/infaktum/logikus)](LICENSE)
[![Tests](https://github.com/infaktum/zedquest/actions/workflows/tests.yml/badge.svg)](https://github.com/infaktum/logikus/actions/workflows/tests.yml)
[![codecov](https://codecov.io/gh/infaktum/pullbox/branch/main/graph/badge.svg)](https://codecov.io/gh/infaktum/logikus)

![Logikus_Box.jpg](docs/images/banner.jpg)

Der **Spielcomputer LOGIKUS** war ein Lernspielzeug der deutschen Firma **Kosmos**. Mit Schaltern, Drähten und Lampen
sollte er Kindern die Grundlagen logischer Schaltungen und eine Denkweise ähnlich der Programmierung vermitteln. Genau
genommen war er weder ein Spielzeug noch ein Computer im heutigen Sinne (vielleicht sogar in *keinem* Sinne), sondern
eher ein einfaches Logikgerät, mit dem sich verschiedene Schaltungen aufbauen und ausprobieren ließen. Das Gerät hatte
eine Tafel mit Kontaktpunkten, Drähte zu deren Verbindung und Lampen, die je nach Verdrahtung aufleuchteten.

Das Ziel war, den Ausgangskontakt `Q` so mit den Lampen zu verbinden, dass sie leuchteten und damit logische Operationen
veranschaulichten. Ihn einen Computer zu nennen, ist etwas weit hergeholt. Als frühes Lernmittel brachte er jedoch
vielen Menschen Logik und elektrische Schaltungen auf anschauliche Weise näher. In Deutschland war er recht beliebt und
ist für viele, die damit aufgewachsen sind, heute ein nostalgisches Stück Technikgeschichte. Mit einem Preis von 78 DM
Ende der 1960er-Jahre war er für ein Spielzeug eine beträchtliche Anschaffung, was seinen Lernwert und die Komplexität
des Geräts widerspiegelte.

Viele erinnern sich gern an den Logikus als besondere und unterhaltsame Möglichkeit, etwas über Logik und Schaltungen zu
lernen …

![Mummy.png](docs/images/Mummy.png)

Weitere historische Hintergründe stehen im Wikipedia-Artikel: https://de.wikipedia.org/wiki/Logikus

## Hinweis

Dies ist ein unabhängiges Projekt. Die Firma KOSMOS ist an diesem Projekt weder beteiligt noch mit ihm verbunden und
unterstützt es nicht.

## Projektübersicht

Dieses Projekt emuliert den Spielcomputer Logikus in Python mit der Bibliothek `pygame`. Ziel ist es, das Verhalten und
die Bedienung des Originals vollständig nachzubilden und zugleich eine einfache grafische Oberfläche zum Experimentieren
bereitzustellen.

## Wichtige Funktionen

- Grafische Emulation mit `pygame`, beweglichen Schiebern, Drucktaster und „leuchtenden“ Lampen.
- Drahtverbindungen dynamisch hinzufügen und entfernen (über Dateien und während der Laufzeit).
- Bedienung der Tafel mit Tastatur und Maus.
- Verdrahtungen aus Textdateien (Endung `.lkw`) laden und darin speichern.
- Elektrische Verbindung zwischen dem Ausgangskontakt `Q` und den Lampen berechnen; die Lampen gehen entsprechend an
  oder aus.
- Plattformübergreifend: läuft auf jedem System mit Python 3.x und `pygame`.
- Verschiedene Darstellungen der Logikus-Tafel (`classic`, `metal` usw.).
- Quelloffen unter der MIT-Lizenz.

## Voraussetzungen

- Python 3.8 oder neuer
- entweder `pygame` (Installation mit `pip install pygame`)
- oder `pygame-ce` (Installation mit `pip install pygame-ce`)

## Starten

Den Emulator so starten:

````
python -m logikus
````

Nach einem frischen Checkout zuerst das Paket samt Abhängigkeiten mit `python -m pip install -e .` installieren.
Benötigt werden Python 3.8 oder neuer und eine grafische Desktop-Umgebung. Den anfänglichen Rasterabstand in Pixeln mit
`python -m logikus --size 11` festlegen (Standard: `15`); der Wert muss positiv sein. Mit
`python -m logikus --skin metal` eine andere Darstellung wählen (verfügbar sind `classic`, `hulk`, `metal` und `bw`).

### Größe während des Spielens ändern

Mit `+` lässt sich die Tafel während des Spielens vergrößern, mit `-` verkleinern. Jeder Tastendruck ändert den
angezeigten Rasterabstand um **2 Pixel** und passt die Fenstergröße an. Die Mindestgröße während des Betriebs ist **7**,
die Höchstgröße **19**; an diesen Grenzen bewirkt ein weiterer Tastendruck nichts. Auch `+` und `-` auf dem Ziffernblock
funktionieren. Drähte, Schieberstellungen und das geladene Projekt bleiben beim Ändern der Anzeigegröße erhalten.

Beispiel: Nach dem Start mit `python -m logikus --size 13` ändern zweimal `+` und einmal `-` die Anzeigegröße von **13 →
15 → 17 → 15**.

## Schritt-für-Schritt-Anleitung

### 1. Quelle, Schalter und Lampen finden

![Die Tafel und ihre Kontaktlöcher](docs/user_guide/images/UserGuide_01.jpg)

`Q` links oben ist die elektrische Quelle. `L0`–`L9` am oberen Rand sind die Ausgänge. Die zehn Schieber `S0`–`S9` am
unteren Rand sind Eingänge; ihre Nummern entsprechen **nicht** automatisch den Lampennummern. Jede Beziehung wird durch
Verdrahten der Kontakte auf dem mittleren Steckfeld hergestellt. Der Drucktaster `T` ist ein weiterer Eingang mit den
Kontakten `Ta` und `Tb` links.

Das Steckfeld hat zehn Schieberspalten und die Reihen `A`, `B`, `C`, `D`, `E`, `F`, `G`, `H`, `I` und `K`. Jede Reihe
hat Kontakte auf den Seiten `a` und `b`. In der unteren Stellung `x` verbindet ein Schieber diese Seiten in den Reihen
`B`, `D`, `F`, `H` und `K`. In der oberen Stellung `y` verbindet er sie in den Reihen `A`, `C`, `E`, `G` und `I`. Jeder
Schieber verändert gleichzeitig fünf Reihen in seiner Spalte.

### 2. Den ersten schaltergesteuerten Stromkreis bauen

1. Falls nötig, `Ctrl+N` drücken und bestätigen, um vorhandene Drähte zu entfernen und die Schieber in die untere
   Stellung zurückzusetzen.
2. Ein freies Loch neben `Q` und dann ein freies Loch auf Seite `a` der Reihe `B` in der ersten Schieberspalte (`S0`)
   anklicken. Damit wird der erste Draht gelegt.
3. Ein freies Loch auf Seite `b` derselben Reihe und dann ein freies Loch neben `L1` anklicken. Damit wird der zweite
   Draht gelegt.
4. Steht `S0` unten (`x`), verbindet Reihe `B` die Seiten `a` und `b`. Der Weg von `Q` nach `L1` ist geschlossen und die
   Lampe leuchtet.
5. `S0` anklicken oder `1` drücken, um den Schieber nach oben (`y`) zu bewegen. Reihe `B` öffnet sich und die Lampe
   erlischt. Erneut anklicken, um die Verbindung wiederherzustellen.

![Zwei Drähte sind über Reihe B des ersten Schiebers verbunden](docs/user_guide/images/UserGuide_03.jpg)

![Bei hochgeschobenem ersten Schieber ist der Stromkreis in Reihe B offen](docs/user_guide/images/UserGuide_04.jpg)

Für einen dauerhaft geschlossenen Stromkreis `Q` direkt mit einem Lampenkontakt verbinden. Eine Lampe leuchtet, sobald
sie über *irgendeinen* leitenden Weg von `Q` erreicht wird.

### 3. Drähte verlegen und bearbeiten

Zum Beginnen eines Drahts ein **freies Kontaktloch** anklicken und zum Abschließen ein weiteres **freies Kontaktloch**.
Während des Zeichnens kann man auf eine freie Stelle der Tafel klicken, um Knicke einzufügen. Die Knicke rasten im
Raster ein. Sie verändern nur den sichtbaren Verlauf: Sich kreuzende Linien sind elektrisch nicht verbunden, solange
ihre Endpunkte nicht verbunden sind.

Um ein Ende eines vorhandenen Drahts zu versetzen, dessen belegtes Kontaktloch anklicken. Das Ende wird gelöst und kann
an einem anderen freien Kontakt befestigt werden. Ein Rechtsklick beim Zeichnen entfernt den letzten Knick. Sind keine
Knicke mehr vorhanden, bricht ein Rechtsklick den aktiven Draht ab. Wird ein bereits vorhandener Draht nach dem Lösen
eines Endes abgebrochen, wird er entfernt. Mit dem Mausrad oder mit `C` während des Zeichnens lässt sich die Farbe des
aktiven Drahts ändern; die Farbe hat keine elektrische Wirkung.

`G` gedrückt halten, um das Ausrichtungsraster einzublenden, oder `R`, um die aktiven Schalterkontakte hervorzuheben.
Beim Loslassen verschwindet die Einblendung.

![Die Hervorhebung aktiver Kontakte macht die Schieberreihen leichter erkennbar](docs/user_guide/images/UserGuide_05.jpg)

### 4. Den Taster ausprobieren

`Ta` und `Tb` in Reihe zwischen `Q` und einer Lampe verdrahten. Den Taster `T` anklicken und **gedrückt halten** oder
`Space`, `T` oder `B` auf der Tastatur gedrückt halten. Die Kontakte leiten nur währenddessen. Beim Loslassen der Maus-
oder Tastaturtaste wird der Weg wieder unterbrochen; der Taster rastet nicht ein.

Eine **UND**-Bedingung entsteht, wenn zwei Schalterverbindungen in Reihe liegen und beide leiten müssen. Eine **ODER**
-Bedingung entsteht durch zwei alternative Wege zur gleichen Lampe. Jeweils nur einen Eingang ändern, um seine Wirkung
zu beobachten.

### 5. Ein Projekt öffnen und speichern

Den Mauszeiger an den **oberen linken Rand** der Tafel bewegen, um das Menü einzublenden. **Open** (`Ctrl+L`) wählen und
einen **Projektordner** auswählen, etwa [`projects/03 Dice/`](projects/03%20Dice/). Beim Laden wird die aktuelle
Verdrahtung ersetzt. Mit **Save** (`Ctrl+S`) einen eigenen Ordner zum Speichern auswählen. Beim Speichern in einem
vorhandenen Projektordner werden dessen Projektdateien überschrieben. **New** (`Ctrl+N`) fragt nach einer Bestätigung,
entfernt alle Drähte und setzt die Schieber zurück. **Quit** (`Ctrl+Q`) fragt vor dem Schließen ebenfalls nach einer
Bestätigung.

![Das Menü und ein Beispielprojekt mit eigenem Lampenstreifen](docs/user_guide/images/UserGuide_09.jpg)

Ein Projektordner enthält `wiring.lkw` (Drahtendpunkte, Farben und optionale Knicke), optional `labels.txt` (durch
Semikolon getrennte Beschriftungen) und optional `insert.png` (ein eigenes Bild für den Lampenstreifen). **Darstellung,
Schieberstellungen und Tasterzustand werden nicht gespeichert.** Nach dem Öffnen eines Projekts die Schieber erneut
einstellen. `wiring.lkw` lässt sich in einem Texteditor ansehen; gültige Kontaktkennungen erstellt man jedoch am
einfachsten im grafischen Editor.

Eine Lampe anklicken, um ein anderes Bild für den Lampenstreifen auszuwählen. Den Beschriftungsbereich der Tafel
anklicken, um eine Beschriftungsdatei auszuwählen. Beides kann beim Speichern des Projekts mitgespeichert werden.
Unter [`projects/`](projects/) liegen Beispielprojekte wie Dice, Soccer, Animals und RockPaperScissors.

### 6. Ergebnis prüfen und festhalten

Den Mauszeiger über eine leuchtende Lampe bewegen, um einen ihrer leitenden Wege zurück zu `Q` hervorzuheben. Mit `Z`
zwischen den Tafeldarstellungen wechseln. Mit `P` eine Datei namens `screenshot-YYYYMMDD-HHMMSS.png` im
**Arbeitsverzeichnis, aus dem Logikus gestartet wurde**, speichern. Mit `L` Informationen zur Schaltung im Terminal
ausgeben.

![Ein hervorgehobener leitender Weg](docs/user_guide/images/LogikusHighlight.jpg)

### Tastaturübersicht

| Taste                                     | Aktion                                                                               |
|-------------------------------------------|--------------------------------------------------------------------------------------|
| `1`–`9`, danach `0`                       | `S0`–`S8`, danach `S9` von links nach rechts umschalten.                             |
| `Space`, `T` oder `B` gedrückt halten     | Den Taster gedrückt halten.                                                          |
| `Ctrl+N` / `Ctrl+L` / `Ctrl+S` / `Ctrl+Q` | Neu / Öffnen / Speichern / Beenden.                                                  |
| `C` beim Verdrahten                       | Farbe des aktiven Drahts wechseln.                                                   |
| `G` / `R` gedrückt halten                 | Raster / aktive Kontakte anzeigen.                                                   |
| `Z`                                       | Darstellung wechseln.                                                                |
| `+` / `-` (auch auf dem Ziffernblock)     | Tafel in Schritten von zwei Rasterpixeln zwischen 7 und 19 vergrößern / verkleinern. |
| `P`                                       | Screenshot im Arbeitsverzeichnis speichern.                                          |
| `L`                                       | Informationen zur Schaltung im Terminal ausgeben.                                    |

Für die Projektkürzel akzeptiert die Anwendung auch die Meta-Taste anstelle von Ctrl.

### Fehlerbehebung

| Problem                                                     | Prüfen                                                                                                                                |
|-------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Eine Lampe bleibt dunkel                                    | Vollständigen Weg von `Q`, die genauen Kontaktlöcher, die aktiven Schieberreihen und gegebenenfalls den gedrückten Taster `T` prüfen. |
| Ein Draht lässt sich nicht abschließen                      | Ein *anderes, freies Kontaktloch* anklicken. Ein Klick auf eine freie Tafelfläche fügt einen Knick hinzu.                             |
| Das Menü ist nicht sichtbar                                 | Den Mauszeiger an den oberen linken Fensterrand bewegen.                                                                              |
| Ein Projekt öffnet sich mit unerwarteten Schieberstellungen | Schieberstellungen werden nicht gespeichert; erneut einstellen.                                                                       |
| Ein Screenshot fehlt                                        | Im Verzeichnis nachsehen, in dem `python -m logikus` ausgeführt wurde.                                                                |

## Die Benutzeroberfläche

Die grafische Darstellung der Logikus-Tafel umfasst:

- Ein Raster aus Kontaktpunkten, die sich mit der Maus durch Drähte verbinden lassen.
- Einen Ausgangskontakt `Q` als Quelle des elektrischen Signals (`Q` steht für „Quelle“).
- Mehrere Lampen (`L0`, …, `L9`), die je nach Verdrahtung leuchten.
- Eine Reihe beweglicher Schieber (`S0`, …, `S9`), die den Zustand der Kontakte ändern (`S` steht für „Schieber“).
- Einen Drucktaster `T` als zusätzlichen Eingang (`T` steht für „Taster“).

## Der Quellcode

### Dateistruktur

#### Quellcode

Der gesamte Quellcode liegt im Paket `logikus`. Die wichtigsten Dateien sind:

- `assets.py` — Erzeugt die Grafiken für Logikus. Alle Grafiken werden programmatisch erstellt. Beim Start kann mit der
  Option `--skin` eine Darstellung gewählt werden. Standard ist die klassische Logikus-Ansicht (`classic`).
- `controller.py` — Verarbeitet Tastatur- und Mauseingaben.
- `logic.py` — Enthält die Logik zur Simulation des Logikus und den Algorithmus zur Wegsuche. Er bestimmt anhand der
  Verdrahtung sowie der Schieber- und Tasterzustände, welche Lampen leuchten.
- `main.py` — Hauptprogramm und Benutzungsoberfläche.
- `ui.py` — Komponenten und Darstellung der Benutzungsoberfläche.
- `wiring.py` — Funktionen zum Laden und Speichern von Verdrahtungen.

#### Projekte

Im Verzeichnis `projects` liegen einige Beispielprojekte mit vorgegebenen Verdrahtungen. Jedes Projekt enthält eine
`.lkw`-Datei, die seine Drahtverbindungen festlegt. Die Projekte lassen sich über das ausblendbare Menü im Emulator
laden, um verschiedene Schaltungen anzusehen und ihre Funktionsweise kennenzulernen.

#### Weitere Dateien

- `README.md` — englische Fassung dieser Datei.
- `LIESMICH.md` — diese Datei.
- `LICENSE` — Projektlizenz (MIT).

## Lizenz

Diese Software wird unter der MIT-Lizenz veröffentlicht. Einzelheiten stehen in der Datei LICENSE.

## Persönliche Anmerkungen

Dieses Projekt war eine unterhaltsame und nostalgische Übung darin, ein klassisches Lernspielzeug nachzubauen. Ich hatte
gerade einen alten Logikus bei eBay gekauft und festgestellt, dass er nicht mehr funktionierte. Die meisten Kontakte
waren defekt, und der Kunststoff war so spröde geworden, dass eine Reparatur nicht infrage kam. Stattdessen beschloss
ich, eine Software-Emulation des Logikus zu schreiben, weil ich ein überschaubares, aber nicht triviales Projekt suchte,
um mich eingehender mit Python zu beschäftigen. Also machte ich ein paar Fotos davon und schickte das Gerät in den
Kunststoffhimmel.

![Logikus_From_Top.jpg](docs/user_guide/images/Logikus_From_Top.jpg)

Auf dem Foto sieht man den Logikus ohne die dunkle Abdeckung über den kleinen Glühlampen. Für verschiedene Projekte
konnte man dort Streifen aus transparentem Papier einsetzen. Wenn man genau hinsieht, erkennt man den dünnen Draht, der
einen Pol der Batterie mit allen Glühlampen verbindet. Die Batterie sitzt auf der Rückseite der Tafel, links oben. Ihr
anderer Pol ist mit dem Ausgangskontakt `Q` verbunden.

Anhand dieses Fotos habe ich die Grafiken für die Emulation erstellt, was ebenfalls viel Spaß gemacht hat. Ich wollte
Aussehen und Bediengefühl des ursprünglichen Logikus möglichst genau treffen und ihn auf dem Bildschirm zugleich
ansprechend und gut bedienbar machen.

### Umsetzung des Logikus

Für die grundlegende Logik brauchte ich nur wenige Stunden, für die Benutzeroberfläche und ihr Erscheinungsbild
dagegen — wie üblich — mehrere Wochen. Zuerst entschied ich mich für `Qt` und erstellte mit `PyQt5` eine funktionierende
Emulation namens `QLogikus`.

Dann erschien mir `Qt` für dieses Projekt zu schwergewichtig. Ich wollte etwas Leichteres und Einfacheres und begann mit
`pygame` noch einmal von vorn. Das Ergebnis ist eine deutlich reaktionsschnellere und ansprechendere Emulation, die auf
vielen Systemen flüssig läuft. Vor allem war die Darstellung der Drähte in `Qt` nicht besonders gut. `pygame` bietet
beim Zeichnen auf dem Bildschirm einfach viel mehr Freiheit.

Ich wollte dem Originalentwurf so nah wie möglich bleiben und zugleich einige Verbesserungen und zusätzliche Funktionen
einbauen. Die Grafiken für Tafel, Schalter und weitere Elemente werden programmatisch erzeugt. Dadurch lassen sie sich
leicht anpassen und in verschiedenen Darstellungen anzeigen.

## Noch zu erledigen

- Rückgängig- und Wiederherstellen-Funktion für die Bearbeitung von Drähten implementieren.
