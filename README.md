# home_stove_vlave_control

Recovered pyboard code and working controller code for the stove 3-way valve.

Start with `HANDOFF.md`. Sensor decode and the calibration note are in `docs/sensor-check.md`. The valve step time formula is in `docs/valve-step-time.md`.

Current status: lower limit 40, high limit 99, live set 61. Freeze looks fixed. Bench relay cases passed. Calibration is still open. Live system test is next.

- Working code: `controller/`
- Timed valve rule: `controller/valve_rule.py`
- New MAX6675 decode: `controller/max6675.py`
- Live sensor reads: `controller/temp_sens.py` uses that decode
- Recovered board copy: `recovered-pyboard/`
- Unit tests: `python3 scripts/run_unit_tests.py`
- Regression map: `regression/record.md`

The replacement `boot.py` is at the repo root. The broken recovered copy stays in `recovered-pyboard/boot.py`. Recovered `temp_sens.py` is unchanged.
