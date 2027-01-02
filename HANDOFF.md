# Handoff

The controller is treated as standalone for now. It does not need the iMac. iPad control was not added.

## Tank in the water path and wood temperatures

Date: 2027-01-02. Docs only. No code or board change. Temperatures are estimates.

- **Layout fix:** Doaa said water goes from the coil to the 80 L tank, then to the floor. It is not known whether the bypass T joins before or after the tank.
- **Estimate:** Wood puts about 2.5 kW (1.5 to 4) into the water. Floor supply averages about 25 to 30 C if all 200 sqm are open.
- **Tank mixing:** 10 L at 75 C raises a fully mixed 80 L tank at 25 C by about 5.6 C. At 65 C it is about 4.4 C. Poor mixing can pass hotter water.
- **Settings:** Doaa proposed a sensor at the top of the coil, open at 75 C, close at 45 C. Advised start: open near 65 C, close at 45 C (oH about 20 C). This replaces the 55 to 60 C start below.
- **Limits:** Floor supply 50 C or less, 60 C outer limit. Coil below about 80 C. Backup limit thermostat about 75 to 80 C.
- **Pins:** No pyboard pins. Same REX wiring as below.
- **How to test:** On the bench, confirm the valve opens near 65 C and closes near 45 C. On the first fire, time the rise and check the floor supply after the tank. Lower the opening point if it passes 50 C.

## REX-C100 fit check

Date: 2027-01-02. Docs only. No code or board change. The unit has not been tested.

- **Result:** Keep the relay REX-C100 order (https://www.aliexpress.com/item/3256808474054510.html). It fits for fully open and fully closed control. It cannot hold middle positions or read two probes. The exact model code is not confirmed. Cancel only if the order shows SSR (V), 24 V, or D.
- **Action:** Use F (heat). Cold: relay on, valve closes. Hot: relay off, valve opens. Earlier advice to use D (cool) was backwards.
- **Wiring (for an electrician):** N stays on terminal 1. L1 on terminal 2 stays powered all the time. Feed live through the REX relay to the switched wire on terminal 3. The relay is a dry contact. Follow the terminal numbers on the unit.
- **Pins:** No pyboard pins. This wiring replaces the X12 (L1) and X11 (switched wire) relays.
- **Settings:** P = 0 for on/off. oH is the gap. Suggested start: about 10 C, with the valve opening near 55 to 60 C.
- **Probe:** Reuse the installed K sensor 1. The included probe does not fit the 3/4 inch socket. Check that the tip is insulated from the body.
- **Safety:** Use a closed box and a small fuse. A separate normally closed limit thermostat in series with the switched wire is strongly advised. In a full power cut the valve stays where it is.
- **How to test:** Warm and cool the probe and note both switch points. Unplug one probe wire: the relay must turn off. Check that the valve opens when hot and closes when cold.

## Current status

Date: 2026-12-31.

Doaa approved freeing pyboard space and adding debug prints for a sensor reading 0. This step did that in the repo. Nothing was copied to the pyboard. The iMac worker will copy after merge.

### Why a MAX6675 sensor can show 0

Known facts:

- In production, sensor 2 went from about 13 to 0 after 220V.
- In the lab, with and without 220V, sensor 2 stayed about 22 to 25.
- Sensor 1 open reads `-254`.
- A raw MAX6675 word of 0 decodes to 0 C. Open fault is `-254`.

What the code does:

- `controller/max6675.py` uses datasheet decode: `temperature_c = ((word >> 3) & 0x0FFF) * 0.25`.
- Word `0x0000` has D2 clear, so it is **not** an open fault. It is 0.00 C. `round(0.00)` is 0.
- Open fault needs bit D2 (`0x0004`). That path returns `fault_data` `-254`. The display then shows `lo`, not `0`.
- `controller/temp_sens.py` starts each SPI read with `data = bytearray(4)`, which is four zero bytes. If SPI leaves those zeros, the word is 0 and the shown value is 0.
- The first read after start does not wait 250 ms. `_wait_for_conversion` returns at once when `_last_cs_high_ms` is still empty. After a reset, sensor 2 has already printed 0 once, then a normal room value.
- A real 0 C read is possible in cold water, but the production jump from 13 to 0, and the later lab reads of 22 to 25, do not look like a steady 0 C bath.

Most likely cause of a shown 0: a raw word of 0, not an open probe and not a display bug. That word can come from a failed or empty SPI read, a first conversion that is not ready, or noise on sensor 2 SO. 220V can make that more likely. The lab watch did not catch a stuck 0, so the live cause is not proven yet.

The new serial line prints only when the shown value is 0, or the raw word looks bad (`0x0000`, `0xFFFF`, D15 set, or D1 set):

`S0 <sensor> raw=0x<word> dec=<value>`

A normal room read does not print that line.

### What changed

- Board files copied to the pyboard lost long comments and unused text. Needed logic stayed. A few short comments remain so the files are still easy to follow.
- `main.py` still ends with `# MAIN_FILE_END`.
- `boot.py` still restores a short `main.py` from `main.ok` when no USB host is connected, and still refuses a short file when restore cannot run.
- Unused TM1637 helpers were removed. `show()` and `temperature()` stayed.
- `temp_sens.py` prints the `S0` line only on a 0 or bad raw read. It does not print every sample.
- File-byte save, counting `main.py` and `main.ok`: 29134 bytes. Cluster save on 512-byte blocks: 28160 bytes.
- Last board free space was 3072. After this copy, estimated free space is about 31232 bytes, with `log.txt` still 3594 bytes. That is more than the 4096-byte log reserve.
- Unit tests: 194 ran, 193 passed, 1 skipped, on commit `69dc86a38772d8241f8e69e4a879ab2aa0ee2285`. The skipped test needs the iMac truncated `main.py` backup.
- This cloud run did not copy files to the pyboard.

Pins stay the same:

- Relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: `python3 scripts/run_unit_tests.py`. After the iMac copy, run `python3 scripts/check_board_files.py LOG_PATH`, `python3 scripts/check_board_space.py LOG_PATH`, and `python3 scripts/check_board_limits.py LOG_PATH`. Free space should be more than 4096 bytes. `main.py` should print `SET` and sensor lines. If a sensor shows 0, serial should also show `S0`, the sensor number, the raw word, and the decoded value. Open sensor 1 should still show `-254`, not 0. Watch sensor 2 with and without 220V. This is not a calibration.

Earlier current-status notes stay below.

## Earlier short main.py status

Date: 2026-12-31.

Doaa said `main.py` was OK until she disconnected power. After that it was cut short. This step checked the cause and added a boot guard. The small log stays. Cap is still 4096 bytes.

Doaa also confirmed: in production USB is used only as a power supply, together with the 220V supply. The log must still be written in that case. USB power alone is not a USB host.

The exact event that cut `main.py` after the lamp power cycle is still not proven.

What is proven:

- The old cut file was 5120 bytes. That is exactly 10 flash blocks of 512 bytes.
- That short file was a prefix of the full file. It stopped in the middle of `active_sensors`.
- The controller does not write `main.py`. It writes `set_temp.txt` and `log.txt`.
- `log.txt` did not exist at the first cut, so a log write did not cause that cut.
- A copy or USB write can leave a short file if flash has no space. This check saw that: a failed write left `main.py` at 0 bytes, and later left `faucet.py` at 7168 bytes.
- Mac sidecar files such as `._main.py` are 4096 bytes. They can fill the small flash.
- After `main.ok` was added, free space is tight. Last check: used 89600, free 8192, total 97792.

What now helps prevent a short `main.py` from running:

- `boot.py` checks that `main.py` ends with `# MAIN_FILE_END`.
- If the file is short and a computer is not using USB serial, `boot.py` restores `main.py` from `main.ok`. USB power alone still allows that restore.
- If a computer is using USB serial, or `main.ok` is missing, `boot.py` prints `BOOT: main.py cut` and `BOOT: refuse short main.py`. It does not run the short file.
- A USB read error does not stop `boot.py`.
- Copy checks free space before a write. It does not remove the old file first.
- If a copy leaves `main.py` short, copy tries to restore it from `main.ok`.
- Serial restore checks each written file size. If flash has no space, it formats, then writes the files again. It keeps `set_temp.txt` and `log.txt` when those files can still be read.
- The log stays small. Cap 4096 bytes. Keep 4096 free bytes. USB power alone still writes the log. A computer using USB serial still skips log writes.
- After `main.ok`, free space is 8192. A reserve of 8192 blocked every log write. Reserve is now 4096 so the log can write and still keep free space.

What changed:

- `boot.py` is 3960 bytes. It keeps the known good copy in `main.ok`.
- Copy keeps `main.ok`, `log.txt`, `set_temp.txt`, and `boot.py`.
- Cause check: `python3 scripts/check_main_cut_cause.py LOG_PATH`.
- Board restore test: `python3 scripts/test_main_restore_on_board.py BACKUP_DIR LOG_PATH`.
- Unit tests: 190 passed on commit `77b9ce900e6a7832ecdb7ef376c30c364e21efdb`.
- After copy, board files matched the repo. `main.py` is 9423 bytes. `boot.py` is 3960 bytes. `main.ok` is 9423 bytes.
- Controller ran. SET 61. Sensors about 26 and 23. Target 0. Both relays on.
- USB power was present. `USB_VBUS` was 1. The log wrote anyway.
- Serial read of `/flash/log.txt`: 536 bytes. Lines had `why=boot` and `why=change`, set 61, sensors, target 0, both relays on.
- After those writes, serial free space was 7168 bytes. The log stayed under 4096 bytes.
- The Mac USB drive can show a stale `log.txt` size. Read the log over serial if the drive still shows 0.
- Backup before this copy: `/Users/tahamassalha/stove_valve/recovered-pyboard/before-usb-power-log-reserve-copy-2026-12-31/`
- After a power cycle, run `python3 scripts/check_board_files.py`. If `main.py` is short, back up, then copy or restore over serial.

How Doaa reads the log later:

1. Take the board off the heating system.
2. Plug USB into the iMac. Wait for the `PYBOARD` or `PYBFLASH` drive.
3. Open `log.txt` on that drive. Or run `python3 scripts/read_board_log.py`.
4. Eject the board drive before unplugging USB.

Pins stay the same:

- Relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: `python3 scripts/run_unit_tests.py`. Measure space with `python3 scripts/check_board_space.py LOG_PATH`. After a board copy, run `python3 scripts/check_board_files.py LOG_PATH` and `python3 scripts/check_board_limits.py LOG_PATH`. Check a short file with `python3 scripts/check_main_cut_cause.py LOG_PATH`. `main.py` should print `SET` and sensor lines. Then run `python3 scripts/read_board_log.py`. With USB used only as power, `log.txt` should show set, both sensors, target, relay states, and `why=`. If the Mac drive still shows `log.txt` as 0, read the file over serial. After a live run, bring the board back, plug USB, and read `log.txt`. Eject the board drive before unplugging USB. This is not a calibration.

Earlier current-status notes stay below.

## Earlier USB power log status

Date: 2026-12-31.

Doaa confirmed: in production USB is used only as a power supply, together with the 220V supply. The log must still be written in that case.

This step changed the log so USB power alone does not skip `/flash/log.txt`. A USB host is a computer using USB serial. USB power alone is not a host.

## Earlier lamp power-cycle status

Doaa connected 2 LED lamps, one on each relay. She used only the external power supply, with USB disconnected. Then she disconnected the power supply and connected it again. She thought `boot.py` was corrupted again.

This step checked the board, restored the truncated `main.py`, and added fixed scripts so the same check and restore can be repeated.

What was found:

- The board enumerated. USB serial and the `PYBOARD` drive were both present.
- `boot.py` was not corrupted. Size 977 bytes. First bytes `# boot.py -- run`. Not `0xFF`. Hash matched the repo.
- The earlier broken `boot.py` was 366 bytes of `0xFF`. That pattern was not present now.
- `main.py` was truncated. Size 5120 bytes. The repo file is 7893 bytes. The board file was an exact prefix of the repo file, cut in the middle of `active_sensors`.
- After 13:22 IST the same `main.py` was still 7893 bytes and the controller was running.
- Other controller files matched the repo. `set_temp.txt` was `61`.
- Soft reboot ran `boot.py`, then sat at the REPL. The truncated `main.py` has no `main.run()`, so the controller did not start.
- USB and 3V together did not happen in this test. USB was disconnected.
- The controller writes `set_temp.txt`, not `main.py`. `set_temp.txt` stayed intact.
- The drive was not mounted during the lamp test, because USB was disconnected.
- LED lamps were on the relays. There is no voltage log. The evidence does not prove a brown-out.
- The exact cause of the 5120-byte cut is not proven. The proven fault is a truncated `main.py`, not a bad `boot.py`.

What changed:

- Backup: `/Users/tahamassalha/stove_valve/recovered-pyboard/before-boot-recheck-2026-12-31/`
- `main.py` was restored with `python3 scripts/copy_controller_to_pyboard.py`.
- Copy script now also writes the known good `boot.py`.
- New check: `python3 scripts/check_board_files.py LOG_PATH`.
- After restore, `main.py` ran. Sensors about 24 and 21. Set 61. Target 0. Both relays on.
- After the new copy script wrote the files again, `main.py` ran. Sensors about 24 and 21. Set 61. Target 0.
- Sensor 2 printed 0 once on the first sample after the first restore reboot, then 20 and 21. Record only.
- Unit tests: 149 passed on commit `023b0eb56c896fef45c406a3936389532b2b9e6c`.

Pins stay the same:

- Relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: after a power cycle, mount the board and run `python3 scripts/check_board_files.py LOG_PATH`. `boot.py` should be 977 bytes and match the repo. `main.py` should be 7893 bytes and match the repo. Then run `python3 scripts/check_board_limits.py LOG_PATH`. `main.py` should print `SET` and sensor lines. If a file check fails, back up, then run `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`. Eject the `PYBOARD` drive before unplugging USB. Do not keep USB and the external supply connected together. This is not a calibration.

Earlier current-status notes stay below.

This earlier step records the current status. It does not change controller code. Nothing was written to the pyboard.

- Lower limit is 40. High limit is 99.
- Live set temperature is 61. Doaa said 61 is OK.
- Freeze looks fixed. Displays follow temperature.
- Faster display shows the latest sample about every 0.25 s.
- Calibration is still open. Doaa is not fully sure about `c_sens`. No offset was added.
- Relay rules:
  - Close and 0%: both relays on.
  - Open: relay 1 on `X12` on, relay 2 on `X11` off.
  - Hold, and 100% after travel: both off.
  - Middle move waits the step time, then both off, then hold 3 s.
- Travel time is 105 s. Step time for 1 degree = `105 / (set - low)`.
- Live set 61 and low 40 give `105 / 21 = 5` seconds per degree.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Doaa confirmed relay 1 on and relay 2 off when only `X12` was on.
- Bench relay cases with fake sensors passed.
- Live system test is next. Doaa will take the board to the heating system.
- The board is ready for that live test.

Pins stay the same:

- Relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: watch the middle and bottom displays. They should follow temperature. A new whole degree should show about every 0.25 s. Close and 0% should keep both relays on. Open should keep relay 1 on `X12` on and relay 2 on `X11` off. After a middle step, both relays should turn off, then hold 3 s. At 100%, after the open travel, both relays should turn off. Bench test script: `python3 scripts/run_bench_relay_test.py BACKUP_DIR LOG_PATH`. Computer tests: `python3 scripts/run_unit_tests.py`. The live system test is next. This is not a calibration.

Earlier relay-identify notes stay below.

## What changed in this step

Doaa identified the relays. With `X12` on and `X11` off, relay 1 was on and relay 2 was off.

- Relay 1 is `X12`.
- Relay 2 is `X11`.

Her wiring, now tied to those relays:

- Relay 1 / `X12` goes to L1.
- Relay 2 / `X11` goes to the switched control.
- N is connected directly.

Both relays stay active-low. On means the pin is 0. Off means the pin is 1.

This step records the names and the wiring. It does not change board code. Lower limit stays 40. High limit stays 99.

Pins stay the same:

- Relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: set `X12` on and `X11` off. Relay 1 should be on. Relay 2 should be off. Then restart `main.py`. Run `python3 scripts/check_board_limits.py LOG_PATH`. The board config should show lower limit 40 and high limit 99. `main.py` should be running. This is not a calibration. Doaa can take the board after that check.

Earlier lower-limit notes stay below.

Doaa asked to set the lower limit to 40. She will take the board to run with the system.

Working `controller/config.py` now uses lower limit 40. High limit stays 99. Set temperature stays between 40 and 99. Default set temperature stays 75.

The valve rule uses that lower limit. At or below 40 the valve is closed. At or above the set temperature the valve is fully open. Between 40 and the set temperature it opens in proportion.

LO blinks when the set temperature tries to go below 40, then returns to 40. HI still returns to 99.

The formula note is in `docs/valve-step-time.md`. Low 40 is now the live board lower limit.

Copy uses `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`.
Tests use `python3 scripts/run_unit_tests.py`.
Board check uses `python3 scripts/check_board_limits.py LOG_PATH`.

Pins stay the same:

- Relays: `X12` and `X11`. Both active-low.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: `python3 scripts/run_unit_tests.py`. After the board copy, run `python3 scripts/check_board_limits.py LOG_PATH`. The board config should show lower limit 40 and high limit 99. `main.py` should be running. The green display should show the saved set temperature. Try minus until 40. One more minus should blink LO and return to 40. Water at or below 40 should keep the valve closed. Water between 40 and the set temperature should open the valve in part. This is not a calibration. Doaa still needs to run the board with the system.

Board copy on 2026-12-31 after commit `b5dd3fb427b04b28a7c16cd9e77a1afb296a1f4b`. Backup: `/Users/tahamassalha/stove_valve/recovered-pyboard/before-lower-limit-40/`. Copy used `python3 scripts/copy_controller_to_pyboard.py`. Read-back hashes matched. The board kept only the controller modules, `boot.py`, and `set_temp.txt`. Board `config.py` shows lower limit 40 and high limit 99. Saved `set_temp.txt` is 60. Soft reboot ran the new `main.py`. Start close used both relays on, then both relays off. After start close, sensor 1 was 28, sensor 2 was 32, serial `SET: 61`, `NEW=>0`, and both close relays stayed on. That matches target 0 below the lower limit 40. `main.py` was left running. Check script: `python3 scripts/check_board_limits.py`. Unit tests: 142 passed. This serial watch saw pin lines only. It did not watch relay clicks or valve motion. The valve was not connected to mains by this step. No temperature offset. The live serial set value was 61. The saved file was 60. Doaa later said live set 61 is OK.

Earlier formula-note notes stay below.

Doaa asked to save the valve step time formula in the docs, so it is easy to refer to later.

The formula note is in `docs/valve-step-time.md`.

```
position = (measured_temp - low_temp) / (set_temp - low_temp) * open_travel_time
```

- `open_travel_time` is 105 seconds
- `close_travel_time` is 105 seconds
- Step time for 1 degree = `open_travel_time / (set_temp - low_temp)`
- Example: low 40 and set 55 gives `105 / 15 = 7` seconds per degree
- At the low temperature the valve is closed
- At the set temperature the valve is fully open
- The live board lower limit is now 40. High limit stays 99.

Low 40 is now the live board lower limit.

That earlier step wrote the formula note. This later step set the live lower limit to 40.

Pins stay the same:

- Relays: `X12` and `X11`. Both active-low.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.
- Mode: `X1`.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.

How to test: read `docs/valve-step-time.md`. Check the formula, the 105 second travel times, and the example `105 / 15 = 7`. The live board lower limit is now 40. Computer tests: `python3 scripts/run_unit_tests.py`. This is not a calibration.

Earlier clean-copy notes stay below.

Doaa asked to keep the pyboard storage clean. Copy only the relevant controller files. Remove unused files. Use a fixed script for the copy and for tests. The board has little space.

The copy script is `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`.
The test script is `python3 scripts/run_unit_tests.py`.

The copy script copies only these modules: `config.py`, `faucet.py`, `main.py`, `max6675.py`, `mode_switch.py`, `relay.py`, `temp_sens.py`, `tm1637.py`, `tmp_set.py`, `valve_rule.py`.
It keeps `boot.py` and `set_temp.txt`.
It removes unused files, including old `last_tmp.txt`, leftover FAT names, macOS sidecar files, and `.fseventsd`.
It removes unused files before the copy, so the small flash has room.
After each write it removes sidecar files. Those files are 4 KB each.
It does not copy `README.md` or `__pycache__`.
It does not copy `recovered-pyboard/`.

A first clean copy filled the flash. `temp_sens.py` went empty, then `valve_rule.py` went empty. Unused files and sidecar files were removed. Those two files were restored from the repo. Read-back hashes then matched. The board kept only the needed files. Free space after that restore: 38 KiB.

Board copy on 2026-12-31 after merge `c61a300474450125a6ce7cd94102d3bd4e9308b7`. Backup: `/Users/tahamassalha/stove_valve/recovered-pyboard/before-copy-space-fix/`. Copy used `python3 scripts/copy_controller_to_pyboard.py`. Read-back hashes matched. The board kept only the controller modules, `boot.py`, and `set_temp.txt`. Free space: 38 KiB. Soft reboot ran the new `main.py`. Start close: both `X12` and `X11` `activate, set to 0`. After start close, both pins `deactivate, set to 1`. Then sensor 1 was about 50, set temp 60, `NEW=>0`, and both close relays stayed on. That is valve 0% with both relays on. The live watch did not reach 100%, because the sensors stayed at or below 55. Unit tests cover the 100% hold with both relays off. `main.py` was left running. This serial watch saw pin lines only. It did not watch relay clicks or valve motion. The valve was not connected to mains by this step. No temperature offset.

Earlier full-open hold notes stay below.

Doaa corrected the end positions. Valve 0% means both relays on. Valve 100% means both relays off.

What was wrong:

- At 100% the open drive stayed on. That conflicts with 100% = both relays off.
- Live serial after the last copy: at set temp 60, `NEW=>105` kept `X12` on and `X11` off.

New relay behavior, pins `X12` and `X11`, both active-low. On means the pin is 0. Off means the pin is 1.

- Close: both relays on.
- Open: relay 1 on `X12` on, relay 2 on `X11` off.
- Hold: both relays off.
- Valve 0%: both relays on. A fully closed valve stays that way.
- Valve 100%: both relays off. Do not leave the open drive on.
- To reach 100%, open for the remaining travel, then both relays off.
- A middle move uses the current position, opens or closes, waits the step time, then turns both relays off.
- After that hold, wait 3 seconds before the next position change.
- At or below 55: target 0. Both relays stay on.
- At or above the set temperature: target full travel. After the open travel, both relays off.
- Between 55 and the set temperature: open in proportion.
- Lower limit stays 55. High limit stays 99. Travel stays 105 s.
- No temperature offset was added. Live `c_sens` readings were not used as calibration.

Pins stay the same:

- Relays: `X12` and `X11`. Both active-low.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.

How to test: `python3 scripts/run_unit_tests.py`. Copy with `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`. After the board copy, reset and wait for the start close. Watch serial relay lines. Close prints both pins `activate, set to 0`. Open prints `X12` activate and `X11` deactivate. After a middle step both pins print `deactivate, set to 1`. Below 55, both close relays stay on. At 100%, after the open travel, both pins print `deactivate, set to 1`. After the copy, the board should keep only the controller modules, `boot.py`, and `set_temp.txt`. Do not connect the valve to mains if that is unsafe. This is not a calibration.

Board copy for the full-open hold step on 2026-12-31 after merge `0ba5c26`. Backup: `/Users/tahamassalha/stove_valve/recovered-pyboard/before-full-open-hold-copy/`. After reboot, start close used both relays on. After start close both relays turned off. Sensors were at or below 55, `NEW=>0`, and both close relays stayed on. That live watch did not reach 100%.

Earlier valve-drive notes stay below.

Doaa said the relays are not working properly. This step fixes the valve drive.

What was wrong:

- Mode 1 ignored the set temperature. The valve used only 55 and 99.
- A middle move could change again on the next 1 s loop. There was no hold wait.
- Live serial on 2026-12-31 about 10:00 IST: sensor 1 was 52, sensor 2 was 51, `NEW=>0`, and both close relays stayed on. That matches target 0 below the lower limit 55. It is not a calibration.

Earlier live-reading notes stay below.

Doaa sent live readings after the freeze fix and the faster display change. Date: 2026-12-31. `c` is `c_sens`. `1` is sensor 1 display. `2` is sensor 2 display.

- c=16.2 1=20 2=19
- c=32 1=32 2=32
- c=37.1 1=38 2=37
- c=39.4 1=41 2=40
- c=40.9 1=44 2=42
- c=44.5 1=45 2=44
- c=40.9 1=42 2=42
- c=54.3 1=54 2=55
- c=58.2 1=58 2=58
- c=56.8 1=56 2=56
- c=56.2 1=55 2=54
- c=55.5 1=54 2=53
- c=56.8 1=58 2=58
- c=50.4 1=51 2=51
- c=59.6 1=60 2=60
- c=61.9 1=64 2=64
- c=63.5 1=66 2=65

Conclusion: displays follow `c_sens` up and down. Freeze looks fixed. Faster display is in use. Most gaps are about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant, so calibration stays open. Do not add an offset.

This step records those readings. It does not change board code. Nothing was written to the pyboard. The valve was not run. Working code in `controller/` was not changed.

Pins stay the same:

- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.

How to test: watch the middle and bottom displays while `c_sens` goes up and down. The displays should follow. This is not a calibration.

Earlier faster-display notes stay below.

The temperature displays changed slowly. Live serial on 2026-12-31 from 09:19:23 to 09:20:53 IST showed the cause.

The sample thread already took a new MAX6675 read about every 0.25 s. The sample arrays changed. The shown value was still the average of 30 samples, cut to a whole degree with `int()`.

Sensor 1 stayed 24 from 09:19:29 to 09:20:53 IST, more than 84 s, while later samples were often 25. Sensor 2 latest samples moved between 26 and 27 about every 1 s, while the shown value stayed 26. The main loop also wrote the display only once a second.

This live watch did not itself show a full 2.5 minute hold. The long 30-sample average is what kept the display on an old whole degree after the sensor had already changed.

Fix:

- `controller/temp_sens.py` shows the latest valid sample. It does not wait for a 30-sample average.
- The display updates as soon as that sample is ready. It does not wait for the 1 s main loop.
- Each read still waits 250 ms after CS goes high. `sample_interval` stays 0.25 s. Reads do not go back to every 1/30 s.

Pins stay the same:

- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`, SPI(1). Display CLK `Y1`, DIO `Y2`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`, SPI(2). Display CLK `X9`, DIO `X10`.
- Set display: clock `Y3`, data `Y4`.

How to test: `python3 scripts/run_unit_tests.py`. After the board copy, reset, wait for the start close, then watch serial `SHOW` lines and the middle and bottom displays. A new whole degree should show in about 0.25 s to 1 s, not after a long average. This is not a calibration.

Board copy on 2026-12-31 after merge `9f887aa81b8089fb36c8586bc31411aa50b432cd`. Backup: `/Users/tahamassalha/stove_valve/recovered-pyboard/before-fast-temp-copy/`. Copied `controller/temp_sens.py` SHA-256 `526450fc1d13b6b3420f50a80a7b1ecbeca5e00a9754ee4568b31fc01fdea2a3` and `controller/config.py` SHA-256 `7616147d60ad37582cf41d8c22960f7fd898c73ed81a0efae625f4023c2d7f57`. Soft reboot 09:23:48 IST. Start close ended 09:25:34 IST. `main.py` was left running.

Live measure 09:25:54 to 09:26:53 IST: `SHOW` lines changed as soon as the latest whole degree changed. The shortest gap between two display updates was 0.257 s. The median gap was 0.258 s. No gap was under 0.22 s. Sensor 1 moved between 19 and 20. Sensor 2 moved between 18 and 19. No traceback after the reboot. This is not a calibration.

Earlier conversion-wait notes stay below.

Sensor 1 and sensor 2 could stay at one value while `c_sens` changed. The sample arrays stayed 30 copies of that same value.

Cause: the sample thread read SPI every 1/30 s. MAX6675 starts a conversion when CS goes high and needs up to 220 ms. The next read came too soon, so SPI kept returning the same word. The threads were still running. The main-loop stale read was not called, because reads were not stale.

Live proof on 2026-12-31: debug logs showed 3158 sensor 1 reads of word `0x3b0` and 3158 sensor 2 reads of word `0x380`. After the sensor 1 thread stopped, the next read was word `0x398`. At 03:33 IST, with `c_sens` 27.5, serial showed sensor 1 = 29 and sensor 2 = 28, and all 30 samples stayed the same for 30 s. Those may have been held values.

Fix:

- `controller/temp_sens.py` waits 250 ms after CS goes high before the next read.
- `controller/config.py` sets `sample_interval` to 0.25 s.

The earlier thread-restart fix stays. Pins stay the same.

Board copy on 2026-12-31 after merge `40aa3f80af35f6df5654549648b9ad6be4a6f12b`. Backup: `recovered-pyboard/before-conversion-wait-copy/`. Soft reboot 03:41:08 IST. From 03:42:54 to 03:43:30 IST, sensor 1 arrays mixed 28, 29, and 30, and sensor 2 arrays mixed 27, 28, and 29. The sample arrays changed. `main.py` was left running.

Live check on 2026-12-31: after Ctrl-C killed a `_read` thread, `main.py` kept printing sensor 1 = 25 and sensor 2 = 24 with the same 30 sample values. An earlier freeze at 17 and 16 had the same frozen sample arrays. On that freeze, the first Ctrl-C hit `main.py` and did not show a `_read` traceback.

The log does not show why the threads first stopped during the 17/16 freeze. One shown way a thread can stop: `KeyboardInterrupt` is not caught by `except Exception`, so the thread dies and `main.py` continues.

Fix in `controller/temp_sens.py`:

- If the read thread stops, `get_temp` restarts it.
- If reads are stale, or no thread is running, `get_temp` also reads SPI in the main loop.
- A stopped thread can no longer leave the last temperature forever.

Pins stay the same:

- Sensor 1: chip select `X5`, SPI(1)
- Sensor 2: chip select `Y5`, SPI(2)
- Display 1: CLK `Y1`, DIO `Y2`
- Display 2: CLK `X9`, DIO `X10`

How to test: `python3 scripts/run_unit_tests.py`. After the board copy, reset, wait for the start close, then watch serial. Sample arrays should be able to change. This is not a calibration.

Earlier readings stay as earlier records. `c_sens` 13.8, sensor 1 17, sensor 2 16. Cold-water check: other thermometer 12. After a long time, sensor 1 showed 16 and sensor 2 showed 15.

## Display colors and pins

Live check from Doaa:

- Top display: green. Set temperature and mode. Clock `Y3`, data `Y4`.
- Middle display: red. Sensor 1. CLK `Y1`, DIO `Y2`.
- Bottom display: red. Sensor 2. CLK `X9`, DIO `X10`.
- There is no blue display.

Code uses display 1 for sensor 1 and display 2 for sensor 2. That matches the live middle and bottom displays. Pins were not swapped.

Green display layout:

- Digits 1 and 2: set temperature, 40 to 99
- Digit 3: off
- Digit 4, rightmost: `1` for one sensor, `2` for two sensors

Displays should stay steady. They should not flash on each refresh.

## Set temperature rules

- Plus button: `Y12` and `5V`
- Minus button: `Y11` and `5V`
- A press joins the pin to `5V`, so the code treats a high pin as pressed
- Hold a button to keep changing the set temperature
- Display 3: clock `Y3`, data `Y4`. This is the set temperature display
- Set temp stays between 40 and 99
- Last set point is saved in `set_temp.txt` and read on start
- Empty file: start at 75 and blink 3 times
- Show the set temperature normally
- Above 99: blink HI 3 times, with 0.5 seconds between each blink, and return to 99
- Below 40: blink LO 3 times, with 0.5 seconds between each blink, and return to 40
- HI and LO blink only when a limit is hit

## Mode switch

- Pin: `X1`, input
- 3 positions: 1, middle, 2
- Position 1: mode 1, one sensor
- Position 2: mode 2, two sensors
- Middle: keep the latest stable mode
- No latest mode yet: use mode 1
- Code: `controller/mode_switch.py`

## Valve rule

The step time formula is also in `docs/valve-step-time.md`.

```
position = (measured_temp - low_temp) / (set_temp - low_temp) * open_travel_time
```

- `open_travel_time` is 105 seconds
- `close_travel_time` is 105 seconds
- Step time for 1 degree = `open_travel_time / (set_temp - low_temp)`
- Example: low 40 and set 55 gives `105 / 15 = 7` seconds per degree
- At the low temperature the valve is closed
- At the set temperature the valve is fully open
- The live board lower limit is 40. High limit stays 99.

- The valve acts from the set temperature and the lower limit
- At or below 40: position 0, closed
- At or above the set temperature: position `open_travel_time`, open
- Between 40 and the set temperature: `open_part = (measured_temp - 40) / (set_temp - 40)`, then times `open_travel_time`
- Set temperature stays between 40 and 99. High limit 99 still caps the set
- Clamp the target between 0 and full travel
- Open uses `open_travel_time`. Close uses `close_travel_time`. Both are 105 from Doaa's measurement
- Target 0: both relays on. Keep closing with no time limit until a new target is needed
- Target 100%: open for the remaining travel, then both relays off
- Middle positions: timed steps from the two travel times, then both relays off
- After a middle hold, wait 3 seconds before the next position change
- The close end drive does not block temperature reads
- Mode 1 uses sensor 1
- Mode 2 uses the agreed two-sensor order
- Close: both relays on. Open: one relay on and one relay off. Hold: both relays off
- Valve 0%: both relays on. Valve 100%: both relays off

## Sensor readings

These numbers are a record. They are not a calibration.

Doaa named the other thermometer `c_sens`.

Earlier board readings:

- Other thermometers: 21.6, 22.6, 23
- Sensor 1 display: 26
- Sensor 2 display: 25

Cold-water check, 2026-12-31:

- Both sensors and another thermometer were in cold water
- Other thermometer: 12
- After a long time, sensor 1: 16
- After a long time, sensor 2: 15

Later recorded reading, 2026-12-31:

- `c_sens`: 13.8
- Sensor 1: 17
- Sensor 2: 16
- Close relays stayed on

Live readings after the freeze fix and the faster display change, 2026-12-31:

- c=16.2 1=20 2=19
- c=32 1=32 2=32
- c=37.1 1=38 2=37
- c=39.4 1=41 2=40
- c=40.9 1=44 2=42
- c=44.5 1=45 2=44
- c=40.9 1=42 2=42
- c=54.3 1=54 2=55
- c=58.2 1=58 2=58
- c=56.8 1=56 2=56
- c=56.2 1=55 2=54
- c=55.5 1=54 2=53
- c=56.8 1=58 2=58
- c=50.4 1=51 2=51
- c=59.6 1=60 2=60
- c=61.9 1=64 2=64
- c=63.5 1=66 2=65

Displays follow `c_sens` up and down. Freeze looks fixed. Faster display is in use. Most gaps are about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant, so calibration stays open.

This is a recorded reading only. It is not a calibration fix. Do not invent an offset from these numbers. Calibration stays pending. Doaa is not fully sure about `c_sens`. No offset was added. See `docs/sensor-check.md`.

## Working code folder

Use `controller/` for later board copies. Do not copy files from `recovered-pyboard/` except as a record of the old board.

- `controller/tmp_set.py`: set temperature, buttons, hold-to-repeat, display 3, save file, mode digit, HI/LO order
- `controller/mode_switch.py`: 3-state mode hold. Middle keeps the latest stable mode
- `controller/valve_rule.py`: timed valve proportion from the set temperature and the lower limit, clamp, two-sensor order
- `controller/max6675.py`: MAX6675 datasheet decode
- `controller/temp_sens.py`: live reads use `max6675.py`. Display pins stay the same. Sensor displays do not blank on each refresh. The shown value is the latest valid sample. Each read still waits 250 ms after CS goes high.
- `controller/config.py`: recovered values, plus the two travel times, swapped button pins, and 0.5 second blink gap
- `controller/main.py`: shows both sensor displays, uses `valve_rule.py`, writes the mode on the green display, holds the 3-state mode. Each loop still reads temperature, then calls `positioning`
- `controller/faucet.py`: open uses `open_travel_time`, close uses `close_travel_time`, clamp 0 to full travel. Target 0 keeps both relays on. Target full travel opens for the remaining travel, then both relays off. Middle positions use timed steps, then both relays off, then a 3 second hold
- `controller/relay.py`: copy of the recovered module. Active-low on `X12` and `X11`
- `controller/tm1637.py`: working display driver. `show()` writes all 4 digits. It does not blank first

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

- Mode: `X1` input. 3-state switch: 1, middle, 2. Active sensors = held mode. Green rightmost digit shows that number.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Old comment: upper sensor. Code bus: `SPI(1)`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. Old comment: lower sensor. Code bus: `SPI(2)`.
- SPI is for the sensor boards. `X8` and `Y8` are not used.
- Sensor boards: `MAX6675K`, from Doaa's photo.
- Display 1: CLK `Y1`, DIO `Y2`. Middle, red, sensor 1.
- Display 2: CLK `X9`, DIO `X10`. Bottom, red, sensor 2.
- Display 3: clock `Y3`, data `Y4`. Top, green, set temperature and mode.
- Displays use TM1637 clock and data, not SPI.
- Plus button: `Y12` and `5V`. Minus button: `Y11` and `5V`.
- Faucet relays: relay 1 `X12`, relay 2 `X11`. Both active-low.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Close: both relays on. Open: `X12` on and `X11` off. Hold: both relays off.
- Valve 0%: both relays on. Valve 100%: both relays off.
- Travel times in working config: `open_travel_time` 105, `close_travel_time` 105.
- Hold after a middle step: `hold_seconds` 3.

## How to test

The lower limit is 40. The high limit is 99. Live set temperature is 61. Doaa said 61 is OK. The clean copy script is in `scripts/copy_controller_to_pyboard.py`. After the board copy, run `python3 scripts/check_board_limits.py LOG_PATH`. Watch the relay serial lines. At or below 40, both close relays stay on. A middle target should open or close, then both relays off, then wait 3 seconds. At 100%, after the open travel, both relays should turn off. Changing the set temperature should change the valve target. After the copy, the board should keep only the controller modules, `boot.py`, and `set_temp.txt`. Bench relay cases with fake sensors passed. The live system test is next. Doaa will take the board to the heating system. The board is ready for that live test. This is not a calibration.

Computer tests, no pyboard:

```
python3 scripts/run_unit_tests.py
```

That checks endless close at target 0, full open then both relays off, middle timed steps, close both relays on, open one relay on and one off, hold both relays off, a 3 second hold before the next move, the valve target from the set temperature and the lower limit 40, the clean copy script, the board limit check helpers, steady display writes, HI and LO order, the 3-state mode hold, HI and LO blink 3 times with 0.5 seconds between blinks, return to 99 or 40, the green display layout, the button swap, hold-to-repeat, both sensor display start values, the valve proportion, the clamp, that a stopped sensor read thread cannot freeze the last temperature, that a sensor read waits for the MAX6675 conversion, and that the shown temperature follows the latest valid sample. It does not use the pyboard.

The regression map is in `regression/record.md`.

When a later session is allowed to copy files to the board:

1. Keep the controller off the heating system. First tests use that.
2. Copy with `python3 scripts/copy_controller_to_pyboard.py BACKUP_DIR`. That script copies only the controller modules. It keeps `boot.py` and `set_temp.txt`. It removes unused files. Do not copy `recovered-pyboard/`.
3. Leave USB drive mode on, so the board still appears as a USB drive.
4. Power the board with no computer attached.
5. All 3 displays should stay steady. They should not blink for a very short time.
6. On start, both sensor displays should show their start value, then the sensor readings.
7. Top green display: two digit set temp, third digit off, rightmost digit `1` or `2`. The set temperature should show normally. If `set_temp.txt` is empty, it should start at 75 and blink 3 times.
8. Press plus (`Y12`) and minus (`Y11`). Plus should increase. Minus should decrease. Hold should keep changing the value.
9. Try to go above 99. Display 3 should show the set temperature, blink HI 3 times, with 0.5 seconds between each blink, and return to 99.
10. Try to go below 40. Display 3 should show the set temperature, blink LO 3 times, with 0.5 seconds between each blink, and return to 40.
11. Mode switch: put it on 1. Mode should stay 1. Put it on 2. Mode should stay 2. Put it in the middle. Mode should keep the latest stable mode. If the board starts with the switch in the middle, mode should be 1.
12. Switch to 2-sensor mode, then back to 1-sensor mode. The bottom display should not stay on a wrong leftover `----`.
13. Room temp near 25 should keep the valve target at 0, not a negative number. The close drive should stay on until the target changes. Temperature reads should continue.
14. If the target becomes 100%, the valve should open for the remaining travel, then both relays should turn off. Do not leave the open drive on.
15. A middle target should stop the end drive and use a timed step. Then both relays should turn off. Wait 3 seconds before the next position change.
15a. Change the set temperature. The valve target should change. At or below 40 the target should stay 0.
16. Use room temperature, or cold or hot water that Doaa brings.
17. Check the water temperature with the other thermometer. Doaa named that thermometer `c_sens`.
18. Earlier readings: other thermometers 21.6, 22.6, 23. Sensor 1 showed 26. Sensor 2 showed 25. Do not treat that as a calibration.
19. Cold-water check: other thermometer 12. After a long time, sensor 1 showed 16 and sensor 2 showed 15. Record only. Do not invent an offset.
20. Later recorded reading: `c_sens` 13.8, sensor 1 17, sensor 2 16. Close relays stayed on. Record only. Do not invent an offset.
21. Live readings after the freeze fix and the faster display change: displays followed `c_sens` up and down, from 16.2 to 63.5. Most gaps were about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant. Record only. Do not invent an offset.
22. Freeze looks fixed. Displays follow temperature. Faster display shows the latest sample about every 0.25 s.
23. Calibration is still open. Doaa is not fully sure about `c_sens`. No offset was added.
24. Bench relay cases with fake sensors passed. Live system test is next. The board is ready for that live test.
25. Do not treat this as a working release until Doaa runs the live system test.
