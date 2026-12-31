# Unit tests for the bench relay test helpers. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
TESTS = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)
if TESTS not in sys.path:
    sys.path.insert(0, TESTS)

from config import config
from valve_rule import proportion_position
import run_bench_relay_test as bench


def extract_read_sim_temp():
    # main.py imports machine, so load only the helper.
    path = os.path.join(CONTROLLER, 'main.py')
    source = open(path).read()
    start = source.index('SIM_TEMP_FILE')
    end = source.index('class Main')
    namespace = {}
    exec(source[start:end], namespace)
    return namespace['read_sim_temp'], source


class BenchRelayTest(unittest.TestCase):
    def test_production_limits_stay_40_and_99(self):
        self.assertEqual(config.tmp_set.min, 40)
        self.assertEqual(config.tmp_set.max, 99)

    def test_bench_limits_are_10_and_40(self):
        self.assertEqual(bench.BENCH_MIN, 10)
        self.assertEqual(bench.BENCH_MAX, 40)

    def test_cases_cover_close_middle_and_full(self):
        names = [case['name'] for case in bench.CASES]
        self.assertEqual(
            names,
            ['close', 'middle_open', 'full_open', 'middle_close', 'close_again'],
        )
        self.assertEqual(bench.CASES[0]['sim'], 8)
        self.assertEqual(bench.CASES[1]['sim'], 25)
        self.assertEqual(bench.CASES[1]['set'], 40)
        self.assertEqual(bench.CASES[2]['sim'], 25)
        self.assertEqual(bench.CASES[2]['set'], 25)
        self.assertEqual(bench.CASES[3]['set'], 40)
        self.assertIn('25 25', bench.sequence_text())
        self.assertIn('25 40', bench.sequence_text())

    def test_sim_reads_cover_relay_targets_with_limits_10_and_40(self):
        # Lower limit 10. Set temp 40. Travel 105.
        self.assertEqual(proportion_position(8, set_temp=40, low_temp=10, high_temp=40), 0)
        self.assertEqual(
            proportion_position(25, set_temp=40, low_temp=10, high_temp=40),
            52.5,
        )
        self.assertEqual(
            proportion_position(25, set_temp=25, low_temp=10, high_temp=40),
            config.fau.open_travel_time,
        )

    def test_read_sim_temp_missing_file_keeps_real_sensors(self):
        read_sim_temp, source = extract_read_sim_temp()
        folder = tempfile.mkdtemp()
        missing = os.path.join(folder, 'sim_temp.txt')
        self.assertIsNone(read_sim_temp(missing))
        self.assertIn('sim_temp.txt', source)
        self.assertIn('SIM:', source)

    def test_read_sim_temp_reads_a_forced_value(self):
        read_sim_temp, _source = extract_read_sim_temp()
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'sim_temp.txt')
        handle = open(path, 'w')
        handle.write('25 40\n8 40\n')
        handle.close()
        self.assertEqual(read_sim_temp(path), 25)

    def test_patch_bench_limits_writes_10_and_40(self):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'config.py')
        src = os.path.join(CONTROLLER, 'config.py')
        handle = open(src, 'r')
        text = handle.read()
        handle.close()
        handle = open(path, 'w')
        handle.write(text)
        handle.close()
        bench.patch_bench_limits(path)
        patched = open(path).read()
        self.assertIn("config.tmp_set['min'] = 10", patched)
        self.assertIn("config.tmp_set['max'] = 40", patched)
        self.assertNotIn("config.tmp_set['min'] = 40", patched)
        self.assertNotIn("config.tmp_set['max'] = 99", patched)

    def test_serial_checks_match_relay_rules(self):
        close_text = (
            'Pin(Pin.cpu.C5, mode=Pin.OUT): activate, set to 0\n'
            'Pin(Pin.cpu.C4, mode=Pin.OUT): activate, set to 0\n'
        )
        open_text = (
            'Pin(Pin.cpu.C4, mode=Pin.OUT): deactivate, set to 1\n'
            'Pin(Pin.cpu.C5, mode=Pin.OUT): activate, set to 0\n'
        )
        hold_text = (
            'Pin(Pin.cpu.C5, mode=Pin.OUT): deactivate, set to 1\n'
            'Pin(Pin.cpu.C4, mode=Pin.OUT): deactivate, set to 1\n'
        )
        self.assertTrue(bench.saw_close(close_text))
        self.assertTrue(bench.saw_open(open_text))
        self.assertTrue(bench.saw_hold(hold_text))
        self.assertFalse(bench.saw_close(open_text))
        self.assertFalse(bench.saw_hold(open_text))

    def test_main_source_keeps_real_sensors_as_normal_path(self):
        path = os.path.join(CONTROLLER, 'main.py')
        source = open(path).read()
        self.assertIn('self.temp_sensor_1.get_temp()', source)
        self.assertIn('self.temp_sensor_2.get_temp()', source)
        self.assertIn('read_bench_steps()', source)
        self.assertIn('if bench is not None:', source)
        self.assertIn('Do not rewrite the file while running.', source)
        self.assertIn('bench_step_started_at', source)
        self.assertIn('BENCH:', source)
        self.assertIn('The bench sequence set point must win.', source)

    def test_tmp_set_reloads_set_temp_only_in_sim_mode(self):
        path = os.path.join(CONTROLLER, 'tmp_set.py')
        source = open(path).read()
        self.assertIn('sim_temp.txt', source)
        self.assertIn('reload_from_file', source)
        self.assertIn('if self._sim_mode():', source)

    def test_start_wait_uses_sim_line_after_reboot(self):
        path = os.path.join(SCRIPTS, 'run_bench_relay_test.py')
        source = open(path).read()
        self.assertIn("lambda t: 'SIM:' in t", source)
        self.assertIn('soft reboot', source)
        self.assertIn('could not reach the pyboard REPL', source)
        self.assertIn('def case_done(', source)
        self.assertIn('def hold_after_drive(', source)
        close_then_hold = (
            'SIM: 8\nSET: 40\n[MAIN]:NEW=>0\n'
            'Pin(Pin.cpu.C5, mode=Pin.OUT): activate, set to 0\n'
            'Pin(Pin.cpu.C4, mode=Pin.OUT): activate, set to 0\n'
        )
        middle_start = close_then_hold + (
            'SIM: 25\nSET: 40\n[MAIN]:NEW=>52.5\n'
            'Pin(Pin.cpu.C5, mode=Pin.OUT): deactivate, set to 1\n'
            'Pin(Pin.cpu.C4, mode=Pin.OUT): deactivate, set to 1\n'
            'Pin(Pin.cpu.C4, mode=Pin.OUT): deactivate, set to 1\n'
            'Pin(Pin.cpu.C5, mode=Pin.OUT): activate, set to 0\n'
        )
        middle_hold = middle_start + (
            'Pin(Pin.cpu.C5, mode=Pin.OUT): deactivate, set to 1\n'
            'Pin(Pin.cpu.C4, mode=Pin.OUT): deactivate, set to 1\n'
        )
        self.assertFalse(bench.case_done(middle_start, bench.CASES[1]))
        self.assertTrue(bench.case_done(middle_hold, bench.CASES[1]))
        self.assertNotIn("'NEW=>' in t or 'SIM:' in t", source)


if __name__ == '__main__':
    unittest.main()
