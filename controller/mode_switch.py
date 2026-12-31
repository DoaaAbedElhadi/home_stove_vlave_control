STABLE_READS = 3

class ModeSwitch:
    def __init__(self, stable_reads=None):
        self.stable_reads = STABLE_READS if stable_reads is None else stable_reads

        self.mode = 1
        self._candidate = None
        self._count = 0

    def update(self, pin_value):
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
        values = list(pin_values)
        if not values:
            return self.mode
        first = values[0]
        for value in values:
            if value != first:
                self._candidate = None
                self._count = 0
                return self.mode
        return self.update(first)
