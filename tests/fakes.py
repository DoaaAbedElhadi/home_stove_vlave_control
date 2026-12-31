# Fake parts so unit tests can run without the pyboard.


class FakeDisplay:
    def __init__(self):
        self.shown = []

    def show(self, text):
        self.shown.append(text)

    def blink_texts(self):
        # A blink is show text, then show blank.
        texts = []
        i = 0
        while i < len(self.shown) - 1:
            if self.shown[i] != '' and self.shown[i + 1] == '':
                texts.append(self.shown[i])
                i += 2
            else:
                i += 1
        return texts


class FakePin:
    def __init__(self, value=0):
        self._value = value

    def value(self, new_value=None):
        if new_value is None:
            return self._value
        self._value = new_value
        return None

    def press(self):
        self._value = 1

    def release(self):
        self._value = 0


class FakeRelay:
    def __init__(self):
        self.actions = []
        self.active = False

    def activate(self):
        self.actions.append('on')
        self.active = True

    def deactivate(self):
        self.actions.append('off')
        self.active = False

    def is_on(self):
        return self.active


class FakeSleep:
    def __init__(self):
        self.calls = []
        self.during = []
        self.watch = None

    def __call__(self, seconds):
        self.calls.append(seconds)
        if self.watch is not None:
            self.during.append(self.watch())


class FakeClock:
    def __init__(self, now=0.0):
        self.now = now

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


class FakeCs:
    def __init__(self):
        self.low_count = 0
        self.high_count = 0

    def low(self):
        self.low_count += 1

    def high(self):
        self.high_count += 1


class FakeSpi:
    def __init__(self, data):
        self.data = list(data)
        self.reads = 0

    def set_bytes(self, data):
        self.data = list(data)

    def readinto(self, buf):
        for i, value in enumerate(self.data):
            buf[i] = value
        self.reads += 1


class FakeTempDisplay:
    def __init__(self):
        self.shown = []
        self.temps = []

    def show(self, text):
        self.shown.append(text)

    def temperature(self, temp):
        self.temps.append(temp)

    def display_temp(self, temp):
        self.show('')
        self.temperature(temp)

