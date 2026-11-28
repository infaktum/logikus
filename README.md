# Logikus — The Toy Computer Emulation

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![pygame 2](https://img.shields.io/badge/pygame-2-brightgreen)](https://www.pygame.org/news)
[![License: MIT](https://img.shields.io/github/license/infaktum/logikus)](LICENSE)
[![Tests](https://github.com/infaktum/zedquest/actions/workflows/tests.yml/badge.svg)](https://github.com/infaktum/logikus/actions/workflows/tests.yml)
[![codecov](https://codecov.io/gh/infaktum/pullbox/branch/main/graph/badge.svg)](https://codecov.io/gh/infaktum/logikus)

![Logikus_Box.jpg](docs/images/banner.jpg)

The **Spielcomputer LOGIKUS** (*Toy Computer Logikus*) was an educational toy produced by the German company **Kosmos**.
It was designed to teach children the basics of logical circuits and programming-style thinking using switches, wires
and lamps. To be frank, it was neither a toy nor a computer in the modern sense (or maybe *any*
sense), but rather a simple logic puzzle device that allowed users to create and test various logical configurations.
The device featured a board with contact points, wires to connect them, and lamps that would light up based on the
connections made.

The main goal was to connect the start contact `Q` to the lamps in such a way that they would light up, demonstrating
the principles of logical operations. To call it a computer is a bit of a stretch, but it was an early educational tool
that introduced many to the concepts of logic and circuitry in a hands-on way. It was quite popular in Germany and has
since become a nostalgic item for many who grew up with it. With a price of 78 DM (Deutsche Mark) in the late 1960s, it
was a significant investment for a toy at the time, reflecting its educational value and the complexity of the device.

The Logikus is remembered fondly by many as a unique and engaging way to learn about logic and circuits...

![Mummy.png](docs/images/Mummy.png)

For more historical background see the Wikipedia article: https://de.wikipedia.org/wiki/Logikus

## Disclaimer

This is an independent project. The company KOSMOS is not affiliated with, involved in, or endorsing this project.

## Project Overview

This project is an emulation of the Logikus toy computer implemented in Python using the `pygame` library. The goal is
to reproduce the complete behavior and user interaction of the original device while providing a simple graphical
interface for experimentation.

## Key Features

- Graphical emulation using `pygame` with movable sliders, pushable button and "glowing" lamps.
- Add and remove wire connections dynamically (file-based and runtime editing).
- Keyboard and mouse controls for interacting with the board.
- Load and save wire configurations from text files (extension `.lkw` ).
- Compute electrical connectivity between the start contact `Q` and lamps; lamps turn on/off accordingly.
- Portable: runs on any system with Python 3.x and `pygame`.
- Different skins for the Logikus board (classic, metal, ...).
- Open source under the MIT license

## Requirements

- Python 3.8+
- either `pygame` (install with `pip install pygame`)
- or `pygame-ce` (install with `pip install pygame-ce`)

## Running

Start the emulator with

````
python -m logikus
````

From a fresh checkout, install the package and its dependencies with `python -m pip install -e .` first. Python 3.8 or
newer and a graphical desktop are required. Set the initial grid spacing in pixels with `python -m logikus --size 11`
(default: `15`); the value must be positive. Start in another skin with `python -m logikus --skin metal` (`classic`,
`hulk`, `metal`, and `bw` are available).

### Resize while playing

Press `+` to enlarge the board or `-` to shrink it while the game is running. Each press changes the displayed grid
spacing by **2 pixels** and resizes the window. The minimum live size is **7** and the maximum is **19**; pressing the
key again at either limit has no effect. The number-pad `+` and `-` keys work too. Your wires, switch positions, and
loaded project stay in place when the display size changes.

For example, starting with `python -m logikus --size 13`, pressing `+` twice and then `-` changes the displayed size
from **13 → 15 → 17 → 15**.

## Step-by-step user guide

### 1. Find the source, switches, and lamps

![The board and its contact holes](docs/user_guide/images/UserGuide_01.jpg)

`Q` at the upper left is the electrical source. `L0`–`L9` along the top are outputs. The ten sliders `S0`–`S9` along the
bottom are inputs; their numbers do **not** automatically correspond to lamp numbers. You create every relationship by
wiring contacts on the central patchboard. The push button `T` is another input, with contacts `Ta` and `Tb` at the
left.

The patchboard has ten slider columns and rows `A`, `B`, `C`, `D`, `E`, `F`, `G`, `H`, `I`, and `K`. Each row has
contacts on sides `a` and `b`. In its lower `x` position, a slider connects those sides in rows `B`, `D`, `F`, `H`, and
`K`. In its upper `y` position, it connects them in rows `A`, `C`, `E`, `G`, and `I`. Each slider changes five rows in
its own column at once.

### 2. Build your first switch-controlled circuit

1. If necessary, press `Ctrl+N` and confirm to clear the existing wires and return the sliders to the lower position.
2. Click a free hole beside `Q`, then a free hole on side `a` of row `B` in the first slider column (`S0`). This places
   your first wire.
3. Click a free hole on side `b` of the same row, then a free hole beside `L1`. This places the second wire.
4. With `S0` down (`x`), the `B` row connects side `a` to side `b`, completing the path from `Q` to `L1`. The lamp
   lights.
5. Click `S0` or press `1` to move it up (`y`). Row `B` opens and the lamp goes dark. Click again to restore the
   connection.

![Two wires connected through row B of the first slider](docs/user_guide/images/UserGuide_03.jpg)

![With the first slider raised, the row B circuit is open](docs/user_guide/images/UserGuide_04.jpg)

For an always-on circuit, connect `Q` directly to a lamp contact. A lamp lights whenever *any* conducting path reaches
it from `Q`.

### 3. Route and edit wires

Click an **empty contact hole** to start a wire and another **empty contact hole** to finish it. While drawing, click
empty board space to add bends. The bends snap to the grid. They only change the visible route: crossing lines do not
connect electrically unless the circuit is joined at their endpoints.

To move one end of an existing wire, click its occupied contact hole. That end becomes loose; click a different free
contact to reattach it. Right-click while drawing to remove the latest bend. When no bends remain, right-click cancels
the active wire. Canceling a detached existing wire removes it. Use the mouse wheel or press `C` while drawing to change
the active wire color; color has no electrical effect.

Hold `G` to show the alignment grid or `R` to show the active switch-contact overlay. The overlay disappears when you
release the key.

![The contact overlay makes active slider rows easier to see](docs/user_guide/images/UserGuide_05.jpg)

### 4. Try the momentary button

Wire `Ta` and `Tb` in series between `Q` and a lamp. Click and **hold** the button `T`, or hold `Space`, `T`, or `B` on
the keyboard. The contacts conduct only while held. Releasing the mouse or key opens the path again; the button is not a
toggle.

You can make an **AND** condition by placing two switch connections in series, so both must conduct. Make an **OR**
condition by building two alternative paths to the same lamp. Change one input at a time to see its effect.

### 5. Open and save a project

Move the pointer to the **upper-left edge** of the board to reveal the menu. Choose **Open** (`Ctrl+L`) and select a
**project folder**, such as [`projects/03 Dice/`](projects/03%20Dice/). Loading replaces the current wiring. Choose
**Save** (`Ctrl+S`) and select a dedicated folder to save your work. Saving to an existing project folder overwrites its
project files. **New** (`Ctrl+N`) asks for confirmation, removes all wires, and resets the sliders. **Quit** (`Ctrl+Q`)
asks for confirmation before closing.

![The menu and an example project with a custom lamp insert](docs/user_guide/images/UserGuide_09.jpg)

A project folder contains `wiring.lkw` (wire endpoints, colors, and optional bends), optionally `labels.txt`
(semicolon-separated labels), and optionally `insert.png` (a custom image for the lamp strip). The **skin, slider
positions, and button state are not saved**. Reconfigure the sliders after opening a project. You can inspect
`wiring.lkw` in a text editor, but the graphical editor is the easiest way to create valid contact IDs.

Click a lamp to choose a different insert image. Click the board's label area to choose a labels file. Both can be
stored when you save the project. Sample projects in [`projects/`](projects/) include Dice, Soccer, Animals, and
RockPaperScissors.

### 6. Inspect and capture the result

Hover over a lit lamp to highlight one of its conducting paths back to `Q`. Press `Z` to cycle board skins. Press `P` to
save `screenshot-YYYYMMDD-HHMMSS.png` in the **working directory from which you launched Logikus**. Press `L` to print
circuit information to the terminal.

![A highlighted conducting path](docs/user_guide/images/LogikusHighlight.jpg)

### Keyboard reference

| Key                                       | Action                                                           |
|-------------------------------------------|------------------------------------------------------------------|
| `1`–`9`, then `0`                         | Toggle `S0`–`S8`, then `S9`, from left to right.                 |
| Hold `Space`, `T`, or `B`                 | Hold down the momentary button.                                  |
| `Ctrl+N` / `Ctrl+L` / `Ctrl+S` / `Ctrl+Q` | New / Open / Save / Quit.                                        |
| `C` while wiring                          | Cycle the active wire color.                                     |
| Hold `G` / `R`                            | Display grid / active contacts.                                  |
| `Z`                                       | Cycle skins.                                                     |
| `+` / `-` (including keypad)              | Enlarge / shrink the board by two grid pixels, between 7 and 19. |
| `P`                                       | Save a screenshot in the working directory.                      |
| `L`                                       | Print circuit information to the terminal.                       |

The application also accepts the Meta modifier in place of Ctrl for project shortcuts.

### Troubleshooting

| Symptom                                          | Check                                                                                                           |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| A lamp stays dark                                | Verify a complete path from `Q`, the exact contact holes, the active slider rows, and whether `T` must be held. |
| A wire will not finish                           | Click a *different, free contact hole*. Empty board space adds a bend.                                          |
| The menu is not visible                          | Move the pointer to the upper-left edge of the window.                                                          |
| A project opens with unexpected switch positions | Slider positions are not saved; set them again.                                                                 |
| A screenshot is missing                          | Look in the directory where you ran `python -m logikus`.                                                        |

## The Interface

The interface consists of a graphical representation of the Logikus board, including:

- A grid of contact points where wires can be connected using the mouse
- A start contact `Q` that serves as the source of the electrical signal (`Q` stands for "Quelle", German for "source")
- Multiple lamps (`L0`,...,`L9`) that light up based on the connections made
- A row of Sliders (`S0`,...,`S9`) that can be moved up and down to change the state of the contacts (`S` actually
  stands for "Schieber", German for "slider")
- A push button `T` that can be used as an additional input (stands for "Taster", German for "button")

## The source code

### File Layout

#### Source code

All source code files are located in the `logikus` package. The main files are:

- `assets.py`- Creation of the graphics for Logikus. All graphics are generated programmatically. A skin may be chosen
  by specifying the `--skin option at startup. The default skin is the "classic" Logikus look.
- `controller.py` — input handling for keyboard and mouse.
- `logic.py` — the underlying logic for simulating the Logikus behavior. Contains the path finding algorithm for
  determining which lamps should light up based on the current wire configuration and slider/button states.
- `main.py` — main program and UI loop.
- `ui.py` — user interface components and rendering.
- `wiring.py` — functions for loading and saving wire configurations.

#### Projects

Some example projects with predefined wirings are located in the `projects` directory. Each project consists of a `.lkw`
file that defines the wire connections for that project. You can load these projects from the hidden menu in the
emulator to see different configurations and learn how they work.

#### Other Files

- `README.md` — this file.
- `LICENSE` — project license (MIT).

## License

This software is published under the MIT license. See the LICENSE file for details.

## Personal Remarks

This project was a fun and nostalgic exercise in recreating a classic educational toy. I had just bought a vintage
Logikus board on eBay and found it unfunctional. Most of the contacts did not work anymore, and the plastic had become
so brittle that repairing it was not an option. I decided to create a software emulation of the Logikus instead, as I
was looking for a small but not trivial project to dive deeper into Python programming. So I made some photos of it and
sent it to plastic heaven.

![Logikus_From_Top.jpg](docs/user_guide/images/Logikus_From_Top.jpg)

You see the Logikus with the dark hub removed, which covers the small light bulbs. You could insert transparent paper
strips for different projects. If you look closely enough, you can see the small wire which connects one pole of the
battery to all the light bulbs. The battery is located on the rear of the board in the top left corner. Its other pole
is connected to the source contact `Q`.

Based on this photo, I created the graphics for the emulation, which was a fun exercise in itself. I wanted to capture
the look and feel of the original Logikus as closely as possible, while also making it visually appealing and easy to
use on a computer screen.

### Implementing Logikus

It took me only a few hours to implement the basic logic, but - as usual - several weeks to implement the user interface
and make it look good. My first choice for the graphics was `Qt`, and I created a working emulation using `PyQt5` - the
`QLogikus`.

However, I found that `Qt` was a bit too heavy for this project, and I wanted something more lightweight and easier to
work with. That's when I decided to switch to `pygame`, and started from scratch with a new implementation. The result
is a much more responsive and visually appealing emulation that runs smoothly on a wide range of systems. Most
important, the graphics for the wiring in `Qt` was not very good. You simply have much fore freedom in `pygame` for
drawing on screen.

I wanted to stay as close as possible to the original design, while also making some improvements and adding some
features that I thought would enhance the user experience. The graphics (board, switches and so on) are all generated
programmatically, which allows for easy customization and the ability to create different skins for the board.

## Todo

- Implement history undo/redo for wire editing.
