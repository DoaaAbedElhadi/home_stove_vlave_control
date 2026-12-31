# Working controller code

This folder is the working code for the stove valve controller.

`recovered-pyboard/` stays as the recovered board copy. Do not edit that folder.

## Files

- `tmp_set.py`: set-temperature code. Plus and minus pins were swapped after the live button test. Hold-to-repeat is included. The green display shows two set-temp digits, a blank third digit, and the mode on the right. The set temperature shows normally. HI or LO blinks only when a limit is hit.
- `mode_switch.py`: 3-state mode hold. Middle keeps the latest stable mode. No latest mode yet: mode 1.
- `valve_rule.py`: timed valve rule. At or below 40 closed. At or above the set temperature open. Between those, open in proportion. Clamp 0 to full travel.
- `max6675.py`: MAX6675 datasheet decode. Temperature bits, times 0.25. Open thermocouple (bit D2) is a fault. No old FACTOR/FIX correction.
- `temp_sens.py`: live sensor reads use `max6675.py`. Display pins stay the same. No old FACTOR/FIX correction. If the sample thread stops, `get_temp` restarts it and reads in the main loop. Each read waits 250 ms after CS goes high, so the MAX6675 can finish a new conversion. The display shows the latest valid sample. It does not wait for a 30-sample average. A 0 read, or a bad raw word, prints `S0`, the sensor number, the raw word, and the decoded value.
- `config.py`: recovered values, plus `open_travel_time` and `close_travel_time`.
- `main.py`: shows both sensor displays on start. Uses `valve_rule.py`. Writes `log.txt` when a value changes, or every 60 s. Stops with `MAIN: file cut` if `main.py` is missing its end mark.
- `log.py`: small offline debug log on pyboard flash at `/flash/log.txt`. Caps the file at 4096 bytes. Saves only new lines and errors. Drops old lines. Compresses only when that saves space. This board firmware cannot compress, so the log stays text. Logs set temperature, both sensors, target, relay states, and a short reason. The live log is not written on the iMac. Production may use USB only as a power supply. The log is still written then. The log keeps 4096 free bytes.
- `faucet.py`: open uses `open_travel_time`, close uses `close_travel_time`. Target stays between 0 and full travel. Target 0 keeps both relays on. Target full travel opens for the remaining travel, then both relays off. Middle positions use timed steps, then both relays off, then a 3 second hold.
- `relay.py`: copy of the recovered module. Relays on `X12` and `X11` are active-low. Close: both on. Open: `X12` on and `X11` off. Hold: both off. Valve 0%: both on. Valve 100%: both off.
- `tm1637.py`: working display driver. `show()` writes all 4 digits. It does not blank first, so the displays stay steady.

## Pins used by `tmp_set.py`

- Plus button: `Y12` and `5V`
- Minus button: `Y11` and `5V`
- Display 3: clock `Y3`, data `Y4`. Top, green, set temperature and mode.

## Pins for a later sensor read

- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Bus `SPI(1)`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. Bus `SPI(2)`.
- `X8` and `Y8` are not used. Sensor reads use chip select, clock, and data in only.
- Display 1: CLK `Y1`, DIO `Y2`. Middle, red, sensor 1.
- Display 2: CLK `X9`, DIO `X10`. Bottom, red, sensor 2.
- Valve relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.

## Set temperature

- Stays between 40 and 99
- Live set temperature is 61. Doaa said 61 is OK
- Plus increases. Minus decreases. Hold keeps changing the value
- Saved in `set_temp.txt` and read on start
- Empty file: start at 75 and blink 3 times
- Show the set temperature normally
- Above 99: blink HI 3 times, with 0.5 seconds between each blink, and return to 99
- Below 40: blink LO 3 times, with 0.5 seconds between each blink, and return to 40
- HI and LO blink only when a limit is hit
- Green display: two set-temp digits, third digit off, rightmost digit `1` or `2` for the mode
- Displays stay steady. They do not flash on each refresh
- Mode switch: 3-state, 1 / middle / 2. Middle keeps the latest stable mode. No latest mode yet: mode 1

Copy to the pyboard with `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`. That script copies the controller modules and the known good `boot.py`, keeps `set_temp.txt`, `log.txt`, and `main.ok`, and removes unused files. It checks free space before a write. Check the board files with `python3 scripts/check_board_files.py LOG_PATH`. Read the log with `python3 scripts/read_board_log.py`. On boot, a short `main.py` is restored from `main.ok` when USB is off, or refused when USB is on.
