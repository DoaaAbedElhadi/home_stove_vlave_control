# Unit tests for the working TM1637 show path. These run without the pyboard.
# Recovered tm1637.py stays unchanged.

import os
import sys
import time
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)


def _install_tm1637_fakes():
    if 'micropython' not in sys.modules:
        micropython = types.ModuleType('micropython')
        micropython.const = lambda value: value
        sys.modules['micropython'] = micropython
    if 'machine' not in sys.modules:
        machine = types.ModuleType('machine')

        class Pin:
            OUT = 0
            IN = 1
            board = None

            def __init__(self, *args, **kwargs):
                self._value = 0

            def init(self, *args, **kwargs):
                return None

            def __call__(self, value=None):
                if value is None:
                    return self._value
                self._value = value
                return None

        machine.Pin = Pin
        sys.modules['machine'] = machine
    if not hasattr(time, 'sleep_us'):
        time.sleep_us = lambda microseconds: None
    if not hasattr(time, 'sleep_ms'):
        time.sleep_ms = lambda milliseconds: None


_install_tm1637_fakes()
from tm1637 import TM1637


class ProbeDisplay(TM1637):
    """TM1637 with no board pins. Records each write."""

    def __init__(self):
        self.writes = []

    def write(self, segments, pos=0):
        self.writes.append([int(value) for value in segments])


class Tm1637ShowTest(unittest.TestCase):
    def setUp(self):
        self.display = ProbeDisplay()

    def blank_segments(self):
        return [int(value) for value in self.display.encode_string('    ')]

    def test_show_blank_clears_all_4_digits(self):
        self.display.show('')
        self.assertGreaterEqual(len(self.display.writes), 1)
        self.assertEqual(self.display.writes[-1], self.blank_segments())
        self.assertEqual(len(self.display.writes[-1]), 4)

    def test_show_lo_writes_lo_without_blank_first(self):
        self.display.show('LO')
        self.assertEqual(len(self.display.writes), 1)
        shown = self.display.writes[-1]
        expected = [int(value) for value in self.display.encode_string('LO  ')]
        self.assertEqual(shown, expected)
        self.assertEqual(shown[0], self.display.encode_char('L'))
        self.assertEqual(shown[1], self.display.encode_char('O'))
        self.assertNotEqual(shown, self.blank_segments())

    def test_show_set_temp_leaves_third_digit_off_and_mode_on_right(self):
        self.display.show('75 1')
        shown = self.display.writes[-1]
        expected = [int(value) for value in self.display.encode_string('75 1')]
        self.assertEqual(shown, expected)
        self.assertEqual(shown[0], self.display.encode_char('7'))
        self.assertEqual(shown[1], self.display.encode_char('5'))
        self.assertEqual(shown[2], self.display.encode_char(' '))
        self.assertEqual(shown[3], self.display.encode_char('1'))

        self.display.writes = []
        self.display.show('75 2')
        shown = self.display.writes[-1]
        self.assertEqual(shown[2], self.display.encode_char(' '))
        self.assertEqual(shown[3], self.display.encode_char('2'))

    def test_show_hi_writes_hi_without_blank_first(self):
        self.display.show('HI')
        self.assertEqual(len(self.display.writes), 1)
        shown = self.display.writes[-1]
        expected = [int(value) for value in self.display.encode_string('HI  ')]
        self.assertEqual(shown, expected)
        self.assertEqual(shown[0], self.display.encode_char('H'))
        self.assertEqual(shown[1], self.display.encode_char('I'))
        self.assertNotEqual(shown, self.blank_segments())

    def test_show_does_not_blank_before_a_refresh(self):
        self.display.show('75 1')
        self.display.writes = []
        self.display.show('75 1')
        self.assertEqual(len(self.display.writes), 1)
        self.assertNotEqual(self.display.writes[0], self.blank_segments())

    def test_working_tm1637_is_not_the_recovered_copy(self):
        working = os.path.join(CONTROLLER, 'tm1637.py')
        recovered = os.path.join(ROOT, 'recovered-pyboard', 'tm1637.py')
        working_text = open(working, 'r').read()
        recovered_text = open(recovered, 'r').read()
        self.assertNotEqual(working_text, recovered_text)
        self.assertIn("text = '    ' if not string else string", working_text)
        self.assertIn('self.write(segments[:4])', working_text)
        self.assertNotIn("self.show('')", working_text)
        self.assertIn('segments = self.encode_string(string)', recovered_text)


if __name__ == '__main__':
    unittest.main()
