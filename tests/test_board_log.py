# Unit tests for the small board log. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
TESTS = os.path.dirname(os.path.abspath(__file__))
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)
if TESTS not in sys.path:
    sys.path.insert(0, TESTS)

from fakes import FakeClock
from log import BoardLog
from log import board_log_path
from log import trim_text
from config import config


class BoardLogTest(unittest.TestCase):
    def make_log(self, max_bytes=None, interval_s=None):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'log.txt')
        self.clock = FakeClock(100)
        return BoardLog(
            path=path,
            max_bytes=config.log.max_bytes if max_bytes is None else max_bytes,
            interval_s=(
                config.log.interval_s if interval_s is None else interval_s
            ),
            clock_fn=self.clock,
            usb_fn=lambda: False,
        )

    def read_log(self, board_log):
        handle = open(board_log.path, 'r')
        try:
            return handle.read()
        finally:
            handle.close()

    def test_first_write_is_boot_and_has_needed_values(self):
        board_log = self.make_log()
        wrote = board_log.maybe_write(61, 24, 21, 0, True, True)
        self.assertTrue(wrote)
        text = self.read_log(board_log)
        self.assertIn('set=61', text)
        self.assertIn('s1=24', text)
        self.assertIn('s2=21', text)
        self.assertIn('tgt=0', text)
        self.assertIn('r1=on', text)
        self.assertIn('r2=on', text)
        self.assertIn('why=boot', text)

    def test_same_values_do_not_write_every_loop(self):
        board_log = self.make_log()
        board_log.maybe_write(61, 24, 21, 0, True, True)
        self.clock.advance(1)
        wrote = board_log.maybe_write(61, 24, 21, 0, True, True)
        self.assertFalse(wrote)
        lines = [line for line in self.read_log(board_log).splitlines() if line]
        self.assertEqual(len(lines), 1)

    def test_change_writes_a_new_line(self):
        board_log = self.make_log()
        board_log.maybe_write(61, 24, 21, 0, True, True)
        self.clock.advance(1)
        wrote = board_log.maybe_write(61, 25, 21, 0, True, True)
        self.assertTrue(wrote)
        text = self.read_log(board_log)
        self.assertIn('s1=25', text)
        self.assertIn('why=change', text)

    def test_interval_writes_when_values_stay_the_same(self):
        board_log = self.make_log(interval_s=60)
        board_log.maybe_write(61, 24, 21, 0, True, True)
        self.clock.advance(60)
        wrote = board_log.maybe_write(61, 24, 21, 0, True, True)
        self.assertTrue(wrote)
        self.assertIn('why=interval', self.read_log(board_log))

    def test_file_size_line_is_written_on_start(self):
        board_log = self.make_log()
        self.assertTrue(board_log.write_file_sizes())
        text = self.read_log(board_log)
        self.assertIn('boot.py=', text)
        self.assertIn('main.py=', text)
        self.assertIn('why=file', text)

    def test_log_stays_under_the_size_cap(self):
        board_log = self.make_log(max_bytes=120, interval_s=1)
        count = 0
        while count < 20:
            board_log.maybe_write(61, 20 + count, 21, 0, True, True)
            self.clock.advance(1)
            count += 1
        text = self.read_log(board_log)
        self.assertLessEqual(len(text), 120)
        self.assertIn('why=', text)

    def test_trim_keeps_newest_lines(self):
        text = 'old line\nnew line\n'
        trimmed = trim_text(text, 10)
        self.assertLessEqual(len(trimmed), 10)
        self.assertIn('new', trimmed)

    def test_main_writes_the_log_after_positioning(self):
        path = os.path.join(CONTROLLER, 'main.py')
        text = open(path).read()
        self.assertIn('from log import BoardLog', text)
        self.assertIn('self.log.write_file_sizes()', text)
        self.assertIn('self.log.maybe_write(', text)
        pos = text.find('self.fau.positioning(new_position)')
        log_at = text.find('self.log.maybe_write(')
        self.assertGreater(pos, 0)
        self.assertGreater(log_at, pos)

    def test_log_source_does_not_write_every_loop(self):
        path = os.path.join(CONTROLLER, 'log.py')
        text = open(path).read()
        self.assertIn('Do not write every main loop', text)
        self.assertIn('interval_s', text)
        self.assertIn('max_bytes', text)
        self.assertIn('why=file', text)
        self.assertIn('Do not write flash while USB is connected', text)
        self.assertIn('/flash/log.txt', text)
        self.assertIn('Do not write the live log on the iMac', text)

    def test_default_log_path_stays_off_the_imac_live_run(self):
        path = board_log_path()
        self.assertTrue(path.endswith('log.txt'))
        self.assertNotIn('/Users/', path)
        self.assertNotIn('Macintosh', path)

    def test_usb_connected_skips_flash_writes(self):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'log.txt')
        board_log = BoardLog(
            path=path,
            clock_fn=FakeClock(100),
            usb_fn=lambda: True,
        )
        self.assertFalse(board_log.write_file_sizes())
        self.assertFalse(board_log.maybe_write(61, 24, 21, 0, True, True))
        self.assertFalse(os.path.exists(path))


if __name__ == '__main__':
    unittest.main()
