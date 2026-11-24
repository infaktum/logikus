# Tutorial: Schere, Stein, Papier mit Logikus

In diesem Projekt spielen zwei Personen Schere, Stein, Papier. Die linke Person wählt mit `S1`–`S3`, die rechte mit `S6`–`S8`. Wird der Taster `T` gedrückt, zeigen die Lampen beide Wahlen und das Ergebnis an.

Die fertige Schaltung lässt sich unter [`projekte/SchereSteinPapier`](projekte/SchereSteinPapier) öffnen oder mit dieser Anleitung selbst aufbauen. Wie das Programm gestartet wird, steht in [LIESMICH.md](LIESMICH.md#starten).

![Screenshot einer Schere-Stein-Papier-Schaltung auf der Logikus-Tafel](docs/user_guide/images/UserGuide_09.jpg)

*Beispiel aus der Bedienungsanleitung: Beide Wahlen und der Gewinner leuchten. Dieser Screenshot zeigt eine ältere Beschriftung und Verdrahtung. Für die Schaltung dieses Tutorials gelten die Kontakttabellen unten.*

## 1. Regeln und Schalterbelegung

| Linke Person | Schalter | Rechte Person | Schalter |
| --- | --- | --- | --- |
| Schere | `S1` | Papier | `S6` |
| Stein | `S2` | Stein | `S7` |
| Papier | `S3` | Schere | `S8` |

Den Schalter für die gewählte Form nach oben (`y`) schieben und die beiden anderen Schalter dieser Person unten (`x`) lassen. Die Lampen `L1`–`L3` zeigen die Wahl der linken Person, `L6`–`L8` die der rechten. Die drei Ergebnislampen bedeuten:

| Lampe | Ergebnis für die linke Person |
| --- | --- |
| `L0` | Sieg |
| `L5` | Unentschieden |
| `L9` | Niederlage |

Die mitgelieferte `labels.txt` beschriftet die Lampen für die Spielzüge, lässt die Ergebnislampen aber frei. Sie lassen sich anhand der Tabelle zuordnen oder selbst beschriften.

## 2. So funktioniert die Schaltung

`Q` ist die Stromquelle. Der Taster `T` verbindet `Ta` nur dann mit `Tb`, wenn er gedrückt gehalten wird. Von `Tb` gehen zwei Zweige aus:

1. **Wahlen anzeigen:** Kontakte in Reihe `A` versorgen die sechs Lampen für die Spielzüge. Reihe `A` leitet nur, wenn der jeweilige Schieber auf `y` steht.
2. **Ergebnis bestimmen:** Die Wahl der linken Person leitet den Strom über Reihe `C` (Schere), `E` (Stein) oder `G` (Papier) zur Wahl der rechten Person. Eine Ergebnislampe leuchtet nur, wenn **beide** zugehörigen Schieber auf `y` stehen. Die beiden Schalter bilden eine UND-Bedingung.

Ein Kontaktname bezeichnet Schieber, Reihe und Seite. `S1Ca` ist zum Beispiel Seite `a` der Reihe `C` am Schieber `S1`; `S1Cb` ist die gegenüberliegende Seite. Die Ziffer nach dem Punkt bezeichnet ein bestimmtes Loch dieses Kontakts. `Q.2 → Ta.2` bedeutet: Diese beiden Löcher mit einem Draht verbinden. Drahtfarben und Knicke beeinflussen die Logik nicht.

![Screenshot mit hervorgehobenen aktiven Schalterkontakten](docs/user_guide/images/UserGuide_06.jpg)

*`R` gedrückt halten, um die gerade leitenden Schalterreihen grün hervorzuheben. So lässt sich prüfen, ob `A`, `C`, `E` oder `G` bei jeder Schieberstellung geschlossen ist.*

## 3. Die Schaltung verdrahten

Mit `Ctrl+N` eine leere Schaltung beginnen. Für jeden Draht erst das erste freie Kontaktloch und dann das zweite anklicken. Ein Klick auf eine freie Stelle der Tafel dazwischen fügt bei Bedarf einen Knick ein. Die folgenden Tabellen enthalten die Endpunkte aus der mitgelieferten `wiring.lkw`; Knicke und Farben sind weggelassen.

![Screenshot eines einfachen Drahts von der Quelle über eine Schalterreihe zu einer Lampe](docs/user_guide/images/UserGuide_03.jpg)

*So sieht eine Verbindung zwischen Quelle, Schalterkontakt und Lampe aus. Für das Spiel die unten aufgeführten Kontakte verwenden.*

### Stromversorgung und Lampen für die Spielzüge

Zuerst `Q.2 → Ta.2` und `Tb.2 → S1Aa.0` verbinden. Danach die `a`-Seiten der Reihe `A` verbinden, um alle sechs Spielzüge zu versorgen:

| Von | Nach |
| --- | --- |
| `S1Aa.0` | `S2Aa.1` |
| `S2Aa.0` | `S3Aa.0` |
| `S3Aa.2` | `S6Aa.0` |
| `S6Aa.1` | `S7Aa.0` |
| `S7Aa.1` | `S8Aa.0` |

Die `b`-Seiten mit den Lampen verbinden:

| Von | Nach |
| --- | --- |
| `S1Ab.0` | `L1.1` |
| `S2Ab.0` | `L2.1` |
| `S3Ab.0` | `L3.1` |
| `S6Ab.0` | `L6.1` |
| `S7Ab.0` | `L7.1` |
| `S8Ab.0` | `L8.1` |

### Ergebnis: links Schere (`S1`, Reihe `C`)

| Von | Nach | Zweck |
| --- | --- | --- |
| `Tb.1` | `S1Ca.0` | Beginn des Ergebniszweigs |
| `S1Cb.0` | `S6Ca.0` | Schere gegen Papier |
| `S6Cb.0` | `L0.2` | Sieg |
| `S6Ca.1` | `S7Ca.1` | Schere gegen Stein |
| `S7Cb.1` | `L9.0` | Niederlage |
| `S7Ca.0` | `S8Ca.0` | Schere gegen Schere |
| `S8Cb.0` | `L5.2` | Unentschieden |

### Ergebnis: links Stein (`S2`, Reihe `E`)

| Von | Nach | Zweck |
| --- | --- | --- |
| `S1Ca.2` | `S2Ea.0` | Strom aus dem Ergebniszweig |
| `S2Eb.0` | `S6Ea.0` | Stein gegen Papier |
| `S6Eb.0` | `L9.1` | Niederlage |
| `S6Ea.1` | `S7Ea.1` | Stein gegen Stein |
| `S7Eb.0` | `L5.1` | Unentschieden |
| `S7Ea.2` | `S8Ea.2` | Stein gegen Schere |
| `S8Eb.0` | `L0.1` | Sieg |

### Ergebnis: links Papier (`S3`, Reihe `G`)

| Von | Nach | Zweck |
| --- | --- | --- |
| `S2Ea.2` | `S3Ga.0` | Strom aus dem Ergebniszweig |
| `S3Gb.0` | `S6Ga.0` | Papier gegen Papier |
| `S6Gb.0` | `L5.0` | Unentschieden |
| `S6Ga.1` | `S7Ga.1` | Papier gegen Stein |
| `S7Gb.2` | `L0.0` | Sieg |
| `S7Ga.0` | `S8Ga.0` | Papier gegen Schere |
| `S8Gb.1` | `L9.2` | Niederlage |

## 4. Alle Kombinationen ausprobieren

Für jede Person **genau einen** Schieber auf `y` stellen und die anderen auf `x` lassen. `T` gedrückt halten. Neben den beiden Lampen für die Spielzüge sollte genau eine Ergebnislampe leuchten.

| Links | Rechts | Ergebnislampe |
| --- | --- | --- |
| Schere | Papier | `L0` – Sieg |
| Schere | Stein | `L9` – Niederlage |
| Schere | Schere | `L5` – Unentschieden |
| Stein | Papier | `L9` – Niederlage |
| Stein | Stein | `L5` – Unentschieden |
| Stein | Schere | `L0` – Sieg |
| Papier | Papier | `L5` – Unentschieden |
| Papier | Stein | `L0` – Sieg |
| Papier | Schere | `L9` – Niederlage |

Leuchtet keine Ergebnislampe, `T`, die beiden Schieberstellungen und den vollständigen Weg von `Q` zur Lampe prüfen. Sobald der Taster losgelassen wird, bleiben alle Lampen aus. Wählt eine Person keine oder mehrere Formen, ist das Ergebnis nicht eindeutig; diese Schaltung setzt genau eine Wahl pro Person voraus.

Die fertige Verdrahtung mit `Ctrl+S` in einem eigenen Projektordner speichern. Sie lässt sich mit der mitgelieferten Datei [`projekte/SchereSteinPapier/wiring.lkw`](projekte/SchereSteinPapier/wiring.lkw) vergleichen.
