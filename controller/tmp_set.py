# Set temperature control for the stove valve.
# There is no old tmp_set.py to restore. This is new code.
#
# Live button test found plus and minus swapped on the first pin names.
# Plus button: Y12 and 5V. A press reads high.
# Minus button: Y11 and 5V. A press reads high.
# Display 3: clock Y3, data Y4. This display shows the set temperature.
# Set temp is 40 to 99, so two digits. The third digit stays off.
# The rightmost digit shows the mode: 1 for one sensor, 2 for two sensors.
# Set temp stays between 40 and 99.
# Last set point is saved in set_temp.txt and read on start.
# Hold a button to keep changing the set temperature.
# Show the set temperature normally.
# Above 99: blink HI 3 times, with 0.5 seconds between each blink, then show 99.
# Below 40: blink LO 3 times, with 0.5 seconds between each blink, then show 40.
# HI and LO blink only when a limit is hit. The set temperature stays on otherwise.

from config import config

try:
    from time import sleep
except ImportError:
    sleep = None

try:
    from time import ticks_ms
except ImportError:
    ticks_ms = None

try:
    from time import monotonic
except ImportError:
    monotonic = None

try:
    import _thread
except ImportError:
    _thread = None


def default_now():
    # Pyboard uses ticks_ms. Computer tests can use monotonic.
    if ticks_ms is not None:
        return ticks_ms() / 1000.0
    if monotonic is None:
        return 0
    return monotonic()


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
        hold_delay=None,
        hold_repeat=None,
        now_fn=None,
        mode=1,
    ):
        self.path = path
        self.display = display
        self.sleep_fn = sleep_fn
        self.mode = 1
        self.min_temp = config.tmp_set.min if min_temp is None else min_temp
        self.max_temp = config.tmp_set.max if max_temp is None else max_temp
        self.default_temp = config.tmp_set.default if default_temp is None else default_temp
        self.blink_times = config.tmp_set.wrn_blk_times if blink_times is None else blink_times
        self.blink_delay = config.tmp_set.wrn_blk_delay if blink_delay is None else blink_delay
        self.hold_delay = config.tmp_set.hold_delay if hold_delay is None else hold_delay
        self.hold_repeat = config.tmp_set.hold_repeat if hold_repeat is None else hold_repeat
        self.now_fn = default_now if now_fn is None else now_fn
        self.set_temp = self.default_temp
        self._plus_was_down = False
        self._minus_was_down = False
        self._plus_held_since = None
        self._minus_held_since = None
        self._plus_last_step = None
        self._minus_last_step = None
        self._dirty = False
        self._blinking = False
        self._last_shown = None
        self.set_mode(mode, show=False)
        self.load()

    def set_mode(self, mode, show=True):
        # Mode digit is 1 for one sensor, 2 for two sensors.
        new_mode = 2 if int(mode) == 2 else 1
        changed = new_mode != self.mode
        self.mode = new_mode
        # Do not redraw when the mode did not change. That kept the
        # green display flashing. Also do not redraw during a HI/LO blink.
        if show and changed and not self._blinking:
            self.show_temp()

    def display_text(self, left):
        # Two characters, third digit off, mode on the rightmost digit.
        text = str(left)
        if len(text) < 2:
            text = '{:>2}'.format(text)
        return '{}{}{}'.format(text[:2], ' ', self.mode)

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
        try:
            import os
            os.sync()
        except (ImportError, AttributeError, OSError):
            pass
        self._dirty = False

    def show_temp(self, force=False):
        # Normal view: the set temperature. Skip a rewrite of the same text
        # so the display stays steady.
        if self._blinking and not force:
            return
        text = self.display_text('{:2d}'.format(self.set_temp))
        if not force and text == self._last_shown:
            return
        self.display.show(text)
        self._last_shown = text

    def blink(self, text):
        # Blink means show the text, then blank, this many times.
        # 0.5 seconds is the gap between each blink.
        shown = self.display_text(text)
        count = 0
        while count < self.blink_times:
            self.display.show(shown)
            self.sleep_fn(self.blink_delay)
            self.display.show('')
            self._last_shown = ''
            self.sleep_fn(self.blink_delay)
            count += 1

    def blink_limit(self, text):
        # Show the set temperature, blink HI or LO, then return to the set temperature.
        self.show_temp(force=True)
        self._blinking = True
        try:
            self.blink(text)
        finally:
            self._blinking = False
        self.show_temp(force=True)

    def load(self):
        text = self.read_saved_text().strip()
        if text == '':
            self.set_temp = self.default_temp
            self.save()
            self.blink('{:2d}'.format(self.set_temp))
            self.show_temp(force=True)
            return

        try:
            value = int(text)
        except ValueError:
            self.set_temp = self.default_temp
            self.save()
            self.blink('{:2d}'.format(self.set_temp))
            self.show_temp(force=True)
            return

        if value > self.max_temp:
            self.set_temp = self.max_temp
            self.save()
            self.blink_limit('HI')
            return

        if value < self.min_temp:
            self.set_temp = self.min_temp
            self.save()
            self.blink_limit('LO')
            return

        self.set_temp = value
        self.show_temp()

    def reload_from_file(self):
        # Bench test only. Read a saved set point with no HI/LO blink.
        text = self.read_saved_text().strip()
        if text == '':
            return self.set_temp
        try:
            value = int(text)
        except ValueError:
            return self.set_temp
        if value < self.min_temp or value > self.max_temp:
            return self.set_temp
        if value != self.set_temp:
            self.set_temp = value
            self.show_temp()
        return self.set_temp

    def change(self, delta, blink_limit=True, save=True):
        new_temp = self.set_temp + delta
        if new_temp > self.max_temp:
            self.set_temp = self.max_temp
            if save:
                self.save()
            else:
                self._dirty = True
            if blink_limit:
                self.blink_limit('HI')
            else:
                self.show_temp()
            return self.set_temp
        if new_temp < self.min_temp:
            self.set_temp = self.min_temp
            if save:
                self.save()
            else:
                self._dirty = True
            if blink_limit:
                self.blink_limit('LO')
            else:
                self.show_temp()
            return self.set_temp
        self.set_temp = new_temp
        if save:
            self.save()
        else:
            self._dirty = True
        self.show_temp()
        return self.set_temp

    def _repeat_due(self, now, held_since, last_step):
        if held_since is None or last_step is None:
            return False
        # Small slack so 0.2 second steps still count after float rounding.
        slack = 0.000001
        if (now - held_since) + slack < self.hold_delay:
            return False
        return (now - last_step) + slack >= self.hold_repeat

    def poll(self, plus_down, minus_down, now=None):
        # First press steps once. Holding the button keeps stepping after hold_delay.
        if now is None:
            now = self.now_fn()
        plus_edge = plus_down and not self._plus_was_down
        minus_edge = minus_down and not self._minus_was_down
        plus_release = (not plus_down) and self._plus_was_down
        minus_release = (not minus_down) and self._minus_was_down
        self._plus_was_down = plus_down
        self._minus_was_down = minus_down

        if self._blinking:
            return self.set_temp

        if plus_edge and minus_edge:
            return self.set_temp

        if plus_edge:
            self._plus_held_since = now
            self._plus_last_step = now
            self.change(1, blink_limit=True, save=False)
        elif plus_down and self._repeat_due(now, self._plus_held_since, self._plus_last_step):
            self._plus_last_step = now
            # Hold at the limit should not blink HI or LO on every repeat.
            self.change(1, blink_limit=False, save=False)
        elif not plus_down:
            self._plus_held_since = None
            self._plus_last_step = None

        if minus_edge:
            self._minus_held_since = now
            self._minus_last_step = now
            self.change(-1, blink_limit=True, save=False)
        elif minus_down and self._repeat_due(now, self._minus_held_since, self._minus_last_step):
            self._minus_last_step = now
            self.change(-1, blink_limit=False, save=False)
        elif not minus_down:
            self._minus_held_since = None
            self._minus_last_step = None

        if (plus_release or minus_release) and self._dirty:
            self.save()
        return self.set_temp


class TMPSET:
    """Board wrapper. main.py imports this name."""

    PLUS_PIN = 'Y12'
    MINUS_PIN = 'Y11'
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
        now_fn=None,
        mode=1,
    ):
        self.plus = plus
        self.minus = minus
        self.display = display
        self.path = config.tmp_set.set_temp_file if path is None else path
        self.sleep_fn = sleep if sleep_fn is None else sleep_fn
        self.now_fn = default_now if now_fn is None else now_fn
        if start_thread is None:
            start_thread = plus is None and minus is None and display is None

        if self.plus is None or self.minus is None or self.display is None:
            self._setup_hardware()

        self.control = SetTempControl(
            path=self.path,
            display=self.display,
            sleep_fn=self.sleep_fn,
            now_fn=self.now_fn,
            mode=mode,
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

    def set_mode(self, mode):
        self.control.set_mode(mode)

    def poll(self):
        return self.control.poll(
            self._button_down(self.plus),
            self._button_down(self.minus),
            now=self.now_fn(),
        )

    def _poll_loop(self):
        while True:
            self.poll()
            self.sleep_fn(config.tmp_set.sample_interval)

    def _sim_mode(self):
        # Bench test writes sim_temp.txt. Missing file keeps the normal path.
        try:
            handle = open('sim_temp.txt', 'r')
        except OSError:
            return False
        handle.close()
        return True

    def get_temp(self):
        # main.py calls this each loop. Poll here too, in case the thread is off.
        self.poll()
        # Sim mode can reload set_temp.txt. The bench sequence still wins in main.py.
        if self._sim_mode():
            self.control.reload_from_file()
        return self.control.set_temp
