# Tutorial: Rock, Paper, Scissors with Logikus

In this project, two people play Rock, Paper, Scissors. The player on the left chooses with `S1`–`S3`, and the player on the right chooses with `S6`–`S8`. When you press button `T`, the lamps show both choices and the result.

You can open the completed circuit in [`projekte/SchereSteinPapier`](projekte/SchereSteinPapier) or build it yourself with this tutorial. See [README.md](README.md#running) for instructions on starting the program.

![Screenshot of a Rock, Paper, Scissors circuit on the Logikus board](docs/user_guide/images/UserGuide_09.jpg)

*Example from the user guide: both choices and the winner are lit. This screenshot shows an older set of labels and wiring. Use the contact tables below for this tutorial's circuit.*

## 1. Rules and switch assignments

| Left player | Switch | Right player | Switch |
| --- | --- | --- | --- |
| Scissors | `S1` | Paper | `S6` |
| Rock | `S2` | Rock | `S7` |
| Paper | `S3` | Scissors | `S8` |

Move the switch for each chosen shape up (`y`), and leave that player's other two switches down (`x`). Lamps `L1`–`L3` show the left player's choice; `L6`–`L8` show the right player's choice. The three result lamps mean:

| Lamp | Result for the left player |
| --- | --- |
| `L0` | Win |
| `L5` | Draw |
| `L9` | Loss |

The supplied `labels.txt` labels the choice lamps but leaves the result lamps blank. Use the table above to identify them, or add your own labels.

## 2. How the circuit works

`Q` is the power source. Button `T` connects `Ta` to `Tb` only while you hold it down. Two branches leave `Tb`:

1. **Show the choices:** Contacts in row `A` supply the six choice lamps. Row `A` conducts only when its switch is in position `y`.
2. **Determine the result:** The left player's choice sends power through row `C` (Scissors), `E` (Rock), or `G` (Paper) to the right player's choice. A result lamp lights only when **both** corresponding switches are in position `y`. The two switches form an AND condition.

A contact name specifies the switch, row, and side. For example, `S1Ca` is side `a` of row `C` on `S1`; `S1Cb` is its opposite side. The digit after the period identifies a particular hole on that contact. `Q.2 → Ta.2` means: connect those two holes with a wire. Wire colors and bends do not affect the logic.

![Screenshot showing active switch contacts](docs/user_guide/images/UserGuide_06.jpg)

*Hold `R` to highlight the currently conducting switch rows in green. This helps you check whether `A`, `C`, `E`, or `G` is closed for each switch position.*

## 3. Wire the circuit

Press `Ctrl+N` to start with an empty circuit. For each wire, click the first free contact hole and then the second. Clicking empty board space between them adds a bend if needed. The tables below list the endpoints from the supplied `wiring.lkw`; bends and colors are omitted.

![Screenshot of a simple wire from the source through a switch row to a lamp](docs/user_guide/images/UserGuide_03.jpg)

*This is what a connection between the source, a switch contact, and a lamp looks like. For the game, use the contacts listed below.*

### Power and choice lamps

First connect `Q.2 → Ta.2` and `Tb.2 → S1Aa.0`. Then join the `a` sides of row `A` to supply all six choices:

| From | To |
| --- | --- |
| `S1Aa.0` | `S2Aa.1` |
| `S2Aa.0` | `S3Aa.0` |
| `S3Aa.2` | `S6Aa.0` |
| `S6Aa.1` | `S7Aa.0` |
| `S7Aa.1` | `S8Aa.0` |

Connect the `b` sides to the lamps:

| From | To |
| --- | --- |
| `S1Ab.0` | `L1.1` |
| `S2Ab.0` | `L2.1` |
| `S3Ab.0` | `L3.1` |
| `S6Ab.0` | `L6.1` |
| `S7Ab.0` | `L7.1` |
| `S8Ab.0` | `L8.1` |

### Result: Scissors on the left (`S1`, row `C`)

| From | To | Purpose |
| --- | --- | --- |
| `Tb.1` | `S1Ca.0` | Start of the result branch |
| `S1Cb.0` | `S6Ca.0` | Scissors versus Paper |
| `S6Cb.0` | `L0.2` | Win |
| `S6Ca.1` | `S7Ca.1` | Scissors versus Rock |
| `S7Cb.1` | `L9.0` | Loss |
| `S7Ca.0` | `S8Ca.0` | Scissors versus Scissors |
| `S8Cb.0` | `L5.2` | Draw |

### Result: Rock on the left (`S2`, row `E`)

| From | To | Purpose |
| --- | --- | --- |
| `S1Ca.2` | `S2Ea.0` | Power from the result branch |
| `S2Eb.0` | `S6Ea.0` | Rock versus Paper |
| `S6Eb.0` | `L9.1` | Loss |
| `S6Ea.1` | `S7Ea.1` | Rock versus Rock |
| `S7Eb.0` | `L5.1` | Draw |
| `S7Ea.2` | `S8Ea.2` | Rock versus Scissors |
| `S8Eb.0` | `L0.1` | Win |

### Result: Paper on the left (`S3`, row `G`)

| From | To | Purpose |
| --- | --- | --- |
| `S2Ea.2` | `S3Ga.0` | Power from the result branch |
| `S3Gb.0` | `S6Ga.0` | Paper versus Paper |
| `S6Gb.0` | `L5.0` | Draw |
| `S6Ga.1` | `S7Ga.1` | Paper versus Rock |
| `S7Gb.2` | `L0.0` | Win |
| `S7Ga.0` | `S8Ga.0` | Paper versus Scissors |
| `S8Gb.1` | `L9.2` | Loss |

## 4. Try every combination

Set exactly **one** switch for each player to `y` and leave the others at `x`. Hold down `T`. Along with the two choice lamps, exactly one result lamp should light.

| Left | Right | Result lamp |
| --- | --- | --- |
| Scissors | Paper | `L0` – Win |
| Scissors | Rock | `L9` – Loss |
| Scissors | Scissors | `L5` – Draw |
| Rock | Paper | `L9` – Loss |
| Rock | Rock | `L5` – Draw |
| Rock | Scissors | `L0` – Win |
| Paper | Paper | `L5` – Draw |
| Paper | Rock | `L0` – Win |
| Paper | Scissors | `L9` – Loss |

If no result lamp lights, check `T`, the two switch positions, and the complete path from `Q` to the lamp. All lamps stay off when the button is released. Choosing none or more than one shape per player makes the result ambiguous; this circuit assumes exactly one choice per player.

Save your completed wiring in a separate project folder with `Ctrl+S`. You can compare it with the supplied [`projekte/SchereSteinPapier/wiring.lkw`](projekte/SchereSteinPapier/wiring.lkw).
