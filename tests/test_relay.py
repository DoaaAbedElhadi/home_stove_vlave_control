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

    def test_close_sets_both_active_low_pins_to_0(self):
        pin_1 = FakePin(1)
        pin_2 = FakePin(1)
        relay_1 = RELAY(pin_1, active_low=True)
        relay_2 = RELAY(pin_2, active_low=True)
        relay_1.activate()
        relay_2.activate()
        self.assertEqual(pin_1.value(), 0)
        self.assertEqual(pin_2.value(), 0)

    def test_open_sets_one_active_low_pin_on_and_one_off(self):
        pin_1 = FakePin(1)
        pin_2 = FakePin(1)
        relay_1 = RELAY(pin_1, active_low=True)
        relay_2 = RELAY(pin_2, active_low=True)
        relay_2.deactivate()
        relay_1.activate()
        self.assertEqual(pin_1.value(), 0)
        self.assertEqual(pin_2.value(), 1)

    def test_hold_sets_both_active_low_pins_to_1(self):
        pin_1 = FakePin(0)
        pin_2 = FakePin(0)
        relay_1 = RELAY(pin_1, active_low=True)
        relay_2 = RELAY(pin_2, active_low=True)
        relay_1.deactivate()
        relay_2.deactivate()
        self.assertEqual(pin_1.value(), 1)
        self.assertEqual(pin_2.value(), 1)

    def test_is_on_reads_active_low_pin(self):
        pin = FakePin(1)
        relay = RELAY(pin, active_low=True)
        self.assertFalse(relay.is_on())
        relay.activate()
        self.assertTrue(relay.is_on())
        relay.deactivate()
        self.assertFalse(relay.is_on())


if __name__ == '__main__':
    unittest.main()
