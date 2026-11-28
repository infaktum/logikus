"""Public command line entry point."""

import unittest
from unittest.mock import patch

import logikus.__init__ as entry


class CommandLineTests(unittest.TestCase):
    def test_options_are_forwarded_to_the_application(self):
        with patch.object(entry, 'run', return_value=None) as run:
            self.assertEqual(entry.main(['--skin', 'metal', '--size', '11']), 0)
        run.assert_called_once_with('metal', size=11)

    def test_nonpositive_size_is_rejected_before_starting(self):
        with patch.object(entry, 'run') as run:
            with self.assertRaises(SystemExit) as error:
                entry.main(['--size', '0'])
        self.assertEqual(error.exception.code, 2)
        run.assert_not_called()

    def test_startup_failure_returns_error_code(self):
        with patch.object(entry, 'run', side_effect=RuntimeError('display unavailable')):
            self.assertEqual(entry.main([]), 1)


if __name__ == '__main__':
    unittest.main()
