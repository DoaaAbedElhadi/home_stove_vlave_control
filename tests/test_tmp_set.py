# Unit tests for set temperature. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)
if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fakes import FakeClock, FakeDisplay, FakePin, FakeSleep
from tmp_set import TMPSET, SetTempControl
from config import config


class SetTempFileTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, 'set_temp.txt')
        self.display = FakeDisplay()
        self.sleep = FakeSleep()

    def tearDown(self):
        self.folder.cleanup()

    def make_control(self):
        return SetTempControl(
            path=self.path,
            display=self.display,
            sleep_fn=self.sleep,
        )

    def write_file(self, text):
        handle = open(self.path, 'w')
        handle.write(text)
        handle.close()

    def read_file(self):
        handle = open(self.path, 'r')
        try:
            return handle.read()
        finally:
            handle.close()

    def test_empty_file_starts_at_75_and_blinks_3_times(self):
        self.write_file('')
        control = self.make_control()
        self.assertEqual(control.set_temp, 75)
        self.assertEqual(self.display.blink_texts(), ['75 1', '75 1', '75 1'])
        self.assertEqual(self.read_file().strip(), '75')

    def test_missing_file_starts_at_75_and_blinks_3_times(self):
        control = self.make_control()
        self.assertEqual(control.set_temp, 75)
        self.assertEqual(self.display.blink_texts(), ['75 1', '75 1', '75 1'])

    def test_saved_value_is_read_on_start(self):
        self.write_file('82\n')
        control = self.make_control()
        self.assertEqual(control.set_temp, 82)
        self.assertEqual(self.display.blink_texts(), [])
        self.assertEqual(self.display.shown[-1], '82 1')

    def test_saved_value_above_99_blinks_hi_and_returns_to_99(self):
        self.write_file('120')
        control = self.make_control()
        self.assertEqual(control.set_temp, 99)
        self.assertEqual(self.display.blink_texts(), ['HI 1', 'HI 1', 'HI 1'])
        self.assertEqual(self.read_file().strip(), '99')

    def test_saved_value_below_40_blinks_lo_and_returns_to_40(self):
        self.write_file('30')
        control = self.make_control()
        self.assertEqual(control.set_temp, 40)
        self.assertEqual(self.display.blink_texts(), ['LO 1', 'LO 1', 'LO 1'])
        self.assertEqual(self.read_file().strip(), '40')

    def test_saved_value_40_is_kept(self):
        self.write_file('40')
        control = self.make_control()
        self.assertEqual(control.set_temp, 40)
        self.assertEqual(self.display.blink_texts(), [])
        self.assertEqual(self.read_file().strip(), '40')

    def test_reload_from_file_changes_set_temp_without_blink(self):
        self.write_file('75\n')
        control = self.make_control()
        self.display.shown = []
        self.write_file('80\n')
        self.assertEqual(control.reload_from_file(), 80)
        self.assertEqual(control.set_temp, 80)
        self.assertEqual(self.display.blink_texts(), [])
        self.assertEqual(self.display.shown[-1], '80 1')


class SetTempButtonTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, 'set_temp.txt')
        handle = open(self.path, 'w')
        handle.write('75\n')
        handle.close()
        self.display = FakeDisplay()
        self.sleep = FakeSleep()
        self.plus = FakePin(0)
        self.minus = FakePin(0)
        self.clock = FakeClock()
        self.tmp = TMPSET(
            plus=self.plus,
            minus=self.minus,
            display=self.display,
            path=self.path,
            sleep_fn=self.sleep,
            start_thread=False,
            now_fn=self.clock,
        )

    def tearDown(self):
        self.folder.cleanup()

    def press_and_release(self, pin):
        pin.press()
        value = self.tmp.get_temp()
        pin.release()
        self.tmp.get_temp()
        return value

    def test_plus_raises_set_temp_and_saves(self):
        value = self.press_and_release(self.plus)
        self.assertEqual(value, 76)
        handle = open(self.path, 'r')
        saved = handle.read().strip()
        handle.close()
        self.assertEqual(saved, '76')
        self.assertEqual(self.display.shown[-1], '76 1')

    def test_minus_lowers_set_temp_and_saves(self):
        value = self.press_and_release(self.minus)
        self.assertEqual(value, 74)
        handle = open(self.path, 'r')
        saved = handle.read().strip()
        handle.close()
        self.assertEqual(saved, '74')

    def test_hold_plus_repeats_after_delay(self):
        self.plus.press()
        self.assertEqual(self.tmp.get_temp(), 76)
        self.clock.advance(0.2)
        self.assertEqual(self.tmp.get_temp(), 76)
        self.clock.advance(0.4)
        self.assertEqual(self.tmp.get_temp(), 77)
        self.clock.advance(0.2)
        self.assertEqual(self.tmp.get_temp(), 78)
        self.plus.release()
        self.tmp.get_temp()
        handle = open(self.path, 'r')
        saved = handle.read().strip()
        handle.close()
        self.assertEqual(saved, '78')

    def test_hold_minus_repeats_after_delay(self):
        self.minus.press()
        self.assertEqual(self.tmp.get_temp(), 74)
        self.clock.advance(0.6)
        self.assertEqual(self.tmp.get_temp(), 73)
        self.minus.release()
        self.tmp.get_temp()

    def test_above_99_blinks_hi_3_times_and_returns_to_99(self):
        self.tmp.control.set_temp = 99
        self.tmp.control.show_temp()
        self.display.shown = []
        value = self.press_and_release(self.plus)
        self.assertEqual(value, 99)
        self.assertEqual(self.display.blink_texts(), ['HI 1', 'HI 1', 'HI 1'])
        self.assertEqual(self.tmp.get_temp(), 99)

    def test_below_40_blinks_lo_3_times_and_returns_to_40(self):
        self.tmp.control.set_temp = 40
        self.tmp.control.show_temp()
        self.display.shown = []
        value = self.press_and_release(self.minus)
        self.assertEqual(value, 40)
        self.assertEqual(self.display.blink_texts(), ['LO 1', 'LO 1', 'LO 1'])
        self.assertEqual(self.tmp.get_temp(), 40)

    def test_set_temp_stays_between_40_and_99(self):
        self.tmp.control.set_temp = 40
        self.press_and_release(self.minus)
        self.assertEqual(self.tmp.control.set_temp, 40)
        self.tmp.control.set_temp = 99
        self.press_and_release(self.plus)
        self.assertEqual(self.tmp.control.set_temp, 99)

    def test_hi_and_lo_blink_3_times_with_half_second_gap(self):
        self.tmp.control.set_temp = 99
        self.tmp.control.show_temp()
        self.display.shown = []
        self.sleep.calls = []
        self.assertEqual(self.tmp.control.change(1), 99)
        self.assertEqual(self.display.blink_texts(), ['HI 1', 'HI 1', 'HI 1'])
        self.assertEqual(self.display.shown[0], '99 1')
        self.assertEqual(self.display.shown[1:7], ['HI 1', '', 'HI 1', '', 'HI 1', ''])
        self.assertEqual(self.sleep.calls, [0.5, 0.5, 0.5, 0.5, 0.5, 0.5])
        self.assertEqual(self.display.shown[-1], '99 1')

        self.tmp.control.set_temp = 40
        self.tmp.control.show_temp()
        self.display.shown = []
        self.sleep.calls = []
        self.assertEqual(self.tmp.control.change(-1), 40)
        self.assertEqual(self.display.blink_texts(), ['LO 1', 'LO 1', 'LO 1'])
        self.assertEqual(self.display.shown[0], '40 1')
        self.assertEqual(self.display.shown[1:7], ['LO 1', '', 'LO 1', '', 'LO 1', ''])
        self.assertEqual(self.sleep.calls, [0.5, 0.5, 0.5, 0.5, 0.5, 0.5])
        self.assertEqual(self.display.shown[-1], '40 1')


class SetTempPinTest(unittest.TestCase):
    def test_plus_minus_and_display_3_pins(self):
        self.assertEqual(TMPSET.PLUS_PIN, 'Y12')
        self.assertEqual(TMPSET.MINUS_PIN, 'Y11')
        self.assertEqual(TMPSET.DISPLAY_CLK, 'Y3')
        self.assertEqual(TMPSET.DISPLAY_DIO, 'Y4')
        self.assertEqual(config.tmp_set.plus_pin, 'Y12')
        self.assertEqual(config.tmp_set.minus_pin, 'Y11')
        self.assertEqual(config.tmp_set.display_clk, 'Y3')
        self.assertEqual(config.tmp_set.display_dio, 'Y4')
        self.assertEqual(config.tmp_set.set_temp_file, 'set_temp.txt')
        self.assertEqual(config.tmp_set.min, 40)
        self.assertEqual(config.tmp_set.max, 99)
        self.assertEqual(config.tmp_set.default, 75)
        self.assertEqual(config.tmp_set.wrn_blk_times, 3)
        self.assertEqual(config.tmp_set.wrn_blk_delay, 0.5)
        self.assertEqual(config.tmp_set.hold_delay, 0.6)
        self.assertEqual(config.tmp_set.hold_repeat, 0.2)


class SetTempDisplayTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, 'set_temp.txt')
        handle = open(self.path, 'w')
        handle.write('75\n')
        handle.close()
        self.display = FakeDisplay()
        self.sleep = FakeSleep()
        self.control = SetTempControl(
            path=self.path,
            display=self.display,
            sleep_fn=self.sleep,
        )

    def tearDown(self):
        self.folder.cleanup()

    def test_set_temp_uses_two_digits_third_off_mode_on_right(self):
        shown = self.display.shown[-1]
        self.assertEqual(shown, '75 1')
        self.assertEqual(len(shown), 4)
        self.assertEqual(shown[:2], '75')
        self.assertEqual(shown[2], ' ')
        self.assertEqual(shown[3], '1')

    def test_mode_2_shows_2_on_the_rightmost_digit(self):
        self.control.set_mode(2)
        shown = self.display.shown[-1]
        self.assertEqual(shown, '75 2')
        self.assertEqual(shown[:2], '75')
        self.assertEqual(shown[2], ' ')
        self.assertEqual(shown[3], '2')

    def test_mode_1_shows_1_on_the_rightmost_digit(self):
        self.control.set_mode(2)
        self.control.set_mode(1)
        shown = self.display.shown[-1]
        self.assertEqual(shown, '75 1')
        self.assertEqual(shown[3], '1')

    def test_hi_and_lo_keep_third_digit_off_and_mode_on_right(self):
        self.control.set_temp = 99
        self.control.change(1)
        self.assertEqual(self.display.blink_texts(), ['HI 1', 'HI 1', 'HI 1'])
        self.assertEqual(self.display.shown[-1], '99 1')
        self.control.set_mode(2)
        self.control.set_temp = 40
        self.control.change(-1)
        self.assertEqual(self.display.blink_texts()[-3:], ['LO 2', 'LO 2', 'LO 2'])
        self.assertEqual(self.display.shown[-1], '40 2')

    def test_limit_shows_set_temp_then_blinks_then_returns(self):
        self.control.set_temp = 99
        self.control.show_temp()
        self.display.shown = []
        self.control.change(1)
        self.assertEqual(self.display.shown[0], '99 1')
        self.assertEqual(self.display.blink_texts(), ['HI 1', 'HI 1', 'HI 1'])
        self.assertEqual(self.display.shown[-1], '99 1')
        hi_at = self.display.shown.index('HI 1')
        self.assertGreater(hi_at, 0)
        self.assertEqual(self.display.shown[hi_at - 1], '99 1')

        self.control.set_temp = 40
        self.control.show_temp()
        self.display.shown = []
        self.control.change(-1)
        self.assertEqual(self.display.shown[0], '40 1')
        self.assertEqual(self.display.blink_texts(), ['LO 1', 'LO 1', 'LO 1'])
        self.assertEqual(self.display.shown[-1], '40 1')
        lo_at = self.display.shown.index('LO 1')
        self.assertGreater(lo_at, 0)
        self.assertEqual(self.display.shown[lo_at - 1], '40 1')

    def test_set_temp_stays_on_when_mode_does_not_change(self):
        self.display.shown = []
        self.control.set_mode(1)
        self.control.show_temp()
        self.assertEqual(self.display.shown, [])

    def test_main_updates_green_display_mode_from_x1(self):
        path = os.path.join(CONTROLLER, 'main.py')
        handle = open(path, 'r')
        source = handle.read()
        handle.close()
        self.assertIn('from mode_switch import ModeSwitch', source)
        self.assertIn('self.tmp_set.set_mode(DISPLAY.ACTIVE_SENSORS)', source)
        self.assertIn("Pin(Pin.board.X1, Pin.IN)", source)
        self.assertNotIn('self.tmp_set.set_mode(Main.MODE.value() + 1)', source)


if __name__ == '__main__':
    unittest.main()
