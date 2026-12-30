# Set temperature control for the stove valve.
# There is no old tmp_set.py to restore. This is new code.
#
# Plus button: Y11 and 5V. A press reads high.
# Minus button: Y12 and 5V. A press reads high.
# Display 3: clock Y3, data Y4. This display shows the set temperature.
# Set temp stays between 55 and 99.
# Last set point is saved in set_temp.txt and read on start.

from config import config

try:
    from time import sleep
except ImportError:
    sleep = None

try:
    import _thread
except ImportError:
    _thread = None


class SetTempControl:
    """Set-temp rules with no board pins. Tests use this class."""

    def __init__(
        self,
        path,
        display,
        sleep_fn,
        min_temp=None,
        max_temp=None,
        default_temp=None,
        blink_times=None,
        blink_delay=None,
    ):
        self.path = path
        self.display = display
        self.sleep_fn = sleep_fn
        self.min_temp = config.tmp_set.min if min_temp is None else min_temp
        self.max_temp = config.tmp_set.max if max_temp is None else max_temp
        self.default_temp = config.tmp_set.default if default_temp is None else default_temp
        self.blink_times = config.tmp_set.wrn_blk_times if blink_times is None else blink_times
        self.blink_delay = config.tmp_set.wrn_blk_delay if blink_delay is None else blink_delay
        self.set_temp = self.default_temp
        self._plus_was_down = False
        self._minus_was_down = False
        self.load()

    def read_saved_text(self):
        try:
            handle = open(self.path, 'r')
        except OSError:
            return ''
        try:
            return handle.read()
        finally:
            handle.close()

    def save(self):
        handle = open(self.path, 'w')
        try:
            handle.write('{}\n'.format(self.set_temp))
        finally:
            handle.close()

    def show_temp(self):
        self.display.show('{: >2d}'.format(self.set_temp))

    def blink(self, text):
        # Blink means show the text, then blank, this many times.
        count = 0
        while count < self.blink_times:
            self.display.show(text)
            self.sleep_fn(self.blink_delay)
            self.display.show('')
            self.sleep_fn(self.blink_delay)
            count += 1

    def load(self):
        text = self.read_saved_text().strip()
        if text == '':
            self.set_temp = self.default_temp
            self.save()
            self.blink('{: >2d}'.format(self.set_temp))
            self.show_temp()
            return

        try:
            value = int(text)
        except ValueError:
            self.set_temp = self.default_temp
            self.save()
            self.blink('{: >2d}'.format(self.set_temp))
            self.show_temp()
            return

        if value > self.max_temp:
            self.set_temp = self.max_temp
            self.save()
            self.blink('HI')
            self.show_temp()
            return

        if value < self.min_temp:
            self.set_temp = self.min_temp
            self.save()
            self.blink('LO')
            self.show_temp()
            return

        self.set_temp = value
        self.show_temp()

    def change(self, delta):
        new_temp = self.set_temp + delta
        if new_temp > self.max_temp:
            self.blink('HI')
            self.set_temp = self.max_temp
            self.save()
            self.show_temp()
            return self.set_temp
        if new_temp < self.min_temp:
            self.blink('LO')
            self.set_temp = self.min_temp
            self.save()
            self.show_temp()
            return self.set_temp
        self.set_temp = new_temp
        self.save()
        self.show_temp()
        return self.set_temp

    def poll(self, plus_down, minus_down):
        # One step for each new press. Holding the button does not keep stepping.
        plus_edge = plus_down and not self._plus_was_down
        minus_edge = minus_down and not self._minus_was_down
        self._plus_was_down = plus_down
        self._minus_was_down = minus_down
        if plus_edge and minus_edge:
            return self.set_temp
        if plus_edge:
            return self.change(1)
        if minus_edge:
            return self.change(-1)
        return self.set_temp


class TMPSET:
    """Board wrapper. main.py imports this name."""

    PLUS_PIN = 'Y11'
    MINUS_PIN = 'Y12'
    DISPLAY_CLK = 'Y3'
    DISPLAY_DIO = 'Y4'

    def __init__(
        self,
        plus=None,
        minus=None,
        display=None,
        path=None,
        sleep_fn=None,
        start_thread=None,
    ):
        self.plus = plus
        self.minus = minus
        self.display = display
        self.path = config.tmp_set.set_temp_file if path is None else path
        self.sleep_fn = sleep if sleep_fn is None else sleep_fn
        if start_thread is None:
            start_thread = plus is None and minus is None and display is None

        if self.plus is None or self.minus is None or self.display is None:
            self._setup_hardware()

        self.control = SetTempControl(
            path=self.path,
            display=self.display,
            sleep_fn=self.sleep_fn,
        )

        if start_thread and _thread is not None:
            _thread.start_new_thread(self._poll_loop, [])

    def _setup_hardware(self):
        from machine import Pin
        from tm1637 import TM1637

        # Buttons join the pin to 5V, so use pull-down and treat high as pressed.
        self.plus = Pin(getattr(Pin.board, self.PLUS_PIN), Pin.IN, Pin.PULL_DOWN)
        self.minus = Pin(getattr(Pin.board, self.MINUS_PIN), Pin.IN, Pin.PULL_DOWN)
        self.display = TM1637(
            clk=getattr(Pin.board, self.DISPLAY_CLK),
            dio=getattr(Pin.board, self.DISPLAY_DIO),
        )

    def _button_down(self, pin):
        return pin.value() == 1

    def poll(self):
        return self.control.poll(
            self._button_down(self.plus),
            self._button_down(self.minus),
        )

    def _poll_loop(self):
        while True:
            self.poll()
            self.sleep_fn(config.tmp_set.sample_interval)

    def get_temp(self):
        # main.py calls this each loop. Poll here too, in case the thread is off.
        self.poll()
        return self.control.set_temp
