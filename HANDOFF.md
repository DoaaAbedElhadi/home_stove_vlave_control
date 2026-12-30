# Handoff

Nothing was written to the pyboard. The valve was not run.

The controller is treated as standalone for now. It does not need the iMac. iPad control was not added.

## What changed in this step

- Added `docs/sensor-check.md`.
- Recovered `temp_sens.py` was read and left unchanged.
- Live decode is MAX6675-style, not MAX31865. The MAX31865 line is only a comment.
- The live bit math does not match the MAX6675 sheet: fault uses D0, then `>> 2`, then `* 0.25`. The sheet uses D2 for open, then D14–D3, then `* 0.25`.
- A new module is needed later if the board must follow the MAX6675 sheet. It was not written in this step.
- The MAX6675 sheet gives no user calibration method. The note gives a project check with another thermometer.
- Sensor 1 is installed. Sensor 2 and the spare 200 mm probe can be tested offline. A check of one does not prove the other.
- Left these open: measured travel, the live sensor check, button test.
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
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Old comment: upper sensor. Code bus: `SPI(1)`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. Old comment: lower sensor. Code bus: `SPI(2)`.
- SPI is for the sensor boards. Doaa answered the SPI pins. SO and SCK match the default SPI data-in and clock pins. Doaa did not name `X8` or `Y8`.
- Sensor boards: `MAX6675K`, from Doaa's photo.
- Display 1: CLK `Y1`, DIO `Y2`.
- Display 2: CLK `X9`, DIO `X10`.
- Display 3: clock `Y3`, data `Y4`. Doaa answered these pins. Code does not name display 3.
- Displays use TM1637 clock and data, not SPI.
- Display colors from Doaa: blue inlet, green set temp, red outlet.
- Plus button: `Y11` and `5V`. Minus button: `Y12` and `5V`. Button test is still open.
- Set temperature: between 55 and 99, set by the plus and minus buttons. Lower limit 55. High limit 99.
- Below 55: blink LO 3 times and return to 55. Above 99: blink HI 3 times and return to 99.
- Last set temperature: save in `set_temp.txt` and read on start. Old `last_tmp.txt` is not the new file name.
- Faucet relays: `X12` and `X11`. Both active-low.
- Old code travel time: one 105 second value for open and close. Measured times are still open.

## How to test

Do not write these files to the board yet. Do not run the valve.

This step only wrote `docs/sensor-check.md`. It did not write to the pyboard. It did not probe the live board. The sensor check in that note was not run.

When a later session is allowed to copy files to the board:

1. Keep the controller off the heating system. First tests use that.
2. Copy the new root `boot.py` to the board. Do not copy `recovered-pyboard/boot.py`.
3. Leave USB drive mode on, so the board still appears as a USB drive.
4. Power the board with no computer attached and confirm it boots. `main.py` will still fail until `tmp_set.py` is handled.
5. Use room temperature, or cold or hot water that Doaa brings.
6. Check the water temperature with another thermometer.
7. Do not treat this as a working release.
