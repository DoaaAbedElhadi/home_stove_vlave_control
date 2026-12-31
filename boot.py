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

import pyb

# A cut main.py often ends on a flash block. The full file ends with this mark.
# This check cannot stop a parse error, but it prints a clear line first.
# A USB read error must not stop boot.py. main.py still needs to run.
def main_py_complete():
    try:
        handle = open('main.py', 'r')
    except OSError:
        return None
    try:
        text = handle.read()
    except OSError:
        return None
    finally:
        try:
            handle.close()
        except OSError:
            pass
    return text.rstrip().endswith('# MAIN_FILE_END')

complete = main_py_complete()
if complete is False:
    print('BOOT: main.py cut')

# Default script after boot.py. If this is not called, main.py still runs.
pyb.main('main.py')

# Keep USB serial + USB drive. Do not use VCP+HID: that mode hides the drive.
pyb.usb_mode('VCP+MSC')
