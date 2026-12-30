# Handoff

Nothing was written to the pyboard. The valve was not run.

The controller is treated as standalone for now. It does not need the iMac. iPad control was not added.

## What changed in this step

- Wrote new `controller/tmp_set.py`. There was no old `tmp_set.py` to restore.
- Put the working code in `controller/`.
- Left `recovered-pyboard/` unchanged.
- Added `open_travel_time` and `close_travel_time`, both 105. Doaa said 105 was her real measurement.
- Saved the last set point in `set_temp.txt`.
- Added unit tests that run without the pyboard: `python3 scripts/run_unit_tests.py`.
- Added the regression map in `regression/record.md`.
- Kept `docs/sensor-check.md` from main. Recovered `temp_sens.py` stays unchanged. Live decode is MAX6675-style. The live bit math does not match the MAX6675 sheet. A new sensor module is still later work.
- Did not write to the physical pyboard. Did not run the valve.

## Working code folder

Use `controller/` for later board copies. Do not copy files from `recovered-pyboard/` except as a record of the old board.

- `controller/tmp_set.py`: set temperature, buttons, display 3, save file
- `controller/config.py`: recovered values, plus the two travel times
- `controller/main.py`: recovered loop, using `open_travel_time`
- `controller/faucet.py`: open uses `open_travel_time`, close uses `close_travel_time`
- `controller/relay.py`, `controller/temp_sens.py`, `controller/tm1637.py`: copies of recovered modules

## Set temperature rules

- Plus button: `Y11` and `5V`
- Minus button: `Y12` and `5V`
- A press joins the pin to `5V`, so the code treats a high pin as pressed
- Display 3: clock `Y3`, data `Y4`. This is the set temperature display
- Set temp stays between 55 and 99
- Last set point is saved in `set_temp.txt` and read on start
- Empty file: start at 75 and blink 3 times
- Above 99: blink HI 3 times and return to 99
- Below 55: blink LO 3 times and return to 55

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

## Pin names

- Mode: `X1` input. Active sensors = mode + 1.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Old comment: upper sensor. Code bus: `SPI(1)`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. Old comment: lower sensor. Code bus: `SPI(2)`.
- SPI is for the sensor boards. Doaa answered the SPI pins. SO and SCK match the default SPI data-in and clock pins. Doaa did not name `X8` or `Y8`.
- Sensor boards: `MAX6675K`, from Doaa's photo.
- Display 1: CLK `Y1`, DIO `Y2`.
- Display 2: CLK `X9`, DIO `X10`.
- Display 3: clock `Y3`, data `Y4`. Set temperature display.
- Displays use TM1637 clock and data, not SPI.
- Display colors from Doaa: blue inlet, green set temp, red outlet.
- Plus button: `Y11` and `5V`. Minus button: `Y12` and `5V`.
- Faucet relays: `X12` and `X11`. Both active-low.
- Travel times in working config: `open_travel_time` 105, `close_travel_time` 105.

## How to test

Do not write these files to the board yet. Do not run the valve.

Computer tests, no pyboard:

```
python3 scripts/run_unit_tests.py
```

The regression map is in `regression/record.md`.
Sensor decode notes stay in `docs/sensor-check.md`. That live sensor check was not run in this step.

When a later session is allowed to copy files to the board:

1. Keep the controller off the heating system. First tests use that.
2. Copy the new root `boot.py` to the board. Do not copy `recovered-pyboard/boot.py`.
3. Copy the files from `controller/` to the board. Do not copy `recovered-pyboard/`.
4. Leave USB drive mode on, so the board still appears as a USB drive.
5. Power the board with no computer attached.
6. Check display 3. If `set_temp.txt` is empty, it should start at 75 and blink 3 times.
7. Press plus (`Y11`) and minus (`Y12`). The set temp should stay between 55 and 99.
8. Try to go above 99. Display 3 should blink HI 3 times and show 99.
9. Try to go below 55. Display 3 should blink LO 3 times and show 55.
10. Power off and on. The last set temp should come back from `set_temp.txt`.
11. Use room temperature, or cold or hot water that Doaa brings.
12. Check the water temperature with another thermometer.
13. Do not treat this as a working release until Doaa checks the buttons on the board.
