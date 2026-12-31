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

from fakes import FakeClock, FakeRelay, FakeSleep
from faucet import FAU
from config import config


class FaucetTravelTest(unittest.TestCase):
    def make_fau(self, close_on_start=True):
        self.relay_1 = FakeRelay()
        self.relay_2 = FakeRelay()
        self.sleep = FakeSleep()
        self.clock = FakeClock(0)
        return FAU(
            relay_1=self.relay_1,
            relay_2=self.relay_2,
            sleep_fn=self.sleep,
            close_on_start=close_on_start,
            clock_fn=self.clock,
        )

    def test_start_close_uses_close_travel_time(self):
        self.make_fau(close_on_start=True)
        self.assertEqual(self.sleep.calls, [config.fau.close_travel_time])
        self.assertEqual(self.sleep.calls, [105])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)

    def test_open_move_uses_open_travel_time_limit(self):
        fau = self.make_fau(close_on_start=False)
        fau.positioning(200)
        self.assertEqual(fau.get_current_position(), config.fau.open_travel_time)
        # Full open uses the remaining travel, then both relays off.
        self.assertEqual(self.sleep.calls, [config.fau.open_travel_time])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)

    def test_close_move_uses_close_travel_time(self):
        fau = self.make_fau(close_on_start=False)
        fau.current_position = 40
        fau.positioning(10)
        self.assertEqual(fau.get_current_position(), 10)
        self.assertEqual(self.sleep.calls, [30])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)

    def test_middle_open_still_uses_timed_step(self):
        fau = self.make_fau(close_on_start=False)
        fau.positioning(40)
        self.assertEqual(fau.get_current_position(), 40)
        self.assertEqual(self.sleep.calls, [40])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)

    def test_negative_target_clamps_to_zero(self):
        fau = self.make_fau(close_on_start=False)
        fau.current_position = 20
        fau.positioning(-119.3182)
        self.assertEqual(fau.get_current_position(), 0)
        self.assertGreaterEqual(fau.get_current_position(), 0)
        # Target 0 keeps closing. It does not use a timed close step.
        self.assertEqual(self.sleep.calls, [])
        self.assertTrue(self.relay_1.active)
        self.assertTrue(self.relay_2.active)

    def test_relay_states_follow_close_open_and_hold(self):
        fau = self.make_fau(close_on_start=False)
        fau.positioning(0)
        self.assertEqual(fau.relay_states(), (True, True))
        fau.positioning(40)
        self.assertEqual(fau.relay_states(), (False, False))
        fau.current_position = 105
        fau.hold_until = None
        fau.positioning(105)
        self.assertEqual(fau.relay_states(), (False, False))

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
        self.assertIn('target_position', text)
        self.assertNotIn('config.fau.range', text)
        faucet = open(os.path.join(CONTROLLER, 'faucet.py'), 'r').read()
        self.assertIn('open_travel_time', faucet)


class FaucetEndDriveTest(unittest.TestCase):
    def make_fau(self):
        self.relay_1 = FakeRelay()
        self.relay_2 = FakeRelay()
        self.sleep = FakeSleep()
        self.clock = FakeClock(0)
        return FAU(
            relay_1=self.relay_1,
            relay_2=self.relay_2,
            sleep_fn=self.sleep,
            close_on_start=False,
            clock_fn=self.clock,
        )

    def test_target_zero_keeps_closing_without_sleep(self):
        fau = self.make_fau()
        fau.current_position = 40
        fau.positioning(0)
        self.assertEqual(fau.get_current_position(), 0)
        self.assertEqual(self.sleep.calls, [])
        self.assertEqual(fau.end_drive, 'close')
        self.assertTrue(self.relay_1.active)
        self.assertTrue(self.relay_2.active)

    def test_target_zero_keeps_close_relays_on_across_calls(self):
        fau = self.make_fau()
        fau.positioning(0)
        fau.positioning(0)
        fau.positioning(0)
        self.assertEqual(self.sleep.calls, [])
        self.assertEqual(fau.end_drive, 'close')
        self.assertTrue(self.relay_1.active)
        self.assertTrue(self.relay_2.active)
        self.assertEqual(fau.get_current_position(), 0)

    def test_target_full_opens_then_holds_with_both_relays_off(self):
        fau = self.make_fau()
        fau.positioning(config.fau.open_travel_time)
        self.assertEqual(fau.get_current_position(), config.fau.open_travel_time)
        self.assertEqual(self.sleep.calls, [config.fau.open_travel_time])
        self.assertIsNone(fau.end_drive)
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)

    def test_target_full_keeps_both_relays_off_across_calls(self):
        fau = self.make_fau()
        full = config.fau.open_travel_time
        fau.positioning(full)
        self.clock.advance(config.fau.hold_seconds)
        fau.positioning(full)
        fau.positioning(full)
        self.assertIsNone(fau.end_drive)
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.assertEqual(fau.get_current_position(), full)

    def test_middle_target_stops_endless_close_then_opens_with_timed_step(self):
        fau = self.make_fau()
        fau.positioning(0)
        self.sleep.calls = []
        fau.positioning(25)
        self.assertIsNone(fau.end_drive)
        self.assertEqual(fau.get_current_position(), 25)
        self.assertEqual(self.sleep.calls, [25])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.clock.advance(config.fau.hold_seconds)

    def test_middle_target_from_full_open_closes_with_timed_step(self):
        fau = self.make_fau()
        full = config.fau.open_travel_time
        fau.positioning(full)
        self.clock.advance(config.fau.hold_seconds)
        self.sleep.calls = []
        fau.positioning(80)
        self.assertIsNone(fau.end_drive)
        self.assertEqual(fau.get_current_position(), 80)
        self.assertEqual(self.sleep.calls, [25])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.clock.advance(config.fau.hold_seconds)

    def test_zero_to_full_stops_close_then_opens_then_holds_off(self):
        fau = self.make_fau()
        fau.positioning(0)
        self.sleep.calls = []
        fau.positioning(config.fau.open_travel_time)
        self.assertEqual(self.sleep.calls, [config.fau.open_travel_time])
        self.assertIsNone(fau.end_drive)
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.assertEqual(fau.get_current_position(), config.fau.open_travel_time)

    def test_full_to_zero_starts_close_with_both_relays_on(self):
        fau = self.make_fau()
        fau.positioning(config.fau.open_travel_time)
        self.clock.advance(config.fau.hold_seconds)
        self.sleep.calls = []
        fau.positioning(0)
        self.assertEqual(self.sleep.calls, [])
        self.assertEqual(fau.end_drive, 'close')
        self.assertTrue(self.relay_1.active)
        self.assertTrue(self.relay_2.active)

    def test_close_end_drive_does_not_block_with_a_sleep_loop(self):
        path = os.path.join(CONTROLLER, 'faucet.py')
        handle = open(path, 'r')
        text = handle.read()
        handle.close()
        self.assertIn('end_drive', text)
        self.assertIn('if new_position == 0:', text)
        self.assertIn('self._stop_drive()', text)

    def test_main_loop_reads_temperature_before_positioning(self):
        path = os.path.join(CONTROLLER, 'main.py')
        handle = open(path, 'r')
        text = handle.read()
        handle.close()
        self.assertIn('get_temp()', text)
        self.assertIn('self.fau.positioning(new_position)', text)
        self.assertLess(text.find('get_temp()'), text.find('self.fau.positioning(new_position)'))
        self.assertIn('sleep(config.main.loop_delay)', text)


class FaucetRelayHoldTest(unittest.TestCase):
    def make_fau(self):
        self.relay_1 = FakeRelay()
        self.relay_2 = FakeRelay()
        self.sleep = FakeSleep()
        self.clock = FakeClock(0)
        fau = FAU(
            relay_1=self.relay_1,
            relay_2=self.relay_2,
            sleep_fn=self.sleep,
            close_on_start=False,
            clock_fn=self.clock,
        )
        self.sleep.watch = lambda: (self.relay_1.active, self.relay_2.active)
        return fau

    def test_close_turns_both_relays_on(self):
        fau = self.make_fau()
        fau.current_position = 40
        fau.positioning(10)
        self.assertEqual(self.sleep.during, [(True, True)])
        self.assertEqual(self.sleep.calls, [30])

    def test_open_turns_one_relay_on_and_one_relay_off(self):
        fau = self.make_fau()
        fau.positioning(40)
        self.assertEqual(self.sleep.during, [(True, False)])
        self.assertEqual(self.sleep.calls, [40])

    def test_full_open_uses_open_relays_then_both_off(self):
        fau = self.make_fau()
        fau.positioning(config.fau.open_travel_time)
        self.assertEqual(self.sleep.during, [(True, False)])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.assertEqual(fau.get_current_position(), config.fau.open_travel_time)

    def test_after_step_both_relays_off_to_hold(self):
        fau = self.make_fau()
        fau.positioning(40)
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.assertIsNone(fau.end_drive)
        self.assertEqual(fau.get_current_position(), 40)

    def test_hold_waits_a_few_seconds_before_next_move(self):
        fau = self.make_fau()
        fau.positioning(40)
        self.sleep.calls = []
        fau.positioning(50)
        self.assertEqual(fau.get_current_position(), 40)
        self.assertEqual(self.sleep.calls, [])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)
        self.clock.advance(config.fau.hold_seconds - 0.1)
        fau.positioning(50)
        self.assertEqual(fau.get_current_position(), 40)
        self.clock.advance(0.1)
        fau.positioning(50)
        self.assertEqual(fau.get_current_position(), 50)
        self.assertEqual(self.sleep.calls, [10])
        self.assertFalse(self.relay_1.active)
        self.assertFalse(self.relay_2.active)

    def test_hold_seconds_is_at_least_a_few_seconds(self):
        self.assertGreaterEqual(config.fau.hold_seconds, 3)

    def test_faucet_source_names_close_open_and_hold_relay_states(self):
        path = os.path.join(CONTROLLER, 'faucet.py')
        handle = open(path, 'r')
        text = handle.read()
        handle.close()
        self.assertIn('def _start_close_drive', text)
        self.assertIn('def _start_open_drive', text)
        self.assertIn('def _stop_drive', text)
        self.assertIn('self.relay_1.activate()', text)
        self.assertIn('self.relay_2.activate()', text)
        self.assertIn('self.relay_1.deactivate()', text)
        self.assertIn('self.relay_2.deactivate()', text)
        self.assertIn('X12', text)
        self.assertIn('X11', text)


if __name__ == '__main__':
    unittest.main()
