# Mode switch on pin X1.
# The switch has 3 positions: 1, middle, and 2.
# Middle can bounce between the two pin values.
# Keep the latest stable mode. If there is no latest mode yet, use mode 1.
#
# Pin value 0 is treated as one stable side: mode 1, one sensor.
# Pin value 1 is treated as the other stable side: mode 2, two sensors.
# A mixed or changing reading is treated as middle, and the last mode stays.

# How many matching pin reads count as a stable side.
# This is a code choice for the 3-state switch. It is not a measured time.
STABLE_READS = 3


class ModeSwitch:
    """Hold the latest stable mode for a 3-state toggle."""

    def __init__(self, stable_reads=None):
        self.stable_reads = STABLE_READS if stable_reads is None else stable_reads
        # No latest mode yet: start in mode 1.
        self.mode = 1
        self._candidate = None
        self._count = 0

    def update(self, pin_value):
        # pin_value 0 -> mode 1. pin_value 1 -> mode 2.
        wanted = 2 if pin_value else 1
        if wanted == self._candidate:
            self._count += 1
        else:
            self._candidate = wanted
            self._count = 1
        if self._count >= self.stable_reads:
            self.mode = wanted
        return self.mode

    def update_samples(self, pin_values):
        # If the samples in one read do not agree, the switch is in middle.
        # One loop of matching samples is one stable read, not a full confirm.
        # Middle can sit on one value for a moment, then flip on the next loop.
        values = list(pin_values)
        if not values:
            return self.mode
        first = values[0]
        for value in values:
            if value != first:
                # Middle: keep the latest stable mode. Reset the candidate.
                self._candidate = None
                self._count = 0
                return self.mode
        return self.update(first)
