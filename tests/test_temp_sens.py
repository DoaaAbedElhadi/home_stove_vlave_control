# Unit tests for live sensor reads. These run without the pyboard.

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

from fakes import FakeCs, FakeSpi, FakeTempDisplay
from temp_sens import DISPLAY, SENSOR
from config import config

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

    def test_get_temp_shows_the_decoded_value(self):
        sensor, display = make_sensor([0x03, 0x20, 0x00, 0x00])
        sensor.read_once()
        self.assertEqual(sensor.get_temp(), 25)
        self.assertEqual(display.temps, [25])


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


if __name__ == '__main__':
    unittest.main()
