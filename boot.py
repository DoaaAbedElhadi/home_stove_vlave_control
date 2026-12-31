# boot.py -- run on boot to configure USB and filesystem
# Put app code in main.py
#
# Replacement for the stove valve pyboard v1.1.
# The recovered board boot.py is all 0xFF bytes and is not valid Python.
# Keep that recovered copy in recovered-pyboard/boot.py. Do not copy it back.
#
# Official default USB mode is VCP+MSC: serial port plus USB flash drive.
# Docs: https://docs.micropython.org/en/latest/pyboard/tutorial/usb_mouse.html
# USB mode API: https://docs.micropython.org/en/latest/library/pyb.html
#
# The controller is standalone. It does not need the iMac or an iPad.
# boot.py must exit. After it exits, USB is set up, then main.py runs.
# This works with or without a computer attached.
# USB drive mode stays on so files can still be copied later.
#
# On boot, check main.py. A short file must not run.
# If USB is not connected, restore main.py from main.ok when that copy is good.
# If restore cannot run, refuse to start main.py.
# A USB read error must not stop boot.py. Do not treat that as a cut.
# Do not write flash while USB is connected.

import pyb

END_MARK = '# MAIN_FILE_END'
GOOD_COPY = 'main.ok'
# pyb.main() with this name skips a missing file and does not run main.py.
REFUSE_MAIN = 'no_main.py'


def usb_host_connected():
    # True when a USB host is connected. Live heating runs have no USB.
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


def read_bytes(path):
    # Return file bytes, or None if the read failed.
    try:
        handle = open(path, 'rb')
    except OSError:
        return None
    try:
        return handle.read()
    except OSError:
        return None
    finally:
        try:
            handle.close()
        except OSError:
            pass


def is_complete(data):
    # A full main.py ends with the end mark. A cut file does not.
    if not data:
        return False
    return data.rstrip().endswith(END_MARK.encode())


def write_bytes(path, data):
    handle = open(path, 'wb')
    try:
        handle.write(data)
    finally:
        handle.close()
    try:
        import os
        os.sync()
    except (ImportError, AttributeError, OSError):
        pass


def save_good_copy(data):
    # Keep one known good copy. Skip the write when USB is connected.
    if usb_host_connected():
        return False
    current = read_bytes(GOOD_COPY)
    if current == data:
        return True
    try:
        write_bytes(GOOD_COPY, data)
    except OSError:
        print('BOOT: main.ok write fail')
        return False
    return read_bytes(GOOD_COPY) == data


def restore_main():
    # Copy main.ok back to main.py. Used after a power cycle with no USB.
    good = read_bytes(GOOD_COPY)
    if not is_complete(good):
        return False
    try:
        write_bytes('main.py', good)
    except OSError:
        print('BOOT: main.py restore fail')
        return False
    return read_bytes('main.py') == good


def refuse_main():
    # Do not run a short main.py.
    print('BOOT: refuse short main.py')
    pyb.main(REFUSE_MAIN)


def guard_main():
    data = read_bytes('main.py')
    if data is None:
        # USB read error, or a missing file that boot.py cannot judge.
        return
    if is_complete(data):
        save_good_copy(data)
        return
    print('BOOT: main.py cut')
    restored = False
    if not usb_host_connected():
        restored = restore_main()
        if restored:
            print('BOOT: main.py restored')
    if not restored:
        refuse_main()


guard_main()

# Default script after boot.py. If this is not called, main.py still runs.
# refuse_main() already set a different name. Do not override that.
if pyb.main() != REFUSE_MAIN:
    pyb.main('main.py')

# Keep USB serial + USB drive. Do not use VCP+HID: that mode hides the drive.
pyb.usb_mode('VCP+MSC')
