# Valve move code for the working controller.
# Recovered copy stays in recovered-pyboard/faucet.py.
# Open uses open_travel_time. Close uses close_travel_time.
# Do not use one shared range.
# Target position stays between 0 and open_travel_time.
# Start still closes for close_travel_time.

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

    def close(self, time):
        self.relay_1.activate()
        self.relay_2.activate()
        self.sleep_fn(time)
        self.relay_1.deactivate()
        self.relay_2.deactivate()

    def open(self, time):
        self.relay_2.deactivate()
        self.relay_1.activate()
        self.sleep_fn(time)
        self.relay_1.deactivate()

    def _close_seconds(self, position_delta):
        # Position units follow open travel. Close time can differ later.
        if config.fau.open_travel_time == 0:
            return 0
        return position_delta * config.fau.close_travel_time / config.fau.open_travel_time

    def positioning(self, new_position):
        # Keep the target between 0 and full travel. Closed is 0.
        if new_position < 0:
            new_position = 0
        if new_position > config.fau.open_travel_time:
            new_position = config.fau.open_travel_time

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
