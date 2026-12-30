# Unit tests for MAX6675 datasheet decode. These run without the pyboard.

import hashlib
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
RECOVERED_TEMP_SENS = os.path.join(ROOT, 'recovered-pyboard', 'temp_sens.py')

if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)

from max6675 import (
    OpenThermocoupleError,
    decode_bytes,
    decode_word,
    is_open,
    word_from_bytes,
)

# SHA-256 of recovered-pyboard/temp_sens.py on main. This work must not change it.
RECOVERED_TEMP_SENS_SHA256 = (
    'e3f009341bacfffd69a0fc6a35c76a3cdfb1cbfad51699ed48949da2dfbe5abe'
)

# Datasheet words. Temperature bits are D14-D3. Each count is 0.25 C.
# 0x0000: all zeros = 0 C
# 0x0008: count 1 = 0.25 C
# 0x0320: count 100 = 25.00 C
# 0x0C80: count 400 = 100.00 C
# 0x7FF8: count 4095 = 1023.75 C
# 0x0004: D2 set, open thermocouple
# 0x0324: 25.00 C word with D2 set
# 0x0321: 25.00 C word with D0 set. D0 is not the open bit.


class Max6675DecodeTest(unittest.TestCase):
    def test_zero_word_is_0_c(self):
        self.assertEqual(decode_word(0x0000), 0.0)

    def test_one_count_is_0_25_c(self):
        self.assertEqual(decode_word(0x0008), 0.25)

    def test_datasheet_word_25_00_c(self):
        self.assertEqual(decode_word(0x0320), 25.00)

    def test_datasheet_bytes_25_00_c(self):
        self.assertEqual(decode_bytes(bytearray([0x03, 0x20])), 25.00)
        self.assertEqual(word_from_bytes([0x03, 0x20, 0x00, 0x00]), 0x0320)

    def test_100_00_c(self):
        self.assertEqual(decode_word(0x0C80), 100.00)

    def test_all_temperature_bits_are_1023_75_c(self):
        self.assertEqual(decode_word(0x7FF8), 1023.75)

    def test_open_bit_is_a_fault(self):
        self.assertTrue(is_open(0x0004))
        self.assertRaises(OpenThermocoupleError, decode_word, 0x0004)

    def test_open_fault_on_25_c_word(self):
        self.assertTrue(is_open(0x0324))
        self.assertRaises(OpenThermocoupleError, decode_word, 0x0324)
        self.assertRaises(OpenThermocoupleError, decode_bytes, [0x03, 0x24])

    def test_d0_is_not_the_open_bit(self):
        self.assertFalse(is_open(0x0321))
        self.assertEqual(decode_word(0x0321), 25.00)

    def test_decode_does_not_use_old_factor_fix(self):
        path = os.path.join(CONTROLLER, 'max6675.py')
        handle = open(path, 'r')
        source = handle.read()
        handle.close()
        self.assertNotIn('FACTOR_1', source)
        self.assertNotIn('FIX_1', source)
        self.assertNotIn('FACTOR_2', source)
        self.assertNotIn('FIX_2', source)
        self.assertNotIn('0.441871', source)
        self.assertNotIn('0.44858', source)


class RecoveredTempSensUntouchedTest(unittest.TestCase):
    def test_recovered_temp_sens_is_unchanged(self):
        handle = open(RECOVERED_TEMP_SENS, 'rb')
        data = handle.read()
        handle.close()
        digest = hashlib.sha256(data).hexdigest()
        self.assertEqual(digest, RECOVERED_TEMP_SENS_SHA256)


if __name__ == '__main__':
    unittest.main()
