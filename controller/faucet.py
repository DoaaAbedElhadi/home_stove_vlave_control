from config import config
from time import sleep
from relay import RELAY

try:
    from time import time as wall_time
except ImportError:
    wall_time = None

try:
    from machine import Pin
except ImportError:
    Pin = None

class FAU():
    def __init__(
        self,
        relay_1=None,
        relay_2=None,
        sleep_fn=None,
        close_on_start=True,
        clock_fn=None,
    ):
        self.sleep_fn = sleep if sleep_fn is None else sleep_fn
        if clock_fn is not None:
            self.clock_fn = clock_fn
        elif wall_time is not None:
            self.clock_fn = wall_time
        else:
            self.clock_fn = lambda: 0

        self.end_drive = None

        self.hold_until = None
        if relay_1 is None or relay_2 is None:
            # Relay 1 X12, relay 2 X11, both active-low.
            self.ctr_1 = Pin(Pin.board.X12, Pin.OUT)
            self.ctr_2 = Pin(Pin.board.X11, Pin.OUT)
            self.relay_1 = RELAY(self.ctr_1, active_low=True)
            self.relay_2 = RELAY(self.ctr_2, active_low=True)
        else:
            self.relay_1 = relay_1
            self.relay_2 = relay_2

        if close_on_start:
            self._start_close_drive()
            self.sleep_fn(config.fau.close_travel_time)
            self._stop_drive()

        self.current_position = 0
        self.lower_position = config.fau.lower_position

    def _now(self):
        return self.clock_fn()

    def _is_holding(self):
        if self.hold_until is None:
            return False
        return self._now() < self.hold_until

    def _begin_hold(self):
        self._stop_drive()
        self.hold_until = self._now() + config.fau.hold_seconds

    def _stop_drive(self):
        self.relay_1.deactivate()
        self.relay_2.deactivate()
        self.end_drive = None

    def _start_close_drive(self):
        self.relay_1.activate()
        self.relay_2.activate()
        self.end_drive = 'close'

    def _start_open_drive(self):
        self.relay_2.deactivate()
        self.relay_1.activate()
        self.end_drive = 'open'

    def close(self, time):
        self.hold_until = None
        self._start_close_drive()
        self.sleep_fn(time)
        self._begin_hold()

    def open(self, time):
        self.hold_until = None
        self._start_open_drive()
        self.sleep_fn(time)
        self._begin_hold()

    def _close_seconds(self, position_delta):
        if config.fau.open_travel_time == 0:
            return 0
        return position_delta * config.fau.close_travel_time / config.fau.open_travel_time

    def _leave_end_drive(self):
        if self.end_drive == 'close':
            self._stop_drive()
            self.current_position = 0
        elif self.end_drive == 'open':
            self._stop_drive()

    def positioning(self, new_position):
        if new_position < 0:
            new_position = 0
        if new_position > config.fau.open_travel_time:
            new_position = config.fau.open_travel_time

        full_travel = config.fau.open_travel_time

        if self._is_holding() and self.end_drive is None:
            return

        if new_position == 0:
            self.hold_until = None
            if self.end_drive != 'close':
                if self.end_drive is not None:
                    self._stop_drive()
                self._start_close_drive()
            else:
                self._start_close_drive()
            self.current_position = 0
            return

        if new_position == full_travel:
            self._leave_end_drive()
            if self.current_position < full_travel:
                remain = full_travel - self.current_position
                self.open(remain)
            else:
                self._stop_drive()
            self.current_position = full_travel
            return

        self._leave_end_drive()

        if new_position > self.current_position:
            self.open(new_position - self.current_position)
        elif new_position < self.current_position:
            self.close(self._close_seconds(self.current_position - new_position))
        else:
            self._stop_drive()
            return

        self.current_position = new_position

    def _relay_is_on(self, relay):
        if hasattr(relay, 'is_on'):
            return relay.is_on()
        return bool(getattr(relay, 'active', False))

    def relay_states(self):
        return (
            self._relay_is_on(self.relay_1),
            self._relay_is_on(self.relay_2),
        )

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
