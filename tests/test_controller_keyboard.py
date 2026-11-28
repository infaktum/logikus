"""Keyboard controls should change the board state without a display server."""

import unittest
from unittest.mock import Mock, patch

import pygame

from logikus.controller import Controller
from logikus.logic import Logic, OFF, ON
from logikus.ui import STATE_IDLE, STATE_REDRAWING


class KeyboardControllerTests(unittest.TestCase):
    def setUp(self):
        self.logic = Logic()
        self.ui = Mock()
        self.ui.mode = 0
        self.controller = Controller(pygame.Surface((1, 1)), self.ui, self.logic)

    def key(self, kind, key, mod=0):
        return self.controller.handle_event(pygame.event.Event(kind, key=key, mod=mod))

    def test_number_keys_toggle_corresponding_sliders(self):
        self.assertEqual(self.key(pygame.KEYDOWN, pygame.K_1), STATE_REDRAWING)
        self.assertEqual(self.logic.sliders['S0'].position, 'y')
        self.assertEqual(self.key(pygame.KEYDOWN, pygame.K_0), STATE_REDRAWING)
        self.assertEqual(self.logic.sliders['S9'].position, 'y')
        self.assertEqual(self.key(pygame.KEYUP, pygame.K_1), STATE_IDLE)
        self.assertEqual(self.logic.sliders['S0'].position, 'y')

    def test_button_remains_pressed_until_all_keys_are_released(self):
        self.assertEqual(self.key(pygame.KEYDOWN, pygame.K_SPACE), STATE_REDRAWING)
        self.key(pygame.KEYDOWN, pygame.K_t)
        self.assertEqual(self.logic.button.state, ON)
        self.key(pygame.KEYUP, pygame.K_SPACE)
        self.assertEqual(self.logic.button.state, ON)
        self.key(pygame.KEYUP, pygame.K_t)
        self.assertEqual(self.logic.button.state, OFF)
        self.assertEqual(self.key(pygame.KEYUP, pygame.K_t), STATE_IDLE)

    def test_visibility_keys_follow_press_and_release(self):
        for key, attribute in ((pygame.K_g, 'grid_visible'),
                               (pygame.K_r, 'contacts_visible')):
            with self.subTest(attribute=attribute):
                self.assertEqual(self.key(pygame.KEYDOWN, key), STATE_REDRAWING)
                self.assertTrue(getattr(self.ui, attribute))
                self.assertEqual(self.key(pygame.KEYUP, key), STATE_REDRAWING)
                self.assertFalse(getattr(self.ui, attribute))

    def test_skin_and_screenshot_shortcuts(self):
        self.assertEqual(self.key(pygame.KEYDOWN, pygame.K_z), STATE_REDRAWING)
        self.ui.cycle_skin.assert_called_once_with()
        self.assertEqual(self.key(pygame.KEYDOWN, pygame.K_p), STATE_IDLE)
        self.ui.screenshot.assert_called_once_with()

    def test_control_shortcuts_dispatch_only_on_keydown(self):
        with patch.object(self.controller, 'do_save_project', return_value=STATE_REDRAWING) as save:
            self.assertEqual(self.key(pygame.KEYDOWN, pygame.K_s, pygame.KMOD_CTRL), STATE_REDRAWING)
            self.assertEqual(self.key(pygame.KEYUP, pygame.K_s, pygame.KMOD_CTRL), STATE_IDLE)
            save.assert_called_once_with()


if __name__ == '__main__':
    unittest.main()
