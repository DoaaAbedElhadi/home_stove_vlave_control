# Valve move code for the working controller.
# Recovered copy stays in recovered-pyboard/faucet.py.
# Open uses open_travel_time. Close uses close_travel_time.
# Do not use one shared range.
# Target position stays between 0 and open_travel_time.
# Start still closes for close_travel_time.
# Target 0 keeps closing with no time limit until a new target is needed.
# Target full travel keeps opening with no time limit until a new target is needed.
# Those end drives do not sleep, so the main loop can still read temperature.
# Middle positions still use timed steps.

from config import config
from time import sleep
from relay import RELAY

try:
    from machine import Pin
except ImportError:
    Pin = None


class FAU():

    def __init__(self, relay_1=None, relay_2=None, sleep_fn=None, close_on_start=True):
        self.sleep_fn = sleep if sleep_fn is None else sleep_fn
        # None, 'close', or 'open'. End drives stay on across loops.
        self.end_drive = None
        if relay_1 is None or relay_2 is None:
            self.ctr_1 = Pin(Pin.board.X12, Pin.OUT)
            self.ctr_2 = Pin(Pin.board.X11, Pin.OUT)
            self.relay_1 = RELAY(self.ctr_1, active_low=True)
            self.relay_2 = RELAY(self.ctr_2, active_low=True)
        else:
            self.relay_1 = relay_1
            self.relay_2 = relay_2

        if close_on_start:
            self.close(config.fau.close_travel_time)

        self.current_position = 0
        self.lower_position = config.fau.lower_position

    def _stop_drive(self):
        self.relay_1.deactivate()
        self.relay_2.deactivate()
        self.end_drive = None

    def _start_close_drive(self):
        # Close: both relays on.
        self.relay_1.activate()
        self.relay_2.activate()
        self.end_drive = 'close'

    def _start_open_drive(self):
        # Open: relay 2 off, relay 1 on.
        self.relay_2.deactivate()
        self.relay_1.activate()
        self.end_drive = 'open'

    def close(self, time):
        self._start_close_drive()
        self.sleep_fn(time)
        self._stop_drive()

    def open(self, time):
        self._start_open_drive()
        self.sleep_fn(time)
        self._stop_drive()

    def _close_seconds(self, position_delta):
        # Position units follow open travel. Close time can differ later.
        if config.fau.open_travel_time == 0:
            return 0
        return position_delta * config.fau.close_travel_time / config.fau.open_travel_time

    def _leave_end_drive(self):
        # After an end drive, the valve is treated as at that end.
        if self.end_drive == 'close':
            self._stop_drive()
            self.current_position = 0
        elif self.end_drive == 'open':
            self._stop_drive()
            self.current_position = config.fau.open_travel_time

    def positioning(self, new_position):
        # Keep the target between 0 and full travel. Closed is 0.
        if new_position < 0:
            new_position = 0
        if new_position > config.fau.open_travel_time:
            new_position = config.fau.open_travel_time

        full_travel = config.fau.open_travel_time

        # 0%: keep closing. No time limit. Do not block the main loop.
        if new_position == 0:
            if self.end_drive != 'close':
                if self.end_drive is not None:
                    self._stop_drive()
                self._start_close_drive()
            else:
                # Keep the close relays on across loops.
                self._start_close_drive()
            self.current_position = 0
            return

        # 100%: keep opening. No time limit. Do not block the main loop.
        if new_position == full_travel:
            if self.end_drive != 'open':
                if self.end_drive is not None:
                    self._stop_drive()
                self._start_open_drive()
            else:
                # Keep the open relays on across loops.
                self._start_open_drive()
            self.current_position = full_travel
            return

        # Middle target. Stop any endless end drive, then use a timed step.
        self._leave_end_drive()

        if new_position > self.current_position:
            self.open(new_position - self.current_position)
        elif new_position < self.current_position:
            self.close(self._close_seconds(self.current_position - new_position))

        self.current_position = new_position

    def get_current_position(self):
        return self.current_position

    def set_lowr_position(self, update, inc, dec):
        if inc and not dec and not self.lower_position >= config.fau.open_travel_time:
            self.lower_position += 1
        elif dec and not inc and not self.lower_position <= 0:
            self.lower_position -= 1
        if update:
            self.positioning(self.lower_position)
        return self.lower_position
