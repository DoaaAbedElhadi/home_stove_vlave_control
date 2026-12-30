# Working sensor reads for the stove valve controller.
# Recovered copy stays in recovered-pyboard/temp_sens.py. Do not edit that copy.
#
# Live reads use controller/max6675.py:
#   temperature bits D14-D3, times 0.25
#   open thermocouple is bit D2, treated as a fault
# The old FACTOR/FIX correction is not used. Those numbers belong
# to the recovered decode.
#
# Display pins stay the same. Live check: sensor 1 showed on the middle display.
#   Display 1: CLK Y1, DIO Y2. Middle, red, sensor 1.
#   Display 2: CLK X9, DIO X10. Bottom, red, sensor 2.
#   Display 3: clock Y3, data Y4. Top, green, set temperature.
# There is no blue display. One green and two red.
# On start, both sensor displays show their start value.
# Leaving 2-sensor mode keeps that start or current value. It does not leave ----.
# Sensor displays stay steady. A refresh does not blank first.
# Sensor SPI stays the same:
#   Sensor 1: SPI(1), chip select from main.py (X5)
#   Sensor 2: SPI(2), chip select from main.py (Y5)

from config import config
from max6675 import OpenThermocoupleError, decode_bytes
from time import sleep

try:
    from tm1637 import TM1637
except ImportError:
    TM1637 = None

try:
    from machine import Pin
    from machine import SPI
except ImportError:
    Pin = None
    SPI = None

try:
    import _thread
except ImportError:
    _thread = None


class DISPLAY():
    # Same pins as the recovered display code.
    CLK_PIN = {}
    CLK_PIN[1] = 'Y1'
    CLK_PIN[2] = 'X9'
    DIO_PIN = {}
    DIO_PIN[1] = 'Y2'
    DIO_PIN[2] = 'X10'
    DEVICES = {}
    WRAPPERS = {}
    ACTIVE_SENSORS = 1
    VAL1 = config.temp_sens.fault_data
    VAL2 = config.temp_sens.fault_data
    # Recovered display init shows this start value on both sensor displays.
    START_VALUE = config.temp_sens.fault_data

    def __init__(self, sensor=None, display=None):

        self.sensor = sensor
        clk_name = DISPLAY.CLK_PIN[self.sensor]
        dio_name = DISPLAY.DIO_PIN[self.sensor]
        print('Init display {}, DIO:{}, CLK:{}'.format(self.sensor, dio_name, clk_name))
        if self.sensor > 2:
            print('Max available sensors are 2 and not {}!'.format(self.sensor))

        if display is None:
            clk = getattr(Pin.board, clk_name)
            dio = getattr(Pin.board, dio_name)
            self.display = TM1637(clk=clk, dio=dio)
        else:
            self.display = display
        DISPLAY.DEVICES[self.sensor] = self.display
        DISPLAY.WRAPPERS[self.sensor] = self
        DISPLAY.VAL = DISPLAY.START_VALUE
        self._last_shown = None
        self.show_start_value()

    def show_start_value(self):
        # Same start value the recovered display init used: fault_data, -254.
        # Write it once. Do not blank first, so the display does not flash.
        self.display.show(str(DISPLAY.START_VALUE))
        self._last_shown = DISPLAY.START_VALUE

    def display_temp(self, temp):
        # Keep the last value on. A blank before each refresh made the
        # sensor displays blink for a very short time.
        if temp == self._last_shown:
            return
        self.display.temperature(temp)
        self._last_shown = temp

    @staticmethod
    def reset_display(num):
        # Leaving 2-sensor mode shows the start value, not a leftover ----.
        wrapper = DISPLAY.WRAPPERS.get(num)
        if wrapper is not None:
            wrapper.show_start_value()
            return
        display = DISPLAY.DEVICES[num]
        display.show(str(DISPLAY.START_VALUE))

    @staticmethod
    def show_start_values():
        # On start, both sensor displays show their start value.
        for num in (1, 2):
            if num in DISPLAY.DEVICES:
                DISPLAY.reset_display(num)


class SENSOR:
    MEASUREMENT_PERIOD_MS = 1000
    # Sensor 2 comment from recovered code: SCK Y6, SO Y7.
    # SCK_PIN = Pin(Pin.board.Y6, Pin.OUT)
    # SO_PIN = Pin(Pin.board.Y7, Pin.IN)

    def __init__(self, spi_num, cs, spi=None, display=None, start_thread=None):

        self.spi_num = spi_num
        self.cs = cs

        if spi is None:
            self.spi = SPI(self.spi_num)
        else:
            self.spi = spi

        if display is None:
            self.display = DISPLAY(self.spi_num)
        else:
            self.display = display

        self.temp_samples = []
        self.temp = config.temp_sens.fault_data

        if start_thread is None:
            start_thread = True
        if start_thread and _thread is not None:
            _thread.start_new_thread(self._read, [])

    def temp_c(self, data):
        # Datasheet decode from max6675.py. No old FACTOR/FIX correction.
        try:
            temp = decode_bytes(data)
        except OpenThermocoupleError:
            return config.temp_sens.fault_data
        # Display and the sample average use whole degrees.
        return round(temp)

    def temp_add(self, temp):
        self.temp_samples.append(temp)
        if len(self.temp_samples) > config.temp_sens.len_array:
            self.temp_samples = self.temp_samples[-config.temp_sens.len_array:]
        self.temp = int(sum(self.temp_samples) / len(self.temp_samples))

    def read_once(self):
        # Same SPI read as the recovered loop: CS low, 4 bytes, CS high.
        data = bytearray(4)
        self.cs.low()
        self.spi.readinto(data)
        self.cs.high()
        temp = self.temp_c(data)
        self.temp_add(temp)
        return temp

    def _read(self):
        while True:
            try:
                self.read_once()
                sleep(config.temp_sens.sample_interval)
            except Exception as e:
                print(e)

    def get_temp(self):
        print(self.temp)
        print(self.temp_samples)
        self.display.display_temp(self.temp)
        return self.temp
