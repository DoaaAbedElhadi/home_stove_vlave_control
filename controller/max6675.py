# MAX6675 K-type thermocouple decode.
#
# Datasheet: Analog Devices / Maxim MAX6675, Rev 3, 6/21.
# https://www.analog.com/media/en/technical-documentation/data-sheets/max6675.pdf
#
# Serial word, 16 bits, MSB first:
#   D15     dummy sign bit, always 0
#   D14-D3  12-bit temperature, MSB first, 0.25 C per count
#   D2      high when the thermocouple input is open
#   D1      device ID, low
#   D0      three-state
#
# Datasheet decode:
#   temperature_c = ((word >> 3) & 0x0FFF) * 0.25
#   open fault    = word & 0x0004
#
# All zeros in D14-D3 means 0 C. All ones means +1023.75 C.
#
# This module does not use the old FACTOR/FIX correction from
# recovered-pyboard/temp_sens.py. Those numbers belong to the old
# decode. A later thermometer check can add a correction if needed.
#
# controller/temp_sens.py uses this decode for live reads.
# recovered-pyboard/temp_sens.py is left unchanged. This file does
# not write to the pyboard.

OPEN_BIT = 0x0004
TEMP_SHIFT = 3
TEMP_MASK = 0x0FFF
RESOLUTION_C = 0.25
WORD_MASK = 0xFFFF


class OpenThermocoupleError(Exception):
    """Raised when MAX6675 bit D2 says the thermocouple is open."""


def word_from_bytes(data):
    """Build the 16-bit MAX6675 word from the first two SPI bytes."""
    return ((data[0] << 8) | data[1]) & WORD_MASK


def is_open(word):
    """Return True when datasheet bit D2 is high."""
    return ((word & WORD_MASK) & OPEN_BIT) != 0


def decode_word(word):
    """Return temperature in C from a MAX6675 word.

    Raise OpenThermocoupleError when D2 is set.
    """
    word = word & WORD_MASK
    if is_open(word):
        raise OpenThermocoupleError('MAX6675 open thermocouple')
    counts = (word >> TEMP_SHIFT) & TEMP_MASK
    return counts * RESOLUTION_C


def decode_bytes(data):
    """Decode the first two SPI bytes as a MAX6675 word."""
    return decode_word(word_from_bytes(data))
