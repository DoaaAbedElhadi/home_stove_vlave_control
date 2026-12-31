# Small local log for offline debug.
# File: /flash/log.txt on the pyboard.
# Write the log on pyboard flash only.
# Do not write the live log on the iMac.
# Save only new log lines and errors.
# Write when a value changes, or every interval_s seconds.
# Do not write every main loop. That would fill the small flash.
# Cap the file at max_bytes. Drop the oldest lines when it is full.
# Keep a free-space reserve so the log cannot fill the flash.
# The reserve must leave room for a log write after main.ok is on the board.
# Compress the stored log only when that saves space.
# This pyboard firmware can unpack zlib. It cannot compress.
# On start, log boot.py and main.py sizes. A file check matters then.
# Production can use USB only as a power supply, with the 220V supply.
# Write the log in that case. USB power alone is not a USB host.
# Skip flash writes only when a USB host is connected. The USB drive
# and the board must not write the filesystem at the same time.

from config import config

try:
    from time import time as wall_time
except ImportError:
    wall_time = None

try:
    import os
except ImportError:
    os = None

# Marks a compressed log. Plain text logs do not start with this.
COMPRESS_MARK = b'ZL1\n'


def usb_host_connected():
    # True when a computer is using USB serial.
    # USB power alone can raise USB_VBUS. That is not a USB host.
    # Production may use USB only as a power supply. Write the log then.
    try:
        import pyb
    except ImportError:
        return False
    try:
        return bool(pyb.USB_VCP().isconnected())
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


def to_bytes(text):
    if isinstance(text, bytes):
        return text
    return text.encode('utf-8')


def to_text(data):
    if isinstance(data, str):
        return data
    try:
        return data.decode('utf-8')
    except Exception:
        return ''


def compress_bytes(data):
    # Return compressed bytes, or None when this firmware cannot compress.
    raw = to_bytes(data)
    try:
        import zlib
        packed = zlib.compress(raw)
        if packed:
            return packed
    except Exception:
        pass
    try:
        import deflate
    except ImportError:
        return None
    try:
        from io import BytesIO
        out = BytesIO()
        stream = deflate.DeflateIO(out, deflate.ZLIB)
        stream.write(raw)
        stream.close()
        packed = out.getvalue()
        if packed:
            return packed
    except Exception:
        return None
    return None


def decompress_bytes(data):
    # Unpack a zlib stream. uzlib and zlib can both decompress on this board.
    try:
        import zlib
        return zlib.decompress(data)
    except Exception:
        pass
    try:
        import uzlib
        return uzlib.decompress(data)
    except Exception:
        return None


def pack_log(text):
    # Keep plain text unless compression makes a smaller file.
    raw = to_bytes(text)
    packed = compress_bytes(raw)
    if packed is None:
        return raw
    stored = COMPRESS_MARK + packed
    if len(stored) < len(raw):
        return stored
    return raw


def unpack_log(data):
    # Read plain text, or unpack a compressed log.
    if not data:
        return ''
    raw = to_bytes(data)
    if raw.startswith(COMPRESS_MARK):
        plain = decompress_bytes(raw[len(COMPRESS_MARK):])
        if plain is None:
            return ''
        return to_text(plain)
    return to_text(raw)


def flash_free_bytes():
    # Free bytes on pyboard flash. None when this is a computer test.
    if os is None:
        return None
    try:
        info = os.statvfs(config.log.flash_dir)
    except (OSError, AttributeError):
        return None
    block = info[1] or info[0]
    return info[3] * block


class BoardLog():

    def __init__(
        self,
        path=None,
        max_bytes=None,
        interval_s=None,
        clock_fn=None,
        usb_fn=None,
        reserve_bytes=None,
        free_fn=None,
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
        self.reserve_bytes = (
            config.log.reserve_bytes if reserve_bytes is None else reserve_bytes
        )
        self.free_fn = flash_free_bytes if free_fn is None else free_fn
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

    def read_bytes(self):
        try:
            handle = open(self.path, 'rb')
        except OSError:
            return b''
        try:
            return handle.read()
        finally:
            handle.close()

    def read_text(self):
        return unpack_log(self.read_bytes())

    def sync_flash(self):
        if os is None:
            return
        try:
            os.sync()
        except (AttributeError, OSError):
            pass

    def write_bytes(self, data):
        handle = open(self.path, 'wb')
        try:
            handle.write(data)
        finally:
            handle.close()
        self.sync_flash()

    def write_text(self, text):
        self.write_bytes(pack_log(text))

    def space_ok(self, extra_bytes):
        # Skip a write when flash is too full. The log must not crash the board.
        free = self.free_fn()
        if free is None:
            return True
        return free >= (self.reserve_bytes + extra_bytes)

    def stored_size(self):
        size = file_size(self.path)
        if size < 0:
            return 0
        return size

    def enforce_cap(self):
        # Drop old lines when the stored file is over the cap.
        data = self.read_bytes()
        text = unpack_log(data)
        if len(data) <= self.max_bytes and len(text) <= self.max_bytes:
            packed = pack_log(text)
            if packed != data and len(packed) < len(data):
                self.write_bytes(packed)
            return text
        text = trim_text(text, self.max_bytes)
        self.write_text(text)
        return text

    def append_line(self, line):
        # Save only the new line. Rewrite the file only to drop old lines
        # or to store a smaller compressed copy.
        extra = len(line)
        if not self.space_ok(extra):
            self.enforce_cap()
            if not self.space_ok(extra):
                print('LOG: flash low')
                return False
        data = self.read_bytes()
        if data.startswith(COMPRESS_MARK):
            text = trim_text(unpack_log(data) + line, self.max_bytes)
            self.write_text(text)
            return True
        handle = open(self.path, 'ab')
        try:
            handle.write(to_bytes(line))
        finally:
            handle.close()
        self.sync_flash()
        self.enforce_cap()
        return True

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
            return self.append_line(line)
        except OSError:
            print('LOG: write fail')
            return False

    def write_error(self, message):
        # Save one short error line. Do not write every loop.
        if self.usb_fn():
            return False
        text = str(message).replace('\n', ' ')
        if len(text) > 80:
            text = text[:80]
        line = 't={} err={} why=error\n'.format(int(self.now()), text)
        try:
            return self.append_line(line)
        except OSError:
            print('LOG: write fail')
            return False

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
        # Write when USB is only power. Skip writes while a USB host is connected.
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
            wrote = self.append_line(line)
        except OSError:
            print('LOG: write fail')
            return False
        if not wrote:
            return False
        self.last_values = values
        self.last_write_at = now
        return True
