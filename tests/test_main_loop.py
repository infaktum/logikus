"""The graphical application must shut down cleanly on a quit event."""

import importlib
import os
import unittest
from unittest.mock import patch

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')

import pygame


class MainLoopTests(unittest.TestCase):
    def test_quit_event_closes_pygame(self):
        application = importlib.import_module('logikus.main')
        with patch.object(pygame.event, 'get', return_value=[pygame.event.Event(pygame.QUIT)]):
            with self.assertRaises(SystemExit) as exit_info:
                application.main()
        self.assertIsNone(exit_info.exception.code)
        self.assertFalse(pygame.get_init())


if __name__ == '__main__':
    unittest.main()
