# Unit tests for working config. These run without the pyboard.

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)

from config import config


class ConfigTest(unittest.TestCase):
    def test_open_and_close_travel_times_are_105(self):
        self.assertEqual(config.fau.open_travel_time, 105)
        self.assertEqual(config.fau.close_travel_time, 105)

    def test_config_does_not_use_one_shared_range(self):
        self.assertFalse(hasattr(config.fau, 'range'))
        self.assertNotIn('range', config.fau)

    def test_kept_recovered_values(self):
        self.assertEqual(config.main.loop_delay, 1)
        self.assertEqual(config.main.ssr_max_val, 4095)
        self.assertEqual(config.main.max_tmp_diff, 5)
        self.assertEqual(config.tmp_set.max, 99)
        self.assertEqual(config.tmp_set.min, 40)
        self.assertEqual(config.tmp_set.wrn_blk_times, 3)
        self.assertEqual(config.tmp_set.wrn_blk_delay, 0.5)
        self.assertEqual(config.tmp_set.sample_interval, 0.2)
        self.assertEqual(config.temp_sens.fault_data, -254)
        self.assertEqual(config.temp_sens.len_array, 30)
        self.assertEqual(config.temp_sens.sample_interval, 0.25)
        self.assertGreaterEqual(config.temp_sens.sample_interval, 0.22)
        self.assertEqual(config.temp_sens.fault_data_str, '----')
        self.assertEqual(config.calc.upper_temp_delta, 5)
        self.assertEqual(config.calc.lower_temp_delta, 0)
        self.assertEqual(config.fau.lower_position, 1)
        self.assertEqual(config.fau.hold_seconds, 3)
        self.assertGreaterEqual(config.fau.hold_seconds, 3)

    def test_save_file_is_set_temp_txt(self):
        self.assertEqual(config.tmp_set.set_temp_file, 'set_temp.txt')
        self.assertFalse(hasattr(config.tmp_set, 'last_tmp_file'))

    def test_log_file_is_small_and_slow(self):
        self.assertEqual(config.log.file, 'log.txt')
        self.assertEqual(config.log.flash_dir, '/flash')
        self.assertEqual(config.log.max_bytes, 4096)
        self.assertEqual(config.log.reserve_bytes, 8192)
        self.assertEqual(config.log.interval_s, 60)
        self.assertGreaterEqual(config.log.interval_s, 30)
        self.assertLessEqual(config.log.max_bytes, 4096)
        self.assertGreaterEqual(config.log.reserve_bytes, 4096)


if __name__ == '__main__':
    unittest.main()
