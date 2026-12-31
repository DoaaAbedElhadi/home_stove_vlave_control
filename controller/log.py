# Small local log for offline debug.
# File: /flash/log.txt on the pyboard.
# Live runs have no Mac. Write the log on pyboard flash only.
# Do not write the live log on the iMac.
# Write when a value changes, or every interval_s seconds.
# Do not write every main loop. That would fill the small flash.
# Cap the file at max_bytes. Drop the oldest lines when it is full.
# On start, log boot.py and main.py sizes. A file check matters then.
# Do not write flash while USB is connected. The USB drive and the
# board must not write the filesystem at the same time.

from config import config

try:
    from time import time as wall_time
except ImportError:
    wall_time = None

try:
    import os
except ImportError:
    os = None


def usb_host_connected():
    # True when a USB host is connected. Live heating runs have no USB.
    try:
        import pyb
    except ImportError:
        return False
    try:
        if pyb.USB_VCP().isconnected():
            return True
    except Exception:
        pass
    try:
        pin = pyb.Pin(pyb.Pin.board.USB_VBUS, pyb.Pin.IN)
        return pin.value() == 1
    except Exception:
        return False


def flash_path(name):
    # On the pyboard, files live under /flash. Computer tests have no /flash.
    if os is None:
        return name
    try:
        os.stat(config.log.flash_dir)
        return config.log.flash_dir + '/' + name
    except (OSError, AttributeError):
        return name


def board_log_path():
    return flash_path(config.log.file)


def file_size(path):
    # Return the file size in bytes, or -1 if the file is missing.
    try:
        handle = open(path, 'rb')
    except OSError:
        return -1
    try:
        return len(handle.read())
    finally:
        handle.close()


def trim_text(text, max_bytes):
    # Keep the newest bytes. Drop a partial first line when possible.
    if len(text) <= max_bytes:
        return text
    start = len(text) - max_bytes
    cut = text.find('\n', start)
    if cut < 0 or cut + 1 >= len(text):
        return text[start:]
    return text[cut + 1:]


def on_off(flag):
    if flag:
        return 'on'
    return 'off'


class BoardLog():

    def __init__(
        self,
        path=None,
        max_bytes=None,
        interval_s=None,
        clock_fn=None,
        usb_fn=None,
    ):
        self.path = board_log_path() if path is None else path
        self.max_bytes = config.log.max_bytes if max_bytes is None else max_bytes
        self.interval_s = (
            config.log.interval_s if interval_s is None else interval_s
        )
        if clock_fn is not None:
            self.clock_fn = clock_fn
        elif wall_time is not None:
            self.clock_fn = wall_time
        else:
            self.clock_fn = lambda: 0
        self.usb_fn = usb_host_connected if usb_fn is None else usb_fn
        self.last_values = None
        self.last_write_at = None

    def now(self):
        return self.clock_fn()

    def values(self, set_temp, sens_1, sens_2, target, relay_1_on, relay_2_on):
        return (
            set_temp,
            sens_1,
            sens_2,
            target,
            bool(relay_1_on),
            bool(relay_2_on),
        )

    def reason_for(self, values, now, force_reason=None):
        # None means skip this loop. Do not write every second.
        if force_reason:
            return force_reason
        if self.last_values is None:
            return 'boot'
        if values != self.last_values:
            return 'change'
        if self.last_write_at is None:
            return 'interval'
        if now - self.last_write_at >= self.interval_s:
            return 'interval'
        return None

    def format_line(self, now, values, reason):
        set_temp, sens_1, sens_2, target, relay_1_on, relay_2_on = values
        return 't={} set={} s1={} s2={} tgt={} r1={} r2={} why={}\n'.format(
            int(now),
            set_temp,
            sens_1,
            sens_2,
            target,
            on_off(relay_1_on),
            on_off(relay_2_on),
            reason,
        )

    def read_text(self):
        try:
            handle = open(self.path, 'r')
        except OSError:
            return ''
        try:
            return handle.read()
        finally:
            handle.close()

    def write_text(self, text):
        handle = open(self.path, 'w')
        try:
            handle.write(text)
        finally:
            handle.close()
        if os is not None:
            try:
                os.sync()
            except (AttributeError, OSError):
                pass

    def append_line(self, line):
        text = trim_text(self.read_text() + line, self.max_bytes)
        self.write_text(text)
        return text

    def write_file_sizes(self):
        # A later file check can compare these sizes after a power cycle.
        if self.usb_fn():
            return False
        now = self.now()
        line = 't={} boot.py={} main.py={} why=file\n'.format(
            int(now),
            file_size(flash_path('boot.py')),
            file_size(flash_path('main.py')),
        )
        try:
            self.append_line(line)
        except OSError:
            print('LOG: write fail')
            return False
        return True

    def maybe_write(
        self,
        set_temp,
        sens_1,
        sens_2,
        target,
        relay_1_on,
        relay_2_on,
        force_reason=None,
    ):
        # Live runs have USB unplugged. Skip writes while the iMac is connected.
        if self.usb_fn():
            return False
        now = self.now()
        values = self.values(
            set_temp, sens_1, sens_2, target, relay_1_on, relay_2_on
        )
        reason = self.reason_for(values, now, force_reason)
        if reason is None:
            return False
        line = self.format_line(now, values, reason)
        try:
            self.append_line(line)
        except OSError:
            print('LOG: write fail')
            return False
        self.last_values = values
        self.last_write_at = now
        return True
