# Handoff

Nothing was written to the pyboard in this step. The valve was not run.

The controller is treated as standalone for now. It does not need the iMac. iPad control was not added.

## What changed in this step

Doaa tested the board. The button test is partly done. These issues were found, and the working code in `controller/` was updated. The new files were not copied to the board.

- Plus and minus were swapped. Minus increased the set temp. Plus decreased it. Working pins are now plus `Y12` and minus `Y11`.
- Holding a button did not keep changing the value. Hold-to-repeat is now in `controller/tmp_set.py`. After 0.6 seconds, the value keeps changing every 0.2 seconds. Those two times are code choices, not a measured test.
- There is no blue display. Top is green: set temperature. Middle is red: sensor 1. Bottom is red: sensor 2.
- Code still maps display 1 to CLK `Y1` DIO `Y2` and display 2 to CLK `X9` DIO `X10`. Sensor 1 showed on the middle display, so that mapping stays. No pin swap was made.
- On start, both sensor displays show their start value (`-254`). Mode 2 showed 25 on the bottom display. Back to mode 1, that display had shown `----`. Leaving mode 2 now keeps the sensor 2 start or current value. It does not leave `----`.
- The timed valve rule is in `controller/valve_rule.py`. At or below 55: closed. At or above 99: open. Between 55 and 99: open in proportion. Target is clamped between 0 and `open_travel_time`. The live log NEW value around `-119` cannot happen with this rule.
- Two-sensor order: when the valve is open, use sensor 1. When the valve is closed, if sensor 2 reaches the set temperature, open. A high sensor 1 jump while the valve is closed is not treated as proof the water is that hot.
- Start still closes the valve for `close_travel_time`. After that, the target stays between 0 and full travel.
- `recovered-pyboard/` was not changed.
- Unit tests: `python3 scripts/run_unit_tests.py`. 62 tests, all passed. Map is in `regression/record.md`.

## Display colors and pins

Live check from Doaa:

- Top display: green. Set temperature. Clock `Y3`, data `Y4`.
- Middle display: red. Sensor 1. CLK `Y1`, DIO `Y2`.
- Bottom display: red. Sensor 2. CLK `X9`, DIO `X10`.
- There is no blue display.

Code uses display 1 for sensor 1 and display 2 for sensor 2. That matches the live middle and bottom displays. Pins were not swapped.

## Set temperature rules

- Plus button: `Y12` and `5V`
- Minus button: `Y11` and `5V`
- A press joins the pin to `5V`, so the code treats a high pin as pressed
- Hold a button to keep changing the set temperature
- Display 3: clock `Y3`, data `Y4`. This is the set temperature display
- Set temp stays between 55 and 99
- Last set point is saved in `set_temp.txt` and read on start
- Empty file: start at 75 and blink 3 times
- Above 99: blink HI 3 times and return to 99
- Below 55: blink LO 3 times and return to 55

## Valve rule

- At or below 55: position 0, closed
- At or above 99: position `open_travel_time`, open
- Between 55 and 99: `open_part = (measured_temp - 55) / (99 - 55)`, then times `open_travel_time`
- Clamp the target between 0 and full travel
- Open uses `open_travel_time`. Close uses `close_travel_time`. Both are 105 from Doaa's measurement
- Mode 1 uses sensor 1
- Mode 2 uses the agreed two-sensor order

## Working code folder

Use `controller/` for later board copies. Do not copy files from `recovered-pyboard/` except as a record of the old board.

- `controller/tmp_set.py`: set temperature, buttons, hold-to-repeat, display 3, save file
- `controller/valve_rule.py`: timed valve proportion, clamp, two-sensor order
- `controller/max6675.py`: MAX6675 datasheet decode
- `controller/temp_sens.py`: live reads use `max6675.py`. Display pins stay the same
- `controller/config.py`: recovered values, plus the two travel times and swapped button pins
- `controller/main.py`: shows both sensor displays, uses `valve_rule.py`
- `controller/faucet.py`: open uses `open_travel_time`, close uses `close_travel_time`, clamp 0 to full travel
- `controller/relay.py`, `controller/tm1637.py`: copies of recovered modules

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
- SPI is for the sensor boards. `X8` and `Y8` are not used.
- Sensor boards: `MAX6675K`, from Doaa's photo.
- Display 1: CLK `Y1`, DIO `Y2`. Middle, red, sensor 1.
- Display 2: CLK `X9`, DIO `X10`. Bottom, red, sensor 2.
- Display 3: clock `Y3`, data `Y4`. Top, green, set temperature.
- Displays use TM1637 clock and data, not SPI.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.
- Faucet relays: `X12` and `X11`. Both active-low.
- Travel times in working config: `open_travel_time` 105, `close_travel_time` 105.

## How to test

Do not write these files to the board in this step. Do not run the valve.

Computer tests, no pyboard:

```
python3 scripts/run_unit_tests.py
```

That checks the button swap, hold-to-repeat, both sensor display start values, the valve proportion, and the clamp. It does not use the pyboard.

The regression map is in `regression/record.md`.

When a later session is allowed to copy files to the board:

1. Keep the controller off the heating system. First tests use that.
2. Copy the files from `controller/` to the board. Do not copy `recovered-pyboard/`. Also copy `valve_rule.py`.
3. Leave USB drive mode on, so the board still appears as a USB drive.
4. Power the board with no computer attached.
5. On start, both sensor displays should show their start value, then the sensor readings.
6. Top green display: set temp. If `set_temp.txt` is empty, it should start at 75 and blink 3 times.
7. Press plus (`Y12`) and minus (`Y11`). Plus should increase. Minus should decrease. Hold should keep changing the value.
8. Try to go above 99. Display 3 should blink HI 3 times and show 99.
9. Try to go below 55. Display 3 should blink LO 3 times and show 55.
10. Switch to 2-sensor mode, then back to 1-sensor mode. The bottom display should not stay on a wrong leftover `----`.
11. Room temp near 25 should keep the valve target at 0, not a negative number.
12. Use room temperature, or cold or hot water that Doaa brings.
13. Check the water temperature with another thermometer.
14. Do not treat this as a working release until Doaa checks the new board copy.
