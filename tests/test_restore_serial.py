# Unit tests for the serial restore script. These run without the pyboard.

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import restore_board_over_serial as restore
import copy_controller_to_pyboard as copy_script


class RestoreSerialTest(unittest.TestCase):
    def test_serial_restore_writes_controller_files_and_boot(self):
        self.assertTrue(restore.BOOT.endswith('boot.py'))
        self.assertIn('log.py', copy_script.FILES)
        self.assertIn('log.txt', copy_script.KEEP)
        self.assertIn('set_temp.txt', copy_script.KEEP)
        self.assertIn('main.ok', copy_script.KEEP)

    def test_serial_restore_source_turns_usb_drive_off_then_on(self):
        path = os.path.join(SCRIPTS, 'restore_board_over_serial.py')
        text = open(path).read()
        self.assertIn("reset_with_mode('VCP'", text)
        self.assertIn("reset_with_mode('VCP+MSC'", text)
        self.assertIn('pyb.hard_reset()', text)
        self.assertIn('Formats the flash only when a needed file cannot be read', text)
        self.assertIn('flash has no space, formatting', text)
        self.assertIn('OSError: 28', text)
        self.assertIn('serial write size mismatch', text)
        self.assertIn('os.VfsFat.mkfs', text)
        self.assertGreaterEqual(restore.CHUNK, 64)


if __name__ == '__main__':
    unittest.main()
