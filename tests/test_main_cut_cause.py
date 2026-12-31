# Unit tests for the main.py cut evidence script. These run without the pyboard.

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import check_main_cut_cause as cause


class MainCutCauseTest(unittest.TestCase):
    def test_5120_is_ten_flash_blocks(self):
        self.assertEqual(cause.BLOCK, 512)
        self.assertEqual(5120 % cause.BLOCK, 0)
        self.assertEqual(5120 // cause.BLOCK, 10)

    def test_truncated_backup_is_prefix_of_full_file(self):
        report = cause.collect(board=os.path.join(ROOT, 'missing-board'))
        self.assertTrue(report['cut_is_whole_blocks'])
        if report['truncated_backup'] is None:
            self.skipTest('truncated backup is not on this computer')
        self.assertEqual(report['truncated_backup']['size'], 5120)
        self.assertTrue(report['truncated_is_prefix'])
        self.assertFalse(report['controller_writes_main'])
        self.assertFalse(report['copy_script']['removes_before_write'])
        self.assertTrue(report['copy_script']['checks_space_before_write'])
        self.assertTrue(report['copy_script']['restores_main_from_ok'])
        text = cause.format_report(report)
        self.assertIn('cause proven no', text)
        self.assertIn('unknown exact event that cut main.py', text)


if __name__ == '__main__':
    unittest.main()
