# Wait 250 ms after CS high so MAX6675 can finish a conversion.
CONVERSION_WAIT_MS = 250

from config import config
from max6675 import OpenThermocoupleError, decode_bytes, word_from_bytes
from time import sleep

try:
    from time import ticks_diff
    from time import ticks_ms
except ImportError:
    ticks_diff = None
    ticks_ms = None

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
        self._lock = None
        if _thread is not None:
            try:
                self._lock = _thread.allocate_lock()
            except Exception:
                self._lock = None
        self.show_start_value()

    def show_start_value(self):
        if self._lock is not None:
            self._lock.acquire()
        try:
            self.display.show(str(DISPLAY.START_VALUE))
            self._last_shown = DISPLAY.START_VALUE
        finally:
            if self._lock is not None:
                self._lock.release()

    def display_temp(self, temp):
        if self._lock is not None:
            self._lock.acquire()
        try:
            if temp == self._last_shown:
                return
            self.display.temperature(temp)
            self._last_shown = temp
        finally:
            if self._lock is not None:
                self._lock.release()

    @staticmethod
    def reset_display(num):
        wrapper = DISPLAY.WRAPPERS.get(num)
        if wrapper is not None:
            wrapper.show_start_value()
            return
        display = DISPLAY.DEVICES[num]
        display.show(str(DISPLAY.START_VALUE))

    @staticmethod
    def show_start_values():
        for num in (1, 2):
            if num in DISPLAY.DEVICES:
                DISPLAY.reset_display(num)

class SENSOR:
    MEASUREMENT_PERIOD_MS = 1000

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
        self._last_shown_temp = None
        self._last_read_ms = None
        self._last_cs_high_ms = None
        self._thread_running = False

        if start_thread is None:
            start_thread = True

        self._want_thread = bool(start_thread and _thread is not None)
        if self._want_thread:
            self.start_read_thread()

    def temp_c(self, data):
        try:
            temp = decode_bytes(data)
        except OpenThermocoupleError:
            return config.temp_sens.fault_data

        return round(temp)

    def raw_looks_bad(self, word):
        word = word & 0xFFFF
        if word == 0 or word == 0xFFFF:
            return True
        if word & 0x8000:
            return True
        if word & 0x0002:
            return True
        return False

    def print_zero_or_bad(self, data, temp):
        word = word_from_bytes(data)
        if temp == 0 or self.raw_looks_bad(word):
            print('S0 {} raw=0x{:04x} dec={}'.format(self.spi_num, word, temp))

    def temp_add(self, temp):
        self.temp_samples.append(temp)
        if len(self.temp_samples) > config.temp_sens.len_array:
            self.temp_samples = self.temp_samples[-config.temp_sens.len_array:]
        self.temp = temp
        self._show_latest()

    def _show_latest(self):
        if self.temp == self._last_shown_temp:
            return
        try:
            self.display.display_temp(self.temp)
            print('SHOW {}: {}'.format(self.spi_num, self.temp))
            self._last_shown_temp = self.temp
        except Exception as e:
            print(e)

    def _now_ms(self):
        if ticks_ms is not None:
            return ticks_ms()

        import time as time_mod
        return int(time_mod.time() * 1000)

    def _ms_since(self, then_ms):
        now_ms = self._now_ms()
        if ticks_diff is not None:
            return ticks_diff(now_ms, then_ms)
        return now_ms - then_ms

    def _wait_for_conversion(self):
        if CONVERSION_WAIT_MS <= 0:
            return
        if self._last_cs_high_ms is None:
            return
        remain_ms = CONVERSION_WAIT_MS - self._ms_since(self._last_cs_high_ms)
        if remain_ms > 0:
            sleep(remain_ms / 1000.0)

    def read_once(self):
        self._wait_for_conversion()
        data = bytearray(4)
        self.cs.low()
        self.spi.readinto(data)
        self.cs.high()
        temp = self.temp_c(data)
        self.print_zero_or_bad(data, temp)
        self.temp_add(temp)
        now_ms = self._now_ms()
        self._last_read_ms = now_ms
        self._last_cs_high_ms = now_ms
        return temp

    def start_read_thread(self):
        if not self._want_thread:
            return False
        if self._thread_running:
            return True

        self._thread_running = True
        try:
            _thread.start_new_thread(self._read, [])
            return True
        except Exception as e:
            self._thread_running = False
            print(e)
            return False

    def _reads_are_stale(self):
        if self._last_read_ms is None:
            return True
        stale_after_ms = int(config.main.loop_delay * 1000)
        return self._ms_since(self._last_read_ms) > stale_after_ms

    def ensure_reads(self):
        if not self._want_thread:
            self.read_once()
            return
        thread_stopped = not self._thread_running
        stale = self._reads_are_stale()
        if thread_stopped:
            print('SENSOR {}: read thread stopped, restarting'.format(self.spi_num))
            self.start_read_thread()
        if thread_stopped or stale:
            try:
                self.read_once()
            except Exception as e:
                print(e)

    def _read(self):
        self._thread_running = True
        try:
            while True:
                try:
                    self.read_once()
                    sleep(config.temp_sens.sample_interval)
                except Exception as e:
                    print(e)

                    sleep(config.temp_sens.sample_interval)
        finally:
            self._thread_running = False

    def get_temp(self):
        self.ensure_reads()
        print(self.temp)
        print(self.temp_samples)
        self.display.display_temp(self.temp)
        return self.temp
