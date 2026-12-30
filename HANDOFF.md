# Handoff

Nothing was written to the pyboard. The valve was not run.

The controller is treated as standalone for now. It does not need the iMac. iPad control was not added.

## What changed in this step

- Recorded Doaa's latest answers in `plans/stove-valve-control.plan.md`.
- Two-sensor mode: the valve follows both sensors. There is a delta between them. The delta is not constant. No delta number was invented.
- If sensor 2 is hot while the valve is closed, the valve should open. Hot means sensor 2 reached the set point at least.
- The set temperature stays, as in her earlier answer. The new rule does not use only the low and high settings.
- Sensor boards are `MAX6675K`, from Doaa's photo. They are not `MAX31865`. Earlier photo labels that looked like `MAX31865` were wrong or misread.
- Doaa asked which pins drive the other 2 displays. Code says display 1 is CLK `Y1` and DIO `Y2`. Display 2 is CLK `X9` and DIO `X10`. Third display pins are still unknown.
- Doaa asked what SPI is used for. SPI is for the sensor boards. Displays use TM1637 clock and data, not SPI.
- Left these open: LO return to 55, set-point file name, measured travel, calibration, button test, third display pins, SPI wire check.
- Did not write to the physical pyboard. Did not run the valve.

## What `boot.py` does

On a normal boot the pyboard runs `boot.py`, then sets up USB, then runs `main.py`. That is true with or without a computer attached. A USB charger can power the board.

This `boot.py`:

- Names `main.py` as the script to run after boot.
- Keeps USB mode `VCP+MSC`: serial port plus USB flash drive.
- Does not use `VCP+HID`. HID mode hides the USB drive, so files could not be copied later.
- Exits. It does not loop.

Official default `boot.py` text, from the pyboard USB tutorial:

https://docs.micropython.org/en/latest/pyboard/tutorial/usb_mouse.html

```
# boot.py -- run on boot to configure USB and filesystem
# Put app code in main.py

import pyb
#pyb.main('main.py') # main script to run after this one
#pyb.usb_mode('VCP+MSC') # act as a serial and a storage device
#pyb.usb_mode('VCP+HID') # act as a serial device and a mouse
```

The commented `VCP+MSC` line is the default. This project uncomments that mode and keeps the drive.

Boot order: https://docs.micropython.org/en/latest/pyboard/general.html

USB modes: https://docs.micropython.org/en/latest/library/pyb.html

## `tmp_set.py` is still missing

`main.py` still imports `from tmp_set import TMPSET`. `tmp_set.py` is still missing. It was not invented.

A valid `boot.py` lets the board start. `main.py` still cannot run until `tmp_set.py` is restored, or `main.py` is changed so it no longer needs that file.

## Recovered board files

Still in `recovered-pyboard/`:

- `main.py`
- `config.py`
- `faucet.py`
- `relay.py`
- `temp_sens.py`
- `tm1637.py`
- `last_tmp.txt` (empty)
- `lastÿÿýÿ.txt` (2 bytes, ASCII `98`)
- `boot.py` (broken, all `0xFF`)

## Pin names from the recovered code

- Mode: `X1` input. Active sensors = mode + 1.
- Sensor 1 chip-select: `X5`. Old comment: upper sensor. Code bus: `SPI(1)`.
- Sensor 2 chip-select: `Y5`. Old comment: lower sensor. Code bus: `SPI(2)`.
- SPI is for the sensor boards. SPI wire check on the live board is still open.
- Sensor boards: `MAX6675K`, from Doaa's photo.
- Display 1: CLK `Y1`, DIO `Y2`.
- Display 2: CLK `X9`, DIO `X10`.
- Displays use TM1637 clock and data, not SPI.
- Display colors from Doaa: blue inlet, green set temp, red outlet. Third display pins are still unknown.
- Plus button: `Y11` and `5V`. Minus button: `Y12` and `5V`. Button test is still open.
- Set temperature: between 55 and 99, set by the plus and minus buttons. Lower limit 55. High limit 99.
- Faucet relays: `X12` and `X11`. Both active-low.
- Old code travel time: one 105 second value for open and close. Measured times are still open.

## How to test

Do not write these files to the board yet. Do not run the valve.

This step only recorded Doaa's latest answers in the plan. It did not write to the pyboard.

When a later session is allowed to copy files to the board:

1. Keep the controller off the heating system. First tests use that.
2. Copy the new root `boot.py` to the board. Do not copy `recovered-pyboard/boot.py`.
3. Leave USB drive mode on, so the board still appears as a USB drive.
4. Power the board with no computer attached and confirm it boots. `main.py` will still fail until `tmp_set.py` is handled.
5. Use room temperature, or cold or hot water that Doaa brings.
6. Check the water temperature with another thermometer.
7. Do not treat this as a working release.
