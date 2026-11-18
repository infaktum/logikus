"""Live board resizing must preserve the logical pointer position."""

import os
import unittest

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')

import pygame

from logikus.main import changed_size, logical_mouse_event


class LiveResizeTests(unittest.TestCase):
    def test_size_steps_and_limits(self):
        self.assertEqual([changed_size(size, 1) for size in (7, 13, 17, 19)],
                         [9, 15, 19, 19])
        self.assertEqual([changed_size(size, -1) for size in (7, 9, 13, 19)],
                         [7, 7, 11, 17])

    def test_mouse_coordinates_track_display_size(self):
        original = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(770, 620), button=1)
        mapped = logical_mouse_event(original, logical_size=13, display_size=10)
        self.assertEqual(mapped.pos, (1001, 806))
        self.assertEqual(mapped.button, 1)
        self.assertEqual(original.pos, (770, 620))


if __name__ == '__main__':
    unittest.main()
