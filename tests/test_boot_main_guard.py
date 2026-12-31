# Unit tests for the boot.py main.py guard. These run without the pyboard.

import os
import sys
import tempfile
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
BOOT = os.path.join(ROOT, 'boot.py')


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
        return 0


def load_boot(usb_connected):
    # Run boot.py against the current folder, with a fake pyb module.
    state = {'main': 'main.py'}

    def pyb_main(name=None):
        if name is None:
            return state['main']
        state['main'] = name
        return name

    pyb = types.ModuleType('pyb')
    pyb.main = pyb_main
    pyb.usb_mode = lambda mode: mode
    pyb.USB_VCP = lambda: FakeVcp(usb_connected)
    pyb.Pin = FakePin
    sys.modules['pyb'] = pyb
    text = open(BOOT).read()
    exec(compile(text, BOOT, 'exec'), {})
    return state


def write_bytes(path, data):
    handle = open(path, 'wb')
    handle.write(data)
    handle.close()


class BootMainGuardTest(unittest.TestCase):
    def setUp(self):
        self.old_cwd = os.getcwd()
        self.board = tempfile.mkdtemp()
        os.chdir(self.board)
        self.full = open(os.path.join(CONTROLLER, 'main.py'), 'rb').read()

    def tearDown(self):
        os.chdir(self.old_cwd)

    def test_good_main_keeps_running_and_saves_copy_when_usb_is_off(self):
        write_bytes('main.py', self.full)
        state = load_boot(usb_connected=False)
        self.assertEqual(state['main'], 'main.py')
        self.assertEqual(open('main.ok', 'rb').read(), self.full)

    def test_usb_read_path_does_not_write_main_ok(self):
        write_bytes('main.py', self.full)
        state = load_boot(usb_connected=True)
        self.assertEqual(state['main'], 'main.py')
        self.assertFalse(os.path.exists('main.ok'))

    def test_short_main_restores_from_main_ok_when_usb_is_off(self):
        write_bytes('main.py', self.full[:5120])
        write_bytes('main.ok', self.full)
        state = load_boot(usb_connected=False)
        self.assertEqual(open('main.py', 'rb').read(), self.full)
        self.assertEqual(state['main'], 'main.py')

    def test_short_main_is_refused_when_usb_is_on(self):
        write_bytes('main.py', self.full[:5120])
        write_bytes('main.ok', self.full)
        state = load_boot(usb_connected=True)
        self.assertEqual(open('main.py', 'rb').read(), self.full[:5120])
        self.assertEqual(state['main'], 'no_main.py')

    def test_short_main_is_refused_when_no_good_copy(self):
        write_bytes('main.py', self.full[:5120])
        state = load_boot(usb_connected=False)
        self.assertEqual(state['main'], 'no_main.py')

    def test_usb_power_alone_still_restores_short_main(self):
        # USB_VBUS can be high from USB power. That is not a USB host.
        write_bytes('main.py', self.full[:5120])
        write_bytes('main.ok', self.full)
        state = load_boot(usb_connected=False)
        self.assertEqual(open('main.py', 'rb').read(), self.full)
        self.assertEqual(state['main'], 'main.py')
        text = open(BOOT).read()
        self.assertNotIn('pyb.Pin.board.USB_VBUS', text)
        self.assertIn('USB_VCP().isconnected()', text)
        self.assertIn('usb_host_connected()', text)
        self.assertIn('restore_main()', text)


if __name__ == '__main__':
    unittest.main()
