# Unit tests for the timed valve rule. These run without the pyboard.

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)

from config import config
from valve_rule import clamp_position, proportion_position, target_position


class ValveRuleTest(unittest.TestCase):
    def test_at_or_below_55_is_closed(self):
        self.assertEqual(proportion_position(55, set_temp=75), 0)
        self.assertEqual(proportion_position(25, set_temp=75), 0)
        self.assertEqual(proportion_position(54, set_temp=75), 0)

    def test_at_or_above_set_temp_is_full_open(self):
        self.assertEqual(
            proportion_position(75, set_temp=75),
            config.fau.open_travel_time,
        )
        self.assertEqual(
            proportion_position(80, set_temp=75),
            config.fau.open_travel_time,
        )

    def test_at_or_above_99_is_full_open(self):
        self.assertEqual(proportion_position(99), config.fau.open_travel_time)
        self.assertEqual(proportion_position(120), config.fau.open_travel_time)
        self.assertEqual(
            target_position(99, 99, current_position=0, two_sensor_mode=False),
            config.fau.open_travel_time,
        )

    def test_between_lower_limit_and_set_temp_opens_in_proportion(self):
        # Set temp 75. (65 - 55) / (75 - 55) * 105 = 52.5
        self.assertEqual(proportion_position(65, set_temp=75), 52.5)
        # (60 - 55) / (75 - 55) * 105 = 26.25
        self.assertEqual(proportion_position(60, set_temp=75), 26.25)

    def test_between_55_and_99_opens_in_proportion_when_set_temp_is_99(self):
        # (77 - 55) / (99 - 55) * 105 = 52.5
        self.assertEqual(proportion_position(77, set_temp=99), 52.5)
        # Midpoint 77 is halfway. 66 is a quarter of the way from 55 to 99.
        self.assertEqual(proportion_position(66, set_temp=99), 26.25)

    def test_set_temp_changes_the_valve_target(self):
        # Same measured temp, two set temps, two targets.
        low_set = target_position(65, 75, current_position=0, two_sensor_mode=False)
        high_set = target_position(65, 99, current_position=0, two_sensor_mode=False)
        self.assertEqual(low_set, 52.5)
        self.assertEqual(high_set, 23.863636363636363)
        self.assertNotEqual(low_set, high_set)

    def test_lower_limit_closes_even_if_set_temp_is_high(self):
        target = target_position(50, 90, current_position=0, two_sensor_mode=False)
        self.assertEqual(target, 0)

    def test_clamp_keeps_target_between_0_and_full_travel(self):
        self.assertEqual(clamp_position(-119.3182), 0)
        self.assertEqual(clamp_position(0), 0)
        self.assertEqual(clamp_position(105), 105)
        self.assertEqual(clamp_position(200), config.fau.open_travel_time)

    def test_room_temp_25_does_not_make_negative_target(self):
        # Live log showed NEW around -119. The new rule must stay at 0.
        target = target_position(25, 75, current_position=0, two_sensor_mode=False)
        self.assertEqual(target, 0)
        self.assertGreaterEqual(target, 0)
        self.assertLessEqual(target, config.fau.open_travel_time)

    def test_mode_1_uses_sensor_1(self):
        self.assertEqual(
            target_position(65, 75, sensor_2=90, current_position=0, two_sensor_mode=False),
            52.5,
        )

    def test_two_sensor_open_valve_uses_sensor_1(self):
        self.assertEqual(
            target_position(65, 75, sensor_2=90, current_position=10, two_sensor_mode=True),
            52.5,
        )

    def test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp(self):
        target = target_position(
            40,
            75,
            sensor_2=75,
            current_position=0,
            two_sensor_mode=True,
        )
        self.assertEqual(target, config.fau.open_travel_time)
        self.assertGreater(target, 0)

    def test_two_sensor_closed_ignores_high_sensor_1_jump(self):
        target = target_position(
            90,
            75,
            sensor_2=40,
            current_position=0,
            two_sensor_mode=True,
        )
        self.assertEqual(target, 0)


if __name__ == '__main__':
    unittest.main()
