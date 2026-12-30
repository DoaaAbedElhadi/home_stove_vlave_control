---
name: Stove valve control
overview: Plan a new valve rule for the wood-stove floor heat. Keep timed valve moves. Restore broken board files before any new code can run.
todos:
  - id: restore-boot
    content: Restore a valid boot.py. The recovered file is all 0xFF bytes.
    status: pending
  - id: restore-tmp-set
    content: Restore tmp_set.py, or change main.py so it no longer needs that missing file.
    status: pending
  - id: check-sensor-zero
    content: Check why sensors read 0 after install. They worked again after uninstall. Do not treat a cause as known.
    status: pending
  - id: set-temps
    content: Choose the low temp and high temp settings. Do not reuse 55 and 99 as this new rule.
    status: pending
  - id: write-rule
    content: After the files and settings are ready, write the new timed valve rule. Do not write to the board in this plan step.
    status: pending
---

# Stove valve control

This is a plan only. No new code is written here. Do not write to the pyboard. Do not run the valve.

## What we recovered

Copies are in `/Users/tahamassalha/stove_valve/recovered-pyboard/`.

- `boot.py` is broken. It is 366 bytes, and every byte is `0xFF`.
- `tmp_set.py` is missing. `main.py` imports `TMPSET` from that file.
- These files are readable Python: `main.py`, `config.py`, `faucet.py`, `relay.py`, `temp_sens.py`, `tm1637.py`.
- Old `main.py` reads a mode pin on `X1`. Mode 0 uses one sensor. Mode 1 uses two sensors.
- Sensor 1 uses chip-select `X5`. Sensor 2 uses chip-select `Y5`.
- Old comments call sensor 1 the upper sensor and sensor 2 the lower sensor. Doaa now says sensor 1 is the hot outlet, and sensor 2 is on the inlet tube.
- The valve is moved by two relay pins, `X12` and `X11`, in `faucet.py`. Both are active-low.
- Old travel time in `config.py` is 105 seconds (`1 * 60 + 45`).
- Old `config.py` used 55 and 99 as limits. Those numbers are not the new low and high temps.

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

- One sensor: use sensor 1, the hot outlet.
- Two sensors: still read both. Sensor 2 can heat up when the valve is closed, because inlet water can sit near the stove side.

Both valve outputs are joined. There is no reverse system. The new rule must not try to drive the valve both ways as two separate moves.

## What stays from the old code

- Keep timed steps. The actuator is timed. It is not a true analog valve.
- Keep the 105 second full travel time, unless a later check shows a different real travel time.
- Keep the two modes on pin `X1`.
- Keep sensor reading, displays, and relay on/off from the recovered files, unless a later check finds a fault.
- Keep moving the valve by the time difference between the current timed position and the new timed position, as `faucet.py` already does.

## What to fix first

Do this before any new code can run:

1. Restore a valid `boot.py`. The recovered file is all `0xFF`. It is not Python.
2. Restore `tmp_set.py`, or change `main.py` so it does not import the missing file. The old recovered `main.py` cannot start without it.
3. Check the sensor 0 reading. After install, sensors read 0. After uninstall, they worked again. That is a risk to check. The cause is not known from the files.

What to check for the 0 reading:

- Sensor wires and plugs after install.
- Whether the sensor bodies or cables touch metal, water, or stove parts.
- Whether sensor 1 and sensor 2 are swapped.
- Whether the displays show 0, or a fault mark such as `----`.
- Whether the board still reads the sensors when they are off the pipes.
- Whether install work moved or pinched the SPI or chip-select wires (`X5`, `Y5`).

Do not write a cause as fact until those checks are done.

## Open questions

- What number is the low temp?
- What number is the high temp?
- In two-sensor mode, which temperature sets the valve: sensor 1 only, or both sensors?
- If sensor 2 is hot while the valve is closed, should the valve stay closed, or open a little?
- Is the real full travel still 105 seconds?
- Should the old user setpoint from `tmp_set.py` stay, or should the new rule use only the low and high settings?
- After restore, should the first test be with the pump and stove off?
