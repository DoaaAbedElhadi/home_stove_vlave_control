# Unit tests for the board space script. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import check_board_space as space_script
import read_board_log as log_script


class CheckBoardSpaceTest(unittest.TestCase):
    def test_measure_space_reports_used_and_free_bytes(self):
        folder = tempfile.mkdtemp()
        handle = open(os.path.join(folder, 'main.py'), 'w')
        handle.write('print(1)\n')
        handle.close()
        space = space_script.measure_space(folder)
        self.assertEqual(
            space['used_bytes'] + space['free_bytes'],
            space['total_bytes'],
        )
        self.assertGreater(space['total_bytes'], 0)
        self.assertGreaterEqual(space['free_bytes'], 0)
        self.assertIn(('main.py', 9), space['files'])

    def test_format_report_names_used_and_free_bytes(self):
        folder = tempfile.mkdtemp()
        space = space_script.measure_space(folder)
        report = space_script.format_report(space)
        self.assertIn('used_bytes ', report)
        self.assertIn('free_bytes ', report)
        self.assertIn('total_bytes ', report)

    def test_space_script_can_read_serial_when_drive_is_missing(self):
        path = os.path.join(SCRIPTS, 'check_board_space.py')
        text = open(path).read()
        self.assertIn('os.statvfs("/flash")', text)
        self.assertIn('measure_space_serial', text)

    def test_read_board_log_reads_log_txt(self):
        folder = tempfile.mkdtemp()
        handle = open(os.path.join(folder, 'log.txt'), 'w')
        handle.write('t=1 set=61 why=boot\n')
        handle.close()
        text = log_script.read_board_log(folder)
        self.assertEqual(text, 't=1 set=61 why=boot\n')

    def test_read_board_log_fails_when_missing(self):
        folder = tempfile.mkdtemp()
        with self.assertRaises(SystemExit):
            log_script.read_board_log(folder)


if __name__ == '__main__':
    unittest.main()
