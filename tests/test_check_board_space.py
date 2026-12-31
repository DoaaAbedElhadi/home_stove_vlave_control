# Unit tests for the board space script. These run without the pyboard.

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

import board_volume
import check_board_space as space_script
import read_board_log as log_script
from log import COMPRESS_MARK
from log import pack_log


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

    def test_read_board_log_unpacks_a_compressed_log(self):
        folder = tempfile.mkdtemp()
        text = 't=1 set=61 why=boot\n' * 30
        packed = pack_log(text)
        handle = open(os.path.join(folder, 'log.txt'), 'wb')
        handle.write(packed)
        handle.close()
        self.assertEqual(log_script.read_board_log(folder), text)
        if packed.startswith(COMPRESS_MARK):
            self.assertLess(len(packed), len(text.encode('utf-8')))

    def test_board_volume_helper_names_both_drive_names(self):
        path = os.path.join(SCRIPTS, 'board_volume.py')
        text = open(path).read()
        self.assertIn('/Volumes/PYBOARD', text)
        self.assertIn('/Volumes/PYBFLASH', text)
        self.assertTrue(callable(board_volume.board_volume))


if __name__ == '__main__':
    unittest.main()
