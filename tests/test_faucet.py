# Unit tests for valve travel names. These run without the pyboard.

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

from fakes import FakeRelay, FakeSleep
from faucet import FAU
from config import config


class FaucetTravelTest(unittest.TestCase):
    def make_fau(self, close_on_start=True):
        self.relay_1 = FakeRelay()
        self.relay_2 = FakeRelay()
        self.sleep = FakeSleep()
        return FAU(
            relay_1=self.relay_1,
            relay_2=self.relay_2,
            sleep_fn=self.sleep,
            close_on_start=close_on_start,
        )

    def test_start_close_uses_close_travel_time(self):
        self.make_fau(close_on_start=True)
        self.assertEqual(self.sleep.calls, [config.fau.close_travel_time])
        self.assertEqual(self.sleep.calls, [105])

    def test_open_move_uses_open_travel_time_limit(self):
        fau = self.make_fau(close_on_start=False)
        fau.positioning(200)
        self.assertEqual(fau.get_current_position(), config.fau.open_travel_time)
        self.assertEqual(self.sleep.calls, [105])

    def test_close_move_uses_close_travel_time(self):
        fau = self.make_fau(close_on_start=False)
        fau.current_position = 40
        fau.positioning(10)
        self.assertEqual(fau.get_current_position(), 10)
        self.assertEqual(self.sleep.calls, [30])

    def test_negative_target_clamps_to_zero(self):
        fau = self.make_fau(close_on_start=False)
        fau.current_position = 20
        fau.positioning(-119.3182)
        self.assertEqual(fau.get_current_position(), 0)
        self.assertGreaterEqual(fau.get_current_position(), 0)

    def test_faucet_source_uses_two_travel_names(self):
        path = os.path.join(CONTROLLER, 'faucet.py')
        handle = open(path, 'r')
        text = handle.read()
        handle.close()
        self.assertIn('open_travel_time', text)
        self.assertIn('close_travel_time', text)
        self.assertNotIn('config.fau.range', text)

    def test_main_source_uses_open_travel_time(self):
        path = os.path.join(CONTROLLER, 'main.py')
        handle = open(path, 'r')
        text = handle.read()
        handle.close()
        self.assertIn('open_travel_time', text)
        self.assertNotIn('config.fau.range', text)


if __name__ == '__main__':
    unittest.main()
