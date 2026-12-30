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

    def activate(self):
        self.actions.append('on')

    def deactivate(self):
        self.actions.append('off')


class FakeSleep:
    def __init__(self):
        self.calls = []

    def __call__(self, seconds):
        self.calls.append(seconds)
