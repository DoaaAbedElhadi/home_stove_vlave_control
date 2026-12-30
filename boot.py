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

# Default script after boot.py. If this is not called, main.py still runs.
pyb.main('main.py')

# Keep USB serial + USB drive. Do not use VCP+HID: that mode hides the drive.
pyb.usb_mode('VCP+MSC')
