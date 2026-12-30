---
name: Stove valve control
overview: Plan a new valve rule for the wood-stove floor heat. Keep timed valve moves. Restore broken board files before any new code can run. Record the pin and wiring map from the recovered code and from Doaa.
todos:
  - id: restore-boot
    content: boot.py is on the board. The reset already happened on 2026-12-30. New boot.py ran. main.py failed because tmp_set.py is missing. The valve did not start.
    status: completed
  - id: restore-tmp-set
    content: Restore tmp_set.py, or change main.py so it no longer needs that missing file.
    status: pending
  - id: check-sensor-zero
    content: Check why sensors read 0 after install. They worked again after uninstall. Do not treat a cause as known.
    status: pending
  - id: check-sensor-type
    content: Check the MAX31865 board label against Doaa's K type sensors. Record this as an open check, not a proven fault.
    status: pending
  - id: set-temps
    content: Choose the low temp and high temp settings. Do not reuse 55 and 99 as this new rule.
    status: pending
  - id: write-rule
    content: After the files and settings are ready, write the new timed valve rule. Do not write to the board in this plan step.
    status: pending
  - id: pin-map
    content: Record the pin and wiring map from the recovered code and from Doaa.
    status: completed
---

# Stove valve control

This is a plan only. No new code is written here. Do not write to the pyboard. Do not run the valve.

## What we recovered

Copies are in `/Users/tahamassalha/stove_valve/recovered-pyboard/` and in the GitHub repo folder `recovered-pyboard/`.

- The board is a pyboard v1.1. It runs standalone. It does not need the iMac or an iPad.
- A power supply board lets the controller run without the PC.
- Recovered `boot.py` is broken. It is 366 bytes, and every byte is `0xFF`.
- A new valid `boot.py` is on the board. The reset already happened on 2026-12-30. New `boot.py` ran. `main.py` failed because `tmp_set.py` is missing. The valve did not start.
- `tmp_set.py` is missing. `main.py` imports `TMPSET` from that file. Button code was in that missing file.
- These files are readable Python: `main.py`, `config.py`, `faucet.py`, `relay.py`, `temp_sens.py`, `tm1637.py`.
- Old `main.py` reads a mode switch on `X1`. Pin value 0 is mode 1, one sensor. Pin value 1 is mode 2, two sensors. Code does cover mode 2.
- Sensor 1 uses chip-select `X5`. Sensor 2 uses chip-select `Y5`.
- Old comments call sensor 1 the upper sensor and sensor 2 the lower sensor. Doaa says sensor 1 is on the upper hot outlet tube.
- The valve is moved by two relay pins, `X12` and `X11`, in `faucet.py`. Both are active-low. In the code, `fau` means the valve.
- Old travel time in `config.py` is 105 seconds (`1 * 60 + 45`).
- Old `config.py` used 55 as the cold lower limit and 99 as the hot limit. Those numbers are old limits. They are not the new low and high temps.

## Pin and wiring map

This map uses the recovered code, Doaa's notes, and the pyboard v1.1 SPI pin names. Wires were not checked on the live board in this step.

### Board and power

- Controller: pyboard v1.1.
- Standalone: no iMac and no iPad needed.
- Power supply board: lets the controller run without the PC.
- USB can still be used later to copy files. This plan step does not write to the board.

### Mode switch

- Pin: `X1`, input, from `main.py`.
- Mode 1: one sensor. Pin value 0. Code sets active sensors to 1.
- Mode 2: two sensors. Pin value 1. Code sets active sensors to 2.
- Code does cover mode 2. When mode 2 is on, `main.py` reads sensor 2.

### Sensor 1

- Type from Doaa: K type.
- Length: 200 mm.
- Thread: 3/4 inch.
- Place: installed on the upper hot outlet tube.
- Chip-select: `X5`.
- Code bus: `SPI(1)`.
- Default pyboard v1.1 SPI(1) pins: `X6` clock, `X7` data in, `X8` data out. The recovered code does not name `X6`, `X7`, or `X8`. Those names come from the board pinout for `SPI(1)`.
- Display: CLK `Y1`, DIO `Y2`.
- Offline test: a short K type probe can replace sensor 1.

### Sensor 2

- Type from Doaa: K type.
- Length: 50 mm.
- Thread: 1/2 inch.
- Place: not installed. It can be tested offline.
- Chip-select: `Y5`.
- Code bus: `SPI(2)`.
- Default pyboard v1.1 SPI(2) pins: `Y6` clock, `Y7` data in, `Y8` data out. A comment in recovered `temp_sens.py` names `Y6` and `Y7`. The live code does not set those pins by name. It opens `SPI(2)`.
- Display: CLK `X9`, DIO `X10`.

### Displays

- Code drives two displays only.
- Display 1: CLK `Y1`, DIO `Y2`. Code uses this for sensor 1.
- Display 2: CLK `X9`, DIO `X10`. Code uses this for sensor 2.
- Doaa said the displays are: blue in-water, green set temp, red out-water.
- Code does not name colors.
- Third display pins are unknown. The recovered files do not name a third CLK or DIO pair.

### Buttons

- Plus button: `5V` and `Y11`.
- Minus button: `Y12`, and Doaa connected the other side to `5V`.
- Button code was in missing `tmp_set.py`. Recovered files do not name `Y11` or `Y12`.

### Valve relays

- `fau` in the code means the valve.
- Relay 1 pin: `X12`. Relay 2 pin: `X11`.
- Both relays are active-low. On means the pin is 0. Off means the pin is 1.
- Full travel time: 105 seconds.
- Open: relay 2 off, relay 1 on.
- Close: both relays on.
- After a timed move, `faucet.py` turns the used relays off.

### Sensor board label, open check

- Sensor boards in photos are labeled `MAX31865`.
- Code reads `MAX31865`-style data. Recovered `temp_sens.py` has a commented import of `adafruit_max31865`.
- Doaa says the sensors are K type.
- Record this as an open check. It is not a proven fault.

## The new rule

The stove heats water for the floor tubes. Cold water from the floor goes to a pump, then to the 3-way valve.

- Valve closed, 0%: water bypasses the stove and returns to the floor.
- Valve open, 100%: water goes through the stove heating tubes, then back to the floor.

New rule, using measured temperature:

- At or below the low temp: valve 0%.
- At or above the high temp: valve 100%.
- Between low and high: open in proportion to the measured temperature.

Example of the proportion, with names only:

`open_part = (measured_temp - low_temp) / (high_temp - low_temp)`

Then turn that part into a timed valve position from 0 to 105 seconds.

Two modes stay:

- Mode 1, one sensor: use sensor 1, the hot outlet.
- Mode 2, two sensors: still read both. Sensor 2 can heat up when the valve is closed, because inlet water can sit near the stove side.

Both valve outputs are joined. There is no reverse system. The new rule must not try to drive the valve both ways as two separate moves.

## What stays from the old code

- Keep timed steps. The actuator is timed. It is not a true analog valve.
- Keep the 105 second full travel time, unless a later check shows a different real travel time.
- Keep the two modes on pin `X1`.
- Keep sensor reading, displays, and relay on/off from the recovered files, unless a later check finds a fault.
- Keep moving the valve by the time difference between the current timed position and the new timed position, as `faucet.py` already does.

## What to fix first

Do this before any new code can run:

1. Done. A valid `boot.py` is on the board. The recovered file was all `0xFF`. The reset already happened on 2026-12-30. New `boot.py` ran. `main.py` failed because `tmp_set.py` is missing. The valve did not start. Do not write to the board in this plan step.
2. Restore `tmp_set.py`, or change `main.py` so it does not import the missing file. The old recovered `main.py` cannot start without it. Button code was in that missing file.
3. Check the sensor 0 reading. After install, sensors read 0. After uninstall, they worked again. That is a risk to check. The cause is not known from the files.
4. Check the sensor board label `MAX31865` against Doaa's K type sensors. Keep this as an open check.

What to check for the 0 reading:

- Sensor wires and plugs after install.
- Whether the sensor bodies or cables touch metal, water, or stove parts.
- Whether sensor 1 and sensor 2 are swapped.
- Whether the displays show 0, or a fault mark such as `----`.
- Whether the board still reads the sensors when they are off the pipes.
- Whether install work moved or pinched the SPI or chip-select wires (`X5`, `Y5`).
- Whether a short K type probe on sensor 1 reads a real room temperature offline.

Do not write a cause as fact until those checks are done.

## Open questions

- What number is the low temp?
- What number is the high temp?
- In two-sensor mode, which temperature sets the valve: sensor 1 only, or both sensors?
- If sensor 2 is hot while the valve is closed, should the valve stay closed, or open a little?
- Is the real full travel still 105 seconds?
- Should the old user setpoint from `tmp_set.py` stay, or should the new rule use only the low and high settings?
- After restore, should the first test be with the pump and stove off?
- Which display is blue, which is green, and which is red? Code does not name colors.
- What pins drive the third display?
- Are the sensor boards `MAX31865` RTD boards, or K type boards with that label? This stays an open check.
- Are SPI wires on the default pins `X6`/`X7`/`X8` and `Y6`/`Y7`/`Y8`?
