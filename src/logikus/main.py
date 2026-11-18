"""
Logikus - A Python Emulation of the Logikus Puzzle Computer

MIT License

Copyright (c) 2022 Heiko Sippel

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
import argparse
import sys

import pygame

import logikus
from logikus.assets import load_icon, SIZE_PATCHBOARD
from logikus.controller import Controller, STATE_QUITTING, STATE_REDRAWING
from logikus.logic import Logic
from logikus.ui import Ui


# ------------------------------------------- Main Loop -------------------------------------------------

MIN_SIZE = 7
MAX_SIZE = 19


def changed_size(current: int, direction: int) -> int:
    """Move the displayed grid size by two pixels within the allowed range."""
    return max(MIN_SIZE, min(MAX_SIZE, current + 2 * direction))


def display_board(screen: pygame.Surface, surface: pygame.Surface) -> None:
    """Draw the logical board at the current window size."""
    if screen.get_size() == surface.get_size():
        screen.blit(surface, (0, 0))
    else:
        pygame.transform.scale(surface, screen.get_size(), screen)
    pygame.display.flip()


def logical_mouse_event(event: pygame.event.Event, logical_size: int, display_size: int) -> pygame.event.Event:
    """Convert mouse coordinates from the resized window to board coordinates."""
    attributes = event.dict.copy()
    attributes['pos'] = tuple(value * logical_size // display_size for value in event.pos)
    if 'rel' in attributes:
        attributes['rel'] = tuple(round(value * logical_size / display_size) for value in event.rel)
    return pygame.event.Event(event.type, attributes)


def main(skin: str = "classic"):
    pygame.init()

    pygame.display.set_caption("Spielcomputer LOGIKUS®")
    logical_size = logikus.grid_size
    display_size = logical_size
    screen = pygame.display.set_mode(SIZE_PATCHBOARD)
    icon = load_icon()
    if icon is not None:
        pygame.display.set_icon(icon)

    surface = pygame.Surface(SIZE_PATCHBOARD, pygame.SRCALPHA)
    logic = Logic()
    ui = Ui(surface, skin=skin, logic=logic)

    ui.draw()

    display_board(screen, surface)

    controller = Controller(surface, ui, logic)
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            else:
                if event.type == pygame.KEYDOWN:
                    typed = getattr(event, 'unicode', '')
                    if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or typed == '+':
                        new_size = changed_size(display_size, 1)
                        resize_key = True
                    elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or typed == '-':
                        new_size = changed_size(display_size, -1)
                        resize_key = True
                    else:
                        new_size = display_size
                        resize_key = False
                    if new_size != display_size:
                        display_size = new_size
                        screen = pygame.display.set_mode((77 * display_size, 62 * display_size))
                        display_board(screen, surface)
                    if resize_key:
                        continue
                if event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.MOUSEMOTION):
                    event = logical_mouse_event(event, logical_size, display_size)
                state = controller.handle_event(event)
                if state == STATE_QUITTING:
                    pygame.quit()
                    sys.exit()
                if state == STATE_REDRAWING:
                    ui.update()
                    ui.draw()

                    display_board(screen, surface)
        clock.tick(30)


# ------------------------------------------- Entry Point for exe file  ----------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Start Logikus with selectable skin")
    parser.add_argument(
        "--skin",
        default="classic",
        choices=['classic', 'hulk', 'metal', 'bw'],
        help="Skin name (default: classic)"
    )
    parser.add_argument("--size", type=int, default=13, help="Grid size in pixels (default: 13)")
    args = parser.parse_args()

    main(args.skin)
