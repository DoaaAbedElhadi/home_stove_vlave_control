# Valve move code for the working controller.
# Recovered copy stays in recovered-pyboard/faucet.py.
# Open uses open_travel_time. Close uses close_travel_time.
# Do not use one shared range.
# Target position stays between 0 and open_travel_time.
# Start still closes for close_travel_time.
# Valve 0%: both relays on. A fully closed valve stays that way.
# Valve 100%: both relays off. Do not leave the open drive on.
# To reach 100%, open with one relay on and one off for the remaining
# travel, then turn both relays off.
# Target 0 keeps closing with no time limit until a new target is needed.
# The close end drive does not sleep, so the main loop can still read temperature.
# Middle positions use timed steps from the current position.
# Relay states, both active-low on X12 and X11:
# - Close: both relays on.
# - Open: relay 1 on, relay 2 off.
# - Hold: both relays off.
# After a middle step, wait the step time, then turn both relays off to hold.
# Hold at least a few seconds before changing position again.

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
        # None or 'close'. Close at 0% stays on across loops.
        # Open is only used while a timed open step is running.
        self.end_drive = None
        # After a middle move, hold until this clock time. None means not holding.
        self.hold_until = None
        if relay_1 is None or relay_2 is None:
            self.ctr_1 = Pin(Pin.board.X12, Pin.OUT)
            self.ctr_2 = Pin(Pin.board.X11, Pin.OUT)
            self.relay_1 = RELAY(self.ctr_1, active_low=True)
            self.relay_2 = RELAY(self.ctr_2, active_low=True)
        else:
            self.relay_1 = relay_1
            self.relay_2 = relay_2

        if close_on_start:
            # Start close uses the close travel time, then both relays off.
            # The main loop then decides the next target.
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
        # Hold: both relays off. Then wait before the next position change.
        self._stop_drive()
        self.hold_until = self._now() + config.fau.hold_seconds

    def _stop_drive(self):
        # Hold state: both relays off.
        self.relay_1.deactivate()
        self.relay_2.deactivate()
        self.end_drive = None

    def _start_close_drive(self):
        # Close: both relays on.
        self.relay_1.activate()
        self.relay_2.activate()
        self.end_drive = 'close'

    def _start_open_drive(self):
        # Open: one relay on and one relay off.
        # Relay 1 on X12 stays on. Relay 2 on X11 stays off.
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
        # Position units follow open travel. Close time can differ later.
        if config.fau.open_travel_time == 0:
            return 0
        return position_delta * config.fau.close_travel_time / config.fau.open_travel_time

    def _leave_end_drive(self):
        # After a close end drive, the valve is treated as closed.
        if self.end_drive == 'close':
            self._stop_drive()
            self.current_position = 0
        elif self.end_drive == 'open':
            self._stop_drive()

    def positioning(self, new_position):
        # Keep the target between 0 and full travel. Closed is 0.
        if new_position < 0:
            new_position = 0
        if new_position > config.fau.open_travel_time:
            new_position = config.fau.open_travel_time

        full_travel = config.fau.open_travel_time

        # After a middle step, hold with both relays off.
        # Do not change position again until the hold time has passed.
        if self._is_holding() and self.end_drive is None:
            return

        # 0%: both relays on. A fully closed valve stays that way.
        # Keep closing. No time limit. Do not block the main loop.
        if new_position == 0:
            self.hold_until = None
            if self.end_drive != 'close':
                if self.end_drive is not None:
                    self._stop_drive()
                self._start_close_drive()
            else:
                # Keep the close relays on across loops.
                self._start_close_drive()
            self.current_position = 0
            return

        # 100%: both relays off. Do not leave the open drive on.
        if new_position == full_travel:
            self._leave_end_drive()
            if self.current_position < full_travel:
                remain = full_travel - self.current_position
                self.open(remain)
            else:
                # Already fully open. Hold with both relays off.
                self._stop_drive()
            self.current_position = full_travel
            return

        # Middle target. Stop a close end drive, then use a timed step.
        self._leave_end_drive()

        if new_position > self.current_position:
            self.open(new_position - self.current_position)
        elif new_position < self.current_position:
            self.close(self._close_seconds(self.current_position - new_position))
        else:
            # Already at this middle position. Keep both relays off.
            self._stop_drive()
            return

        self.current_position = new_position

    def _relay_is_on(self, relay):
        if hasattr(relay, 'is_on'):
            return relay.is_on()
        return bool(getattr(relay, 'active', False))

    def relay_states(self):
        # True means that relay is on.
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
