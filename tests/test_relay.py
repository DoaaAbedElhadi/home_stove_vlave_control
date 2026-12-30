# Unit tests for recovered relay on/off. These run without the pyboard.

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
TESTS = os.path.dirname(os.path.abspath(__file__))
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)
if TESTS not in sys.path:
    sys.path.insert(0, TESTS)

from fakes import FakePin
from relay import RELAY


class RelayTest(unittest.TestCase):
    def test_active_low_on_sets_pin_0(self):
        pin = FakePin(1)
        relay = RELAY(pin, active_low=True)
        relay.activate()
        self.assertEqual(pin.value(), 0)

    def test_active_low_off_sets_pin_1(self):
        pin = FakePin(0)
        relay = RELAY(pin, active_low=True)
        relay.deactivate()
        self.assertEqual(pin.value(), 1)


if __name__ == '__main__':
    unittest.main()
