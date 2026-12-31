# Unit tests for the board limit check script. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)

from config import config
import check_board_limits as check


class CheckBoardLimitsTest(unittest.TestCase):
    def test_expected_limits_are_40_and_99(self):
        self.assertEqual(check.EXPECT_MIN, 40)
        self.assertEqual(check.EXPECT_MAX, 99)
        self.assertEqual(config.tmp_set.min, 40)
        self.assertEqual(config.tmp_set.max, 99)

    def test_parse_limit_reads_min_and_max(self):
        text = (
            "config.tmp_set['max'] = 99\n"
            "config.tmp_set['min'] = 40\n"
        )
        self.assertEqual(check.parse_limit(text, 'min'), 40)
        self.assertEqual(check.parse_limit(text, 'max'), 99)

    def test_parse_set_temp_reads_saved_value(self):
        self.assertEqual(check.parse_set_temp('60\n'), 60)

    def test_main_loop_running_needs_set_and_sensor_lines(self):
        self.assertFalse(check.main_loop_running('Init display 1\n'))
        self.assertTrue(
            check.main_loop_running(
                'MAIN: SENSE 1: 25\nSET: 60\n[MAIN]:NEW=>0\n'
            )
        )

    def test_read_board_limits_from_a_fake_folder(self):
        folder = tempfile.mkdtemp()
        config_path = os.path.join(folder, 'config.py')
        set_path = os.path.join(folder, 'set_temp.txt')
        handle = open(config_path, 'w')
        handle.write(
            "config.tmp_set['max'] = 99\n"
            "config.tmp_set['min'] = 40\n"
        )
        handle.close()
        handle = open(set_path, 'w')
        handle.write('60\n')
        handle.close()
        limits = check.read_board_limits(folder)
        self.assertEqual(limits['min'], 40)
        self.assertEqual(limits['max'], 99)
        self.assertEqual(limits['set_temp'], 60)


if __name__ == '__main__':
    unittest.main()
