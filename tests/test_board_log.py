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
from log import pack_log
from log import trim_text
from log import unpack_log
from log import usb_host_connected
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
            free_fn=lambda: None,
        )

    def read_log(self, board_log):
        handle = open(board_log.path, 'rb')
        try:
            return unpack_log(handle.read())
        finally:
            handle.close()

    def stored_size(self, board_log):
        return os.path.getsize(board_log.path)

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
        self.assertLessEqual(self.stored_size(board_log), 120)
        self.assertLessEqual(len(text), 120)
        self.assertIn('why=', text)
        self.assertNotIn('s1=20 ', text)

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
        self.assertIn('Write the log in that case', text)
        self.assertIn('USB power alone is not a USB host', text)
        self.assertIn('/flash/log.txt', text)
        self.assertIn('Do not write the live log on the iMac', text)
        self.assertIn('Save only new log lines and errors', text)
        self.assertIn('Compress the stored log only when that saves space', text)
        self.assertIn('Keep a free-space reserve', text)
        self.assertIn('The reserve must leave room for a log write after main.ok is on the board.', text)

    def test_default_log_path_stays_off_the_imac_live_run(self):
        path = board_log_path()
        self.assertTrue(path.endswith('log.txt'))
        self.assertNotIn('/Users/', path)
        self.assertNotIn('Macintosh', path)

    def test_usb_host_skips_flash_writes(self):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'log.txt')
        board_log = BoardLog(
            path=path,
            clock_fn=FakeClock(100),
            usb_fn=lambda: True,
        )
        self.assertFalse(board_log.write_file_sizes())
        self.assertFalse(board_log.maybe_write(61, 24, 21, 0, True, True))
        self.assertFalse(board_log.write_error('sensor fail'))
        self.assertFalse(os.path.exists(path))

    def test_usb_power_only_writes_the_log(self):
        board_log = self.make_log()
        self.assertTrue(board_log.write_file_sizes())
        self.assertTrue(board_log.maybe_write(61, 24, 21, 0, True, True))
        self.assertTrue(board_log.write_error('sensor fail'))
        text = self.read_log(board_log)
        self.assertIn('why=file', text)
        self.assertIn('why=boot', text)
        self.assertIn('why=error', text)
        self.assertLessEqual(self.stored_size(board_log), config.log.max_bytes)

    def test_usb_vbus_alone_is_not_a_host(self):
        import types

        class FakeVcp():
            def __init__(self, connected):
                self.connected = connected

            def isconnected(self):
                return self.connected

        class FakePin():
            board = types.SimpleNamespace(USB_VBUS='USB_VBUS')
            IN = 0

            def __init__(self, pin, mode):
                self.pin = pin
                self.mode = mode

            def value(self):
                return 1

        fake_pyb = types.SimpleNamespace()
        fake_pyb.USB_VCP = lambda: FakeVcp(False)
        fake_pyb.Pin = FakePin
        old = sys.modules.get('pyb')
        sys.modules['pyb'] = fake_pyb
        try:
            self.assertFalse(usb_host_connected())
            fake_pyb.USB_VCP = lambda: FakeVcp(True)
            self.assertTrue(usb_host_connected())
        finally:
            if old is None:
                sys.modules.pop('pyb', None)
            else:
                sys.modules['pyb'] = old

    def test_error_line_is_saved(self):
        board_log = self.make_log()
        self.assertTrue(board_log.write_error('sensor fail'))
        text = self.read_log(board_log)
        self.assertIn('err=sensor fail', text)
        self.assertIn('why=error', text)

    def test_low_flash_skips_the_write(self):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'log.txt')
        board_log = BoardLog(
            path=path,
            clock_fn=FakeClock(100),
            usb_fn=lambda: False,
            reserve_bytes=8192,
            free_fn=lambda: 100,
        )
        self.assertFalse(board_log.maybe_write(61, 24, 21, 0, True, True))
        self.assertFalse(os.path.exists(path))

    def test_compress_is_used_only_when_smaller(self):
        short = 'a\n'
        packed_short = pack_log(short)
        self.assertEqual(unpack_log(packed_short), short)
        long_text = ('t=1 set=61 s1=24 s2=21 tgt=0 r1=on r2=on why=interval\n' * 40)
        packed_long = pack_log(long_text)
        self.assertEqual(unpack_log(packed_long), long_text)
        self.assertLessEqual(len(packed_long), len(long_text.encode('utf-8')))

    def test_cut_main_file_is_not_complete(self):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'main.py')
        full = open(os.path.join(CONTROLLER, 'main.py'), 'r').read()
        handle = open(path, 'w')
        handle.write(full[:5120])
        handle.close()
        cut = open(path).read()
        self.assertFalse(cut.rstrip().endswith('# MAIN_FILE_END'))
        full_text = open(os.path.join(CONTROLLER, 'main.py')).read()
        self.assertTrue(full_text.rstrip().endswith('# MAIN_FILE_END'))

    def test_boot_prints_when_main_is_cut(self):
        text = open(os.path.join(ROOT, 'boot.py')).read()
        self.assertIn('BOOT: main.py cut', text)
        self.assertIn('A USB read error must not stop boot.py', text)
        self.assertIn('# MAIN_FILE_END', text)
        self.assertIn('main.ok', text)
        self.assertIn('BOOT: refuse short main.py', text)
        main_text = open(os.path.join(CONTROLLER, 'main.py')).read()
        self.assertTrue(main_text.rstrip().endswith('# MAIN_FILE_END'))
        self.assertIn('self.log.write_error(', main_text)


if __name__ == '__main__':
    unittest.main()
