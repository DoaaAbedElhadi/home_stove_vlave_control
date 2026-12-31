# home_stove_vlave_control

Recovered pyboard code and working controller code for the stove 3-way valve.

Start with `HANDOFF.md`. Sensor decode and the calibration note are in `docs/sensor-check.md`. The valve step time formula is in `docs/valve-step-time.md`.

Current status: lower limit 40, high limit 99, live set 61. Freeze looks fixed. Bench relay cases passed. Calibration is still open. Live system test is next. The board writes a small `/flash/log.txt` on pyboard flash for offline debug. The live log is not stored on the iMac. The log is capped at 4096 bytes. Production may use USB only as a power supply. The log is still written then. On boot, a short `main.py` is restored from `main.ok` or refused.

After a power cycle, check board files with `python3 scripts/check_board_files.py LOG_PATH`. Copy and restore with `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`. That copy also writes the known good `boot.py` and `main.ok`. If the USB drive cannot write, restore with `python3 scripts/restore_board_over_serial.py LOG_PATH`. Measure free space with `python3 scripts/check_board_space.py LOG_PATH`. Read the board log with `python3 scripts/read_board_log.py`. Check a short `main.py` with `python3 scripts/check_main_cut_cause.py LOG_PATH`.

- Working code: `controller/`
- Timed valve rule: `controller/valve_rule.py`
- New MAX6675 decode: `controller/max6675.py`
- Live sensor reads: `controller/temp_sens.py` uses that decode
- Recovered board copy: `recovered-pyboard/`
- Unit tests: `python3 scripts/run_unit_tests.py`
- Regression map: `regression/record.md`

The replacement `boot.py` is at the repo root. The broken recovered copy stays in `recovered-pyboard/boot.py`. Recovered `temp_sens.py` is unchanged.
