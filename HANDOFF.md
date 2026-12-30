# Handoff

Nothing was written to the pyboard in this step. The valve was not run.

The controller is treated as standalone for now. It does not need the iMac. iPad control was not added.

## What changed in this step

Doaa said LO was not seen blinking. The green set-temperature display was also updated. Working code in `controller/` was changed. The new files were not copied to the board.

- HI and LO now blink 3 times, with 0.5 seconds between each blink. After that, the set temp returns to 99 or 55.
- Working `controller/tm1637.py` `show()` now clears all 4 digits, then writes the text. The old loop wrote the same text twice, so `show('')` left the last text on. That hid the blink.
- `recovered-pyboard/tm1637.py` was not changed.
- Green display 3, clock `Y3`, data `Y4`: set temp is 55 to 99, so two digits. The third digit stays off. The rightmost digit shows the mode: `1` for one sensor, `2` for two sensors. Example: `75 1`.
- Mode comes from pin `X1`. Pin value 0 is one sensor. Pin value 1 is two sensors. The right digit shows `mode + 1`.
- Middle and bottom sensor displays still show temperatures. Display 1 stays CLK `Y1` DIO `Y2`. Display 2 stays CLK `X9` DIO `X10`.
- Plus stays `Y12`. Minus stays `Y11`.
- `recovered-pyboard/` was not changed.
- Unit tests: `python3 scripts/run_unit_tests.py`. 73 tests, all passed. Map is in `regression/record.md`.

Earlier board issues still stand. Those earlier fixes are also not on the board yet: plus and minus swap, hold-to-repeat, both sensor start values, and the timed valve clamp.

## Display colors and pins

Live check from Doaa:

- Top display: green. Set temperature and mode. Clock `Y3`, data `Y4`.
- Middle display: red. Sensor 1. CLK `Y1`, DIO `Y2`.
- Bottom display: red. Sensor 2. CLK `X9`, DIO `X10`.
- There is no blue display.

Code uses display 1 for sensor 1 and display 2 for sensor 2. That matches the live middle and bottom displays. Pins were not swapped.

Green display layout:

- Digits 1 and 2: set temperature, 55 to 99
- Digit 3: off
- Digit 4, rightmost: `1` for one sensor, `2` for two sensors

## Set temperature rules

- Plus button: `Y12` and `5V`
- Minus button: `Y11` and `5V`
- A press joins the pin to `5V`, so the code treats a high pin as pressed
- Hold a button to keep changing the set temperature
- Display 3: clock `Y3`, data `Y4`. This is the set temperature display
- Set temp stays between 55 and 99
- Last set point is saved in `set_temp.txt` and read on start
- Empty file: start at 75 and blink 3 times
- Above 99: blink HI 3 times, with 0.5 seconds between each blink, and return to 99
- Below 55: blink LO 3 times, with 0.5 seconds between each blink, and return to 55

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

- `controller/tmp_set.py`: set temperature, buttons, hold-to-repeat, display 3, save file, mode digit
- `controller/valve_rule.py`: timed valve proportion, clamp, two-sensor order
- `controller/max6675.py`: MAX6675 datasheet decode
- `controller/temp_sens.py`: live reads use `max6675.py`. Display pins stay the same
- `controller/config.py`: recovered values, plus the two travel times, swapped button pins, and 0.5 second blink gap
- `controller/main.py`: shows both sensor displays, uses `valve_rule.py`, writes the mode on the green display
- `controller/faucet.py`: open uses `open_travel_time`, close uses `close_travel_time`, clamp 0 to full travel
- `controller/relay.py`: copy of the recovered module
- `controller/tm1637.py`: working display driver. `show()` clears all 4 digits, then writes the text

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

- Mode: `X1` input. Active sensors = mode + 1. Green rightmost digit shows that number.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Old comment: upper sensor. Code bus: `SPI(1)`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. Old comment: lower sensor. Code bus: `SPI(2)`.
- SPI is for the sensor boards. `X8` and `Y8` are not used.
- Sensor boards: `MAX6675K`, from Doaa's photo.
- Display 1: CLK `Y1`, DIO `Y2`. Middle, red, sensor 1.
- Display 2: CLK `X9`, DIO `X10`. Bottom, red, sensor 2.
- Display 3: clock `Y3`, data `Y4`. Top, green, set temperature and mode.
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

That checks HI and LO blink 3 times with 0.5 seconds between blinks, return to 99 or 55, the green display layout, the button swap, hold-to-repeat, both sensor display start values, the valve proportion, and the clamp. It does not use the pyboard.

The regression map is in `regression/record.md`.

When a later session is allowed to copy files to the board:

1. Keep the controller off the heating system. First tests use that.
2. Copy the files from `controller/` to the board. Do not copy `recovered-pyboard/`. Also copy `valve_rule.py`. Copy working `tm1637.py`, because `show()` now clears the display.
3. Leave USB drive mode on, so the board still appears as a USB drive.
4. Power the board with no computer attached.
5. On start, both sensor displays should show their start value, then the sensor readings.
6. Top green display: two digit set temp, third digit off, rightmost digit `1` or `2`. If `set_temp.txt` is empty, it should start at 75 and blink 3 times.
7. Press plus (`Y12`) and minus (`Y11`). Plus should increase. Minus should decrease. Hold should keep changing the value.
8. Try to go above 99. Display 3 should blink HI 3 times, with 0.5 seconds between each blink, and show 99.
9. Try to go below 55. Display 3 should blink LO 3 times, with 0.5 seconds between each blink, and show 55.
10. Switch to 2-sensor mode. The green rightmost digit should show `2`. Switch back to 1-sensor mode. It should show `1`. Sensor displays should still show temperatures.
11. Switch to 2-sensor mode, then back to 1-sensor mode. The bottom display should not stay on a wrong leftover `----`.
12. Room temp near 25 should keep the valve target at 0, not a negative number.
13. Use room temperature, or cold or hot water that Doaa brings.
14. Check the water temperature with another thermometer.
15. Do not treat this as a working release until Doaa checks the new board copy.
