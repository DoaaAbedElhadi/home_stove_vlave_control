# Unit tests for the 3-state mode switch. These run without the pyboard.

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)

from mode_switch import STABLE_READS, ModeSwitch


MAIN_PATH = os.path.join(CONTROLLER, 'main.py')


class ModeSwitchTest(unittest.TestCase):
    def test_no_latest_mode_starts_at_mode_1(self):
        switch = ModeSwitch()
        self.assertEqual(switch.mode, 1)

    def test_stable_pin_0_is_mode_1(self):
        switch = ModeSwitch()
        mode = 1
        for _ in range(STABLE_READS):
            mode = switch.update(0)
        self.assertEqual(mode, 1)

    def test_stable_pin_1_becomes_mode_2(self):
        switch = ModeSwitch()
        mode = 1
        for _ in range(STABLE_READS):
            mode = switch.update(1)
        self.assertEqual(mode, 2)

    def test_middle_keeps_latest_stable_mode_1(self):
        switch = ModeSwitch()
        for _ in range(STABLE_READS):
            switch.update(0)
        self.assertEqual(switch.mode, 1)
        # Middle keeps switching between the two pin values.
        modes = []
        for pin_value in (0, 1, 0, 1, 1, 0, 1, 0):
            modes.append(switch.update(pin_value))
        self.assertEqual(modes, [1, 1, 1, 1, 1, 1, 1, 1])
        self.assertEqual(switch.mode, 1)

    def test_middle_keeps_latest_stable_mode_2(self):
        switch = ModeSwitch()
        for _ in range(STABLE_READS):
            switch.update(1)
        self.assertEqual(switch.mode, 2)
        modes = []
        for pin_value in (1, 0, 1, 0, 0, 1, 0, 1):
            modes.append(switch.update(pin_value))
        self.assertEqual(modes, [2, 2, 2, 2, 2, 2, 2, 2])
        self.assertEqual(switch.mode, 2)

    def test_middle_mixed_samples_keep_latest_mode(self):
        switch = ModeSwitch()
        for _ in range(STABLE_READS):
            switch.update_samples([1, 1, 1])
        self.assertEqual(switch.mode, 2)
        self.assertEqual(switch.update_samples([1, 0, 1]), 2)
        self.assertEqual(switch.update_samples([0, 1, 0]), 2)
        self.assertEqual(switch.mode, 2)

    def test_middle_with_no_latest_mode_uses_mode_1(self):
        switch = ModeSwitch()
        self.assertEqual(switch.update_samples([0, 1, 0]), 1)
        self.assertEqual(switch.update(1), 1)
        self.assertEqual(switch.update(0), 1)
        self.assertEqual(switch.mode, 1)

    def test_main_uses_mode_switch_hold(self):
        handle = open(MAIN_PATH, 'r')
        source = handle.read()
        handle.close()
        self.assertIn('from mode_switch import ModeSwitch', source)
        self.assertIn('self.mode_switch = ModeSwitch()', source)
        self.assertIn('update_samples', source)
        self.assertNotIn('mode = Main.MODE.value()', source)


if __name__ == '__main__':
    unittest.main()