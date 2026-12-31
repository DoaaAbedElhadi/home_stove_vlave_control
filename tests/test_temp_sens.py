# Unit tests for live sensor reads. These run without the pyboard.

import io
import os
import sys
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
TESTS = os.path.dirname(os.path.abspath(__file__))
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)
if TESTS not in sys.path:
    sys.path.insert(0, TESTS)

from fakes import FakeCs, FakeSpi, FakeTempDisplay
import temp_sens
from temp_sens import DISPLAY, SENSOR
from config import config

# Computer tests do not wait for a real MAX6675 conversion.
temp_sens.CONVERSION_WAIT_MS = 0

TEMP_SENS_PATH = os.path.join(CONTROLLER, 'temp_sens.py')


def make_sensor(spi_bytes):
    display = FakeTempDisplay()
    sensor = SENSOR(
        1,
        cs=FakeCs(),
        spi=FakeSpi(spi_bytes),
        display=display,
        start_thread=False,
    )
    return sensor, display


class TempSensDecodeTest(unittest.TestCase):
    def test_datasheet_word_25_00_c_reads_as_25(self):
        sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
        self.assertEqual(sensor.temp_c(bytearray([0x03, 0x20, 0x00, 0x00])), 25)

    def test_old_factor_fix_is_not_applied(self):
        # Recovered sensor 1 math turned this word into 23. Datasheet decode is 25.
        sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
        self.assertEqual(sensor.temp_c([0x03, 0x20]), 25)
        self.assertNotEqual(sensor.temp_c([0x03, 0x20]), 23)

    def test_open_bit_is_fault_data(self):
        sensor, _display = make_sensor([0x00, 0x04, 0x00, 0x00])
        self.assertEqual(sensor.temp_c([0x00, 0x04]), config.temp_sens.fault_data)

    def test_open_fault_on_25_c_word(self):
        sensor, _display = make_sensor([0x03, 0x24, 0x00, 0x00])
        self.assertEqual(sensor.temp_c([0x03, 0x24]), config.temp_sens.fault_data)

    def test_d0_is_not_the_open_bit(self):
        sensor, _display = make_sensor([0x03, 0x21, 0x00, 0x00])
        self.assertEqual(sensor.temp_c([0x03, 0x21]), 25)

    def test_live_read_uses_max6675_decode(self):
        sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
        temp = sensor.read_once()
        self.assertEqual(temp, 25)
        self.assertEqual(sensor.temp, 25)
        self.assertEqual(sensor.cs.low_count, 1)
        self.assertEqual(sensor.cs.high_count, 1)
        self.assertEqual(sensor.spi.reads, 1)

    def test_live_open_read_stores_fault_data(self):
        sensor, _display = make_sensor([0x00, 0x04, 0x00, 0x00])
        temp = sensor.read_once()
        self.assertEqual(temp, config.temp_sens.fault_data)
        self.assertEqual(sensor.temp, config.temp_sens.fault_data)

    def test_zero_word_reads_as_0_not_open_fault(self):
        sensor, display = make_sensor([0x00, 0x00, 0x00, 0x00])
        self.assertEqual(sensor.temp_c([0x00, 0x00]), 0)
        self.assertNotEqual(sensor.temp_c([0x00, 0x00]), config.temp_sens.fault_data)
        temp = sensor.read_once()
        self.assertEqual(temp, 0)
        self.assertEqual(display.temps[-1], 0)

    def test_empty_spi_buffer_stays_zero_and_reads_as_0(self):
        class EmptySpi:
            def __init__(self):
                self.reads = 0

            def readinto(self, buf):
                self.reads += 1

        display = FakeTempDisplay()
        sensor = SENSOR(
            2,
            cs=FakeCs(),
            spi=EmptySpi(),
            display=display,
            start_thread=False,
        )
        self.assertEqual(sensor.read_once(), 0)
        self.assertEqual(sensor.temp, 0)

    def test_zero_or_bad_read_prints_raw_decoded_and_sensor(self):
        sensor, _display = make_sensor([0x00, 0x00, 0x00, 0x00])
        buf = io.StringIO()
        with redirect_stdout(buf):
            sensor.read_once()
        text = buf.getvalue()
        self.assertIn('S0 1 raw=0x0000 dec=0', text)

        sensor.spi_num = 2
        sensor.spi.set_bytes([0xFF, 0xFF, 0x00, 0x00])
        buf = io.StringIO()
        with redirect_stdout(buf):
            sensor.read_once()
        text = buf.getvalue()
        self.assertIn('S0 2 raw=0xffff', text)

    def test_normal_read_does_not_print_zero_debug(self):
        sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
        buf = io.StringIO()
        with redirect_stdout(buf):
            sensor.read_once()
        self.assertNotIn('S0 ', buf.getvalue())

    def test_get_temp_shows_the_decoded_value(self):
        sensor, display = make_sensor([0x03, 0x20, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(sensor.get_temp(), 25)
        self.assertEqual(display.temps[-1], 25)
        self.assertIn(25, display.temps)

    def test_get_temp_reads_again_when_no_thread_is_running(self):
        # With no sample thread, get_temp must not keep the last stored value.
        sensor, display = make_sensor([0x03, 0x20, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(sensor.temp, 25)
        reads_before = sensor.spi.reads
        # 30.00 C: 120 counts, word 0x03C0.
        sensor.spi.set_bytes([0x03, 0xC0, 0x00, 0x00])
        shown = sensor.get_temp()
        self.assertGreater(sensor.spi.reads, reads_before)
        self.assertIn(30, sensor.temp_samples)
        self.assertNotEqual(shown, 25)
        self.assertEqual(display.temps[-1], shown)

    def test_stopped_read_thread_does_not_freeze_last_temp(self):
        sensor, display = make_sensor([0x03, 0x20, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(sensor.temp, 25)
        # Pretend the board wanted a thread, and that thread already stopped.
        sensor._want_thread = True
        sensor._thread_running = False
        started = []

        def fake_start():
            started.append(True)
            return True

        sensor.start_read_thread = fake_start
        reads_before = sensor.spi.reads
        sensor.spi.set_bytes([0x03, 0xC0, 0x00, 0x00])
        shown = sensor.get_temp()
        self.assertEqual(started, [True])
        self.assertGreater(sensor.spi.reads, reads_before)
        self.assertIn(30, sensor.temp_samples)
        self.assertNotEqual(shown, 25)
        self.assertEqual(display.temps[-1], shown)

    def test_new_reads_replace_a_frozen_sample_window(self):
        sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
        count = 0
        while count < config.temp_sens.len_array:
            sensor.read_once()
            count += 1
        self.assertEqual(sensor.temp, 25)
        sensor.spi.set_bytes([0x03, 0xC0, 0x00, 0x00])
        count = 0
        while count < config.temp_sens.len_array:
            sensor.get_temp()
            count += 1
        self.assertEqual(sensor.temp, 30)
        self.assertEqual(sensor.temp_samples, [30] * config.temp_sens.len_array)

    def test_read_thread_marks_itself_stopped_when_it_exits(self):
        sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
        sensor._thread_running = True

        def stop_sleep(_seconds):
            raise KeyboardInterrupt()

        original_sleep = __import__('temp_sens').sleep
        try:
            __import__('temp_sens').sleep = stop_sleep
            with self.assertRaises(KeyboardInterrupt):
                sensor._read()
        finally:
            __import__('temp_sens').sleep = original_sleep
        self.assertFalse(sensor._thread_running)
        self.assertEqual(sensor.temp, 25)

    def test_read_once_waits_for_max6675_conversion(self):
        sleeps = []
        original_sleep = temp_sens.sleep
        original_wait = temp_sens.CONVERSION_WAIT_MS
        temp_sens.CONVERSION_WAIT_MS = 250
        temp_sens.sleep = lambda seconds: sleeps.append(seconds)
        try:
            sensor, _display = make_sensor([0x03, 0x20, 0x00, 0x00])
            sensor.read_once()
            sensor.read_once()
        finally:
            temp_sens.sleep = original_sleep
            temp_sens.CONVERSION_WAIT_MS = original_wait
        self.assertTrue(sleeps)
        self.assertGreaterEqual(max(sleeps), 0.22)

    def test_sample_interval_is_at_least_conversion_time(self):
        self.assertGreaterEqual(config.temp_sens.sample_interval, 0.22)
        # Tests set the live wait to 0. The board file must still wait.
        handle = open(TEMP_SENS_PATH, 'r')
        source = handle.read()
        handle.close()
        self.assertIn('CONVERSION_WAIT_MS = 250', source)
        # The old 1/30 s interval read the same MAX6675 word again.
        self.assertNotEqual(config.temp_sens.sample_interval, 1.0 / 30.0)

    def test_shown_temp_follows_the_latest_sample(self):
        # A long average kept the display on the old whole degree.
        sensor, display = make_sensor([0x03, 0x20, 0x00, 0x00])
        count = 0
        while count < config.temp_sens.len_array:
            sensor.read_once()
            count += 1
        self.assertEqual(sensor.temp, 25)
        # 24.00 C: 96 counts, word 0x0300.
        sensor.spi.set_bytes([0x03, 0x00, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(sensor.temp_samples[-1], 24)
        self.assertEqual(sensor.temp, 24)
        self.assertEqual(display.temps[-1], 24)
        # One later 25 C sample must show 25 at once, not wait for the window.
        sensor.spi.set_bytes([0x03, 0x20, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(sensor.temp, 25)
        self.assertEqual(display.temps[-1], 25)

    def test_display_updates_when_a_valid_sample_is_ready(self):
        sensor, display = make_sensor([0x03, 0x20, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(display.temps[-1], 25)
        shown_after_first = len(display.temps)
        sensor.spi.set_bytes([0x03, 0xC0, 0x00, 0x00])
        sensor.read_once()
        self.assertGreater(len(display.temps), shown_after_first)
        self.assertEqual(display.temps[-1], 30)


class TempSensSourceTest(unittest.TestCase):
    def read_source(self):
        handle = open(TEMP_SENS_PATH, 'r')
        source = handle.read()
        handle.close()
        return source

    def test_source_uses_max6675_decode(self):
        source = self.read_source()
        self.assertIn('from max6675 import', source)
        self.assertIn('decode_bytes', source)

    def test_source_does_not_use_old_factor_fix(self):
        source = self.read_source()
        self.assertNotIn('FACTOR_1', source)
        self.assertNotIn('FIX_1', source)
        self.assertNotIn('FACTOR_2', source)
        self.assertNotIn('FIX_2', source)
        self.assertNotIn('0.441871', source)
        self.assertNotIn('0.44858', source)
        self.assertNotIn('TempCorrection', source)

    def test_source_does_not_use_old_wrong_decode(self):
        source = self.read_source()
        self.assertNotIn('temp >>= 2', source)
        self.assertNotIn('temp & 0x0001', source)

    def test_display_pins_stay_the_same(self):
        self.assertEqual(DISPLAY.CLK_PIN[1], 'Y1')
        self.assertEqual(DISPLAY.DIO_PIN[1], 'Y2')
        self.assertEqual(DISPLAY.CLK_PIN[2], 'X9')
        self.assertEqual(DISPLAY.DIO_PIN[2], 'X10')

    def test_source_restarts_a_stopped_read_thread(self):
        source = self.read_source()
        self.assertIn('def start_read_thread', source)
        self.assertIn('def ensure_reads', source)
        self.assertIn('self.ensure_reads()', source)
        self.assertIn('read thread stopped, restarting', source)
        self.assertIn('self._thread_running = False', source)
        self.assertIn('CONVERSION_WAIT_MS', source)
        self.assertIn('_wait_for_conversion', source)
        self.assertIn('self.temp = temp', source)
        self.assertIn('self._show_latest()', source)
        self.assertNotIn('int(sum(self.temp_samples)', source)
        self.assertIn('S0 {} raw=0x{:04x} dec={}', source)
        self.assertIn('print_zero_or_bad', source)


class TempSensDisplayStartTest(unittest.TestCase):
    def test_both_sensor_displays_show_start_value(self):
        display_1 = FakeTempDisplay()
        display_2 = FakeTempDisplay()
        DISPLAY.DEVICES = {}
        DISPLAY.WRAPPERS = {}
        first = DISPLAY(1, display=display_1)
        second = DISPLAY(2, display=display_2)
        self.assertEqual(display_1.shown[-1], str(config.temp_sens.fault_data))
        self.assertEqual(display_2.shown[-1], str(config.temp_sens.fault_data))
        self.assertEqual(DISPLAY.START_VALUE, config.temp_sens.fault_data)
        first.show_start_value()
        second.show_start_value()
        DISPLAY.show_start_values()
        self.assertEqual(display_1.shown[-1], str(DISPLAY.START_VALUE))
        self.assertEqual(display_2.shown[-1], str(DISPLAY.START_VALUE))

    def test_leaving_two_sensor_mode_shows_start_value_not_dashes(self):
        display_2 = FakeTempDisplay()
        DISPLAY.DEVICES = {}
        DISPLAY.WRAPPERS = {}
        DISPLAY(2, display=display_2)
        display_2.temperature(25)
        DISPLAY.reset_display(2)
        self.assertEqual(display_2.shown[-1], str(DISPLAY.START_VALUE))
        self.assertNotEqual(display_2.shown[-1], config.temp_sens.fault_data_str)

    def test_main_shows_both_sensor_displays_on_start(self):
        path = os.path.join(CONTROLLER, 'main.py')
        handle = open(path, 'r')
        source = handle.read()
        handle.close()
        self.assertIn('DISPLAY.show_start_values()', source)
        self.assertIn('self.temp_sensor_2.get_temp()', source)
        self.assertNotIn('DISPLAY.reset_display(2)', source)
        # Sensor displays still show temperatures. Mode is on the green display.
        self.assertIn('self.temp_sensor_1.get_temp()', source)
        self.assertIn('self.tmp_set.set_mode(DISPLAY.ACTIVE_SENSORS)', source)

    def test_sensor_display_refresh_does_not_blank_first(self):
        display_1 = FakeTempDisplay()
        DISPLAY.DEVICES = {}
        DISPLAY.WRAPPERS = {}
        wrapper = DISPLAY(1, display=display_1)
        display_1.shown = []
        wrapper.display_temp(25)
        self.assertEqual(display_1.temps, [25])
        self.assertNotIn('', display_1.shown)
        wrapper.display_temp(25)
        self.assertEqual(display_1.temps, [25])

    def test_display_temp_source_does_not_blank_first(self):
        handle = open(TEMP_SENS_PATH, 'r')
        source = handle.read()
        handle.close()
        start = source.index('def display_temp')
        end = source.index('def reset_display')
        body = source[start:end]
        self.assertNotIn("self.display.show('')", body)
        self.assertIn('self.display.temperature(temp)', body)


if __name__ == '__main__':
    unittest.main()
