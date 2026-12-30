# First commit handoff

This is the first project commit. The board code was not rewritten.

Nothing was written to the pyboard. The valve was not run.

## What this commit contains

- Recovered board files in `recovered-pyboard/`
- Earlier setup handoff: `docs/agent_handoff_3_way_valve_temperature_controller_setup.md`
- Recovery notes: `docs/pyboard-recovery.md`
- Plan: `plans/stove-valve-control.plan.md`
- Project rules: `preferences.md`
- This handoff

Chat files are not in this commit. macOS sidecar files (`._*`, `.fseventsd`, `_BOO~*`, `_FAUC~*`, `_LAST~*`) are not in this commit.

## Recovered board files

Copied as recovered:

- `recovered-pyboard/main.py`
- `recovered-pyboard/config.py`
- `recovered-pyboard/faucet.py`
- `recovered-pyboard/relay.py`
- `recovered-pyboard/temp_sens.py`
- `recovered-pyboard/tm1637.py`
- `recovered-pyboard/last_tmp.txt` (empty)
- `recovered-pyboard/lastÿÿýÿ.txt` (2 bytes, ASCII `98`)
- `recovered-pyboard/boot.py`

`boot.py` is as recovered: 366 bytes, every byte `0xFF`. It is not valid Python.

`tmp_set.py` was missing on the board. It is not in this commit. It was not invented. `main.py` still imports `from tmp_set import TMPSET`.

## Pin names from the recovered code

- Mode: `X1` input. Active sensors = mode + 1.
- Sensor 1 chip-select: `X5`. Old comment: upper sensor.
- Sensor 2 chip-select: `Y5`. Old comment: lower sensor.
- Display 1: CLK `Y1`, DIO `Y2`.
- Display 2: CLK `X9`, DIO `X10`.
- Faucet relays: `X12` and `X11`. Both active-low.

## How to test

Do not write these files to the board yet. `boot.py` is broken and `tmp_set.py` is missing, so the recovered `main.py` cannot start as-is.

When a later session tests:

1. Keep the controller off the heating system.
2. Use room temperature, or cold or hot water that Doaa brings.
3. Check the water temperature with another thermometer.
4. Do not treat this recovered code as a working release.
