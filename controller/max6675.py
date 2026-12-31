OPEN_BIT = 0x0004
TEMP_SHIFT = 3
TEMP_MASK = 0x0FFF
RESOLUTION_C = 0.25
WORD_MASK = 0xFFFF

class OpenThermocoupleError(Exception):
    pass


def word_from_bytes(data):
    return ((data[0] << 8) | data[1]) & WORD_MASK

def is_open(word):
    return ((word & WORD_MASK) & OPEN_BIT) != 0

def decode_word(word):
    word = word & WORD_MASK
    if is_open(word):
        raise OpenThermocoupleError('MAX6675 open thermocouple')
    counts = (word >> TEMP_SHIFT) & TEMP_MASK
    return counts * RESOLUTION_C

def decode_bytes(data):
    return decode_word(word_from_bytes(data))
