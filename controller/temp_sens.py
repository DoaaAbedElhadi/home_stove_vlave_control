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
# Sample reads run in a thread. If that thread stops, get_temp
# restarts it and also reads in the main loop, so the last
# temperature cannot stay frozen.
# MAX6675 starts a new conversion when CS goes high.
# Datasheet conversion time is 0.17 s typical, 0.22 s max.
# A new SPI read before that returns the previous conversion.
# Tests set CONVERSION_WAIT_MS to 0 so they stay fast.
# The shown temperature is the latest valid sample, not a long average.
# A 30-sample average kept the display on an old whole degree.
CONVERSION_WAIT_MS = 250

from config import config
from max6675 import OpenThermocoupleError, decode_bytes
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
        self._lock = None
        if _thread is not None:
            try:
                self._lock = _thread.allocate_lock()
            except Exception:
                self._lock = None
        self.show_start_value()

    def show_start_value(self):
        # Same start value the recovered display init used: fault_data, -254.
        # Write it once. Do not blank first, so the display does not flash.
        if self._lock is not None:
            self._lock.acquire()
        try:
            self.display.show(str(DISPLAY.START_VALUE))
            self._last_shown = DISPLAY.START_VALUE
        finally:
            if self._lock is not None:
                self._lock.release()

    def display_temp(self, temp):
        # Keep the last value on. A blank before each refresh made the
        # sensor displays blink for a very short time.
        # The sample thread and the main loop can both write this display.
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
        self._last_shown_temp = None
        self._last_read_ms = None
        self._last_cs_high_ms = None
        self._thread_running = False

        if start_thread is None:
            start_thread = True
        # Keep the thread when the board can start one. Tests pass start_thread=False.
        self._want_thread = bool(start_thread and _thread is not None)
        if self._want_thread:
            self.start_read_thread()

    def temp_c(self, data):
        # Datasheet decode from max6675.py. No old FACTOR/FIX correction.
        try:
            temp = decode_bytes(data)
        except OpenThermocoupleError:
            return config.temp_sens.fault_data
        # Display uses whole degrees from the latest valid sample.
        return round(temp)

    def temp_add(self, temp):
        # Keep a short history for the serial print. The shown value is
        # the latest sample, so the display does not wait for 30 reads.
        self.temp_samples.append(temp)
        if len(self.temp_samples) > config.temp_sens.len_array:
            self.temp_samples = self.temp_samples[-config.temp_sens.len_array:]
        self.temp = temp
        self._show_latest()

    def _show_latest(self):
        # Write the display as soon as a valid sample is ready.
        # Do not wait for the 1 s main loop.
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
        # Computer tests have no ticks_ms.
        import time as time_mod
        return int(time_mod.time() * 1000)

    def _ms_since(self, then_ms):
        now_ms = self._now_ms()
        if ticks_diff is not None:
            return ticks_diff(now_ms, then_ms)
        return now_ms - then_ms

    def _wait_for_conversion(self):
        # Keep CS high long enough for the MAX6675 to finish a conversion.
        if CONVERSION_WAIT_MS <= 0:
            return
        if self._last_cs_high_ms is None:
            return
        remain_ms = CONVERSION_WAIT_MS - self._ms_since(self._last_cs_high_ms)
        if remain_ms > 0:
            sleep(remain_ms / 1000.0)

    def read_once(self):
        # Same SPI read as the recovered loop: CS low, 4 bytes, CS high.
        # Wait first so this read is a new conversion, not the old word.
        self._wait_for_conversion()
        data = bytearray(4)
        self.cs.low()
        self.spi.readinto(data)
        self.cs.high()
        temp = self.temp_c(data)
        self.temp_add(temp)
        now_ms = self._now_ms()
        self._last_read_ms = now_ms
        self._last_cs_high_ms = now_ms
        return temp

    def start_read_thread(self):
        # Start the sample thread. A later stop can call this again.
        if not self._want_thread:
            return False
        if self._thread_running:
            return True
        # Mark running before the thread starts, so a second call
        # does not start a second sample thread.
        self._thread_running = True
        try:
            _thread.start_new_thread(self._read, [])
            return True
        except Exception as e:
            self._thread_running = False
            print(e)
            return False

    def _reads_are_stale(self):
        # No sample yet, or no sample for one main-loop second.
        if self._last_read_ms is None:
            return True
        stale_after_ms = int(config.main.loop_delay * 1000)
        return self._ms_since(self._last_read_ms) > stale_after_ms

    def ensure_reads(self):
        # get_temp used to return the last stored value only.
        # If the read thread stopped, that last value stayed forever.
        if not self._want_thread:
            # Tests and any run with no thread still take a fresh SPI read.
            self.read_once()
            return
        thread_stopped = not self._thread_running
        stale = self._reads_are_stale()
        if thread_stopped:
            print('SENSOR {}: read thread stopped, restarting'.format(self.spi_num))
            self.start_read_thread()
        if thread_stopped or stale:
            # Read in this loop so a dead thread cannot freeze the last temp.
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
                    # Do not spin if a read keeps failing.
                    sleep(config.temp_sens.sample_interval)
        finally:
            # KeyboardInterrupt is not an Exception, so it leaves this loop.
            # Mark the thread stopped so the main loop can restart it.
            self._thread_running = False

    def get_temp(self):
        self.ensure_reads()
        print(self.temp)
        print(self.temp_samples)
        self.display.display_temp(self.temp)
        return self.temp
