---
name: Stove valve control
overview: Plan a new valve rule for the wood-stove floor heat. Keep timed valve moves for middle positions. Working code is in controller/. Lower limit is 40. High limit is 99. Live set temperature is 61. Doaa said 61 is OK. Freeze looks fixed. Displays follow temperature. Faster display shows the latest sample about every 0.25 s. Close and 0% both relays on. Open relay 1 on X12 on, relay 2 on X11 off. Hold and 100% after travel both off. Middle move waits the step time, then both off, then hold 3 s. Travel time 105 s. Step time for 1 degree = 105 / (set - low). Relay 1 / X12 goes to L1. Relay 2 / X11 goes to the switched control. N is connected directly. Bench relay cases with fake sensors passed. Calibration still open. Doaa is not fully sure about c_sens. No offset. Live system test is next. The board is ready for that live test.
todos:
  - id: restore-boot
    content: boot.py is on the board. The reset already happened on 2026-12-30. New boot.py ran. main.py failed because tmp_set.py is missing. The valve did not start.
    status: completed
  - id: restore-tmp-set
    content: Button swap and hold-to-repeat were written. First board test found plus and minus swapped, and hold did not repeat. Working code uses plus Y12 and minus Y11, and hold-to-repeat. The plan has no later button retest result. Board retest of buttons is still pending.
    status: in_progress
  - id: check-sensor-zero
    content: Check why sensors read 0 after install. They worked again after uninstall. Do not treat a cause as known. This test was not run.
    status: pending
  - id: check-sensor-type
    content: Doaa identified the sensor boards as MAX6675K from her photo. Earlier photo labels that looked like MAX31865 were wrong or misread. Record MAX6675K.
    status: completed
  - id: check-sensor-cal
    content: Calibration is still open. Doaa is not fully sure about c_sens. No offset was added. Earlier recorded readings stay a record only. Do not invent an offset.
    status: pending
  - id: fix-sensor-freeze
    content: Freeze looks fixed. Displays follow temperature. Faster display shows the latest sample about every 0.25 s. Calibration stays open.
    status: completed
  - id: test-valve-travel
    content: Travel time is 105 s. Step time for 1 degree = 105 / (set - low). Live set 61 and low 40 give 5 seconds per degree. A later live check can still update the two travel times.
    status: completed
  - id: set-temps
    content: Lower limit is 40. High limit is 99. Live set temperature is 61. Doaa said 61 is OK. Set temperature stays between 40 and 99.
    status: completed
  - id: write-rule
    content: Timed valve rule uses the set temperature and the lower limit 40. Bench relay cases with fake sensors passed. Live system test is next.
    status: in_progress
  - id: endless-end-moves
    content: Close and 0% both relays on. Open relay 1 on X12 on, relay 2 on X11 off. Hold and 100% after travel both off. Middle move waits the step time, then both off, then hold 3 s. Bench relay cases passed. Live system test is next.
    status: in_progress
  - id: pin-map
    content: Relay 1 is X12 and goes to L1. Relay 2 is X11 and goes to the switched control. N is connected directly. Doaa confirmed relay 1 on and relay 2 off when only X12 was on.
    status: completed
  - id: max6675-decode
    content: MAX6675 decode module is written and connected in controller/temp_sens.py. Recovered temp_sens.py is unchanged.
    status: completed
  - id: bench-relay
    content: Bench relay cases with fake sensors passed. Close, middle open, full open, middle close, and close again.
    status: completed
  - id: live-system-test
    content: Live system test is next. Doaa will take the board to the heating system. The board is ready for that live test.
    status: pending
---

# Stove valve control

Working code is in `controller/`. After the lamp power-cycle test, `boot.py` was still good. `main.py` was truncated to 5120 bytes. The exact cause of that cut is still not proven. On boot, a short `main.py` is now restored from `main.ok` or refused. The controller still writes a small `log.txt` for offline debug.

Current status:

- A shown sensor 0 is a decoded 0 from raw word 0, not the open fault `-254`. Board files were trimmed to free flash. A 0 or bad raw read now prints `S0`, the sensor number, the raw word, and the decoded value. This step did not copy files to the pyboard.
- Doaa confirmed production USB is only a power supply, together with the 220V supply. The log is written in that case.
- USB power alone is not treated as a USB host. A board check with USB power present wrote `/flash/log.txt`. Serial read showed 536 bytes.
- The Mac USB drive can show a stale `log.txt` size. Read the log over serial if the drive still shows 0.
- After the LED lamp test with USB disconnected, `boot.py` was good. `main.py` was truncated to 5120 bytes. That size is 10 flash blocks. The short file was a prefix of the full file. The exact event is still not proven.
- A later copy with no free space left `main.py` at 0 bytes. Copy now checks free space before a write. It does not remove the old file first.
- On boot, `boot.py` restores a short `main.py` from `main.ok` when a computer is not using USB serial. USB power alone still allows that restore. If a computer is using USB serial, it refuses to run the short file.
- The board writes `/flash/log.txt` on pyboard flash. The live log is not stored on the iMac. The file is capped at 4096 bytes. It saves only new lines and errors, drops old lines, and compresses only when that saves space. This board firmware cannot compress. It logs set temperature, both sensors, target, and relay states when a value changes, or every 60 s. After `main.ok`, the log keeps 4096 free bytes so a write can still happen.
- On start, the log also writes `boot.py` and `main.py` sizes. A file check matters then.
- Measure free space with `python3 scripts/check_board_space.py LOG_PATH`.
- Read the log with `python3 scripts/read_board_log.py`.
- Check board files with `python3 scripts/check_board_files.py LOG_PATH`.
- Copy restores controller files and the known good `boot.py`. It keeps `log.txt`.
- Lower limit is 40. High limit is 99. Live set temperature is 61. Doaa said 61 is OK.
- Freeze looks fixed. Displays follow temperature. Faster display shows the latest sample about every 0.25 s.
- Calibration is still open. Doaa is not fully sure about `c_sens`. No offset was added.
- Close and 0%: both relays on. Open: relay 1 on `X12` on, relay 2 on `X11` off. Hold, and 100% after travel: both off. Middle move waits the step time, then both off, then hold 3 s.
- Travel time is 105 s. Step time for 1 degree = `105 / (set - low)`.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly. Doaa confirmed relay 1 on and relay 2 off when only `X12` was on.
- Bench relay cases with fake sensors passed.
- Live system test is next. Doaa will take the board to the heating system. The board is ready for that live test.

## Plan rules

- Everything kept from the old code must have unit tests.
- Everything kept from the old code must be verified working before it is treated as done.
- Doaa said 105 seconds was her real measurement. Config has `open_travel_time` and `close_travel_time`, both 105. A later live check can still update those two config values.
- Datasheet times and label times are stated times. They are not Doaa's measurement.
- If a datasheet and the valve label disagree, write both. Do not pick one as Doaa's measurement.
- `tmp_set.py` is written in `controller/`. Button swap and hold-to-repeat were written. First board test found plus and minus swapped, and hold did not repeat. Working code uses plus `Y12` and minus `Y11`, and hold-to-repeat. The plan has no later button retest result. Board retest of buttons is still pending.
- Each sensor and its board should be checked on its own.
- Calibrating sensor 2 or the spare probe does not prove the same calibration is valid for installed sensor 1.
- Do not invent a calibration method as fact.
- In two-sensor mode, the valve follows both sensors. There is a delta between them. The delta is not constant. Do not invent a delta number.
- Doaa agreed to this two-sensor order. When the valve is open and water is moving, use sensor 1 as the main heat reading. When the valve is closed, if sensor 2 reaches the set temperature, open the valve. If sensor 1 jumps high while the valve is closed, do not treat that alone as proof the water is that hot.
- X8 and Y8 are not used. Sensor reads use chip select, clock, and data in only.
- Sensor zero stays pending. That test was not run. Calibration stays open. Doaa is not fully sure about `c_sens`. No offset was added. Doaa named the other thermometer `c_sens`. Cold-water readings are recorded. The later reading `c_sens` 13.8, sensor 1 17, sensor 2 16 is also recorded. Live readings after the freeze fix and the faster display change are recorded. Displays followed `c_sens` up and down. Freeze looks fixed. Faster display shows the latest sample about every 0.25 s. Gap is not constant. They are not a calibration fix.
- The button test is partly done. Doaa found issues. The swap and hold-to-repeat were written. The plan has no later button retest result. Board retest is still pending.
- The timed valve rule is written in `controller/valve_rule.py`. It now uses the set temperature and the lower limit 40. Bench relay cases with fake sensors passed. Live system test is next. The board is ready for that live test.
- Display and mode fix is on the board. `main.py` is running. Freeze looks fixed. Displays follow temperature. Doaa still needs to confirm displays stay steady, HI/LO order, and middle switch holds last mode.
- Doaa said LO was not seen blinking. Working code now blinks HI and LO 3 times, with 0.5 seconds between each blink, then returns to 99 or 40.
- The green set-temp display shows two digits for 40 to 99. The third digit stays off. The rightmost digit shows 1 for one sensor and 2 for two sensors. Sensor displays still show temperatures.
- Doaa corrected the end positions. Valve 0% means both relays on. Valve 100% means both relays off. Working `controller/faucet.py` keeps both relays on at 0%. At 100% it opens for the remaining travel, then both relays off. Middle positions use timed steps, then both relays off, then a 3 second hold.

## What we recovered

Copies are in `/Users/tahamassalha/stove_valve/recovered-pyboard/` and in the GitHub repo folder `recovered-pyboard/`. Working code is in `controller/`. Recovered files stay as the record of the old board.

- The board is a pyboard v1.1. It runs standalone. It does not need the iMac or an iPad.
- A power supply board lets the controller run without the PC.
- Recovered `boot.py` is broken. It is 366 bytes, and every byte is `0xFF`.
- A new valid `boot.py` is on the board. The reset already happened on 2026-12-30. New `boot.py` ran. `main.py` failed because `tmp_set.py` is missing. The valve did not start.
- Recovered `tmp_set.py` was missing. Recovered `main.py` imports `TMPSET` from that file. Button code was in that missing recovered file.
- New `controller/tmp_set.py` is written. `controller/main.py` imports `TMPSET` from that file. Doaa tested the board. The button test is partly done.
- These recovered files are readable Python: `main.py`, `config.py`, `faucet.py`, `relay.py`, `temp_sens.py`, `tm1637.py`.
- Old `main.py` reads a mode switch on `X1`. Pin value 0 is mode 1, one sensor. Pin value 1 is mode 2, two sensors. Code does cover mode 2.
- Sensor 1 uses chip-select `X5`. Sensor 2 uses chip-select `Y5`.
- Old comments call sensor 1 the upper sensor and sensor 2 the lower sensor. Doaa says sensor 1 is on the upper hot outlet tube.
- The valve is moved by two relay pins, `X12` and `X11`, in `faucet.py`. Both are active-low. In the code, `fau` means the valve.
- Old travel time in recovered `config.py` is 105 seconds (`1 * 60 + 45`). Old code uses that one 105 second time for open and close. Doaa said 105 seconds was her real measurement. Working `controller/config.py` has `open_travel_time` and `close_travel_time`, both 105. A later live check can still update those two config values.
- Old `config.py` used 55 as the cold lower limit and 99 as the hot limit. Doaa later set the lower limit to 40. High limit stays 99.

## Pin and wiring map

This map uses the recovered code, Doaa's notes, Doaa's pin answers, and the pyboard v1.1 SPI pin names. This plan step did not probe the live board. Do not write to the pyboard.

### Board and power

- Controller: pyboard v1.1.
- Standalone: no iMac and no iPad needed.
- Power supply board: lets the controller run without the PC.
- USB can still be used later to copy files. This plan step does not write to the board.
- The controller is off the heating system. First tests use that.

### Mode switch

- Pin: `X1`, input, from `main.py`.
- Mode 1: one sensor. Pin value 0. Code sets active sensors to 1.
- Mode 2: two sensors. Pin value 1. Code sets active sensors to 2.
- Doaa tested the switch as a 3-state toggle: 1, middle, 2. The middle position kept switching between mode 1 and mode 2.
- Working code keeps the latest stable mode. If there is no latest mode yet, it uses mode 1. Code: `controller/mode_switch.py`.
- Display and mode fix is on the board. `main.py` is running. Doaa still needs to confirm the middle switch holds last mode.
- Code does cover mode 2. Working `main.py` always shows sensor 2. Mode 2 uses sensor 2 in the valve rule.

### Sensor 1

- Type from Doaa: K type.
- Length: 200 mm.
- Thread: 3/4 inch.
- Place: installed on the upper hot outlet tube.
- Chip-select: `X5`. Doaa confirmed chip select `X5`.
- SO: `X7`. SCK: `X6`. Doaa answered these.
- Code bus: `SPI(1)`.
- Default pyboard v1.1 SPI(1) pins: `X6` clock, `X7` data in, `X8` data out. The recovered code does not name `X6`, `X7`, or `X8`. Those names come from the board pinout for `SPI(1)`.
- Doaa named SCK `X6` and SO `X7`. Those match the default clock and data-in pins. `X8` is not used. Sensor reads use chip select, clock, and data in only.
- Display: CLK `Y1`, DIO `Y2`.
- Offline test: a short K type probe can replace sensor 1.
- Sensor 1 is installed. It cannot be brought to the bench.

### Sensor 2

- Type from Doaa: K type.
- Length: 50 mm.
- Thread: 1/2 inch.
- Place: not installed. It can be tested offline.
- Chip-select: `Y5`. Doaa confirmed chip select `Y5`.
- SO: `Y7`. SCK: `Y6`. Doaa answered these.
- Code bus: `SPI(2)`.
- Default pyboard v1.1 SPI(2) pins: `Y6` clock, `Y7` data in, `Y8` data out. A comment in recovered `temp_sens.py` names `Y6` and `Y7`. The live code does not set those pins by name. It opens `SPI(2)`.
- Doaa named SCK `Y6` and SO `Y7`. Those match the default clock and data-in pins, and the comment in recovered `temp_sens.py`. `Y8` is not used. Sensor reads use chip select, clock, and data in only.
- Display: CLK `X9`, DIO `X10`.

### Spare probe

- Type from Doaa: K type.
- Length: 200 mm.
- It can be used offline.

### SPI

Doaa asked what SPI is used for.

- SPI is for the sensor boards.
- Sensor 1 uses `SPI(1)`. Sensor 2 uses `SPI(2)`.
- Displays use TM1637 clock and data. Displays do not use SPI.
- SPI wire check: answered by Doaa.
- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`.
- SO and SCK sit on the default SPI data-in and clock pins.
- `X8` and `Y8` are not used. Sensor reads use chip select, clock, and data in only.

### Displays

- Code drives two sensor displays, plus display 3 for the set temperature.
- Display 1: CLK `Y1`, DIO `Y2`. Code uses this for sensor 1.
- Display 2: CLK `X9`, DIO `X10`. Code uses this for sensor 2.
- Display 3: clock `Y3`, data `Y4`. Doaa answered these pins.
- Doaa asked which pins drive the other 2 displays. Code says display 1 is `Y1`/`Y2` and display 2 is `X9`/`X10`. Display 3 pins come from Doaa.
- Live check from Doaa: there is no blue display. One green and two red.
- Top display is green: set temperature. Clock `Y3`, data `Y4`.
- Middle display is red: sensor 1. Sensor 1 showed on the middle display, so display 1 pins `Y1`/`Y2` stay. No pin swap.
- Bottom display is red: sensor 2. Display 2 pins `X9`/`X10` stay.
- Earlier note said blue is inlet, green is set temp, red is outlet. The live check found no blue display.
- Recovered code does not name colors. Recovered code does not name display 3.
- Working `controller/tmp_set.py` uses display 3 for the set temperature: clock `Y3`, data `Y4`.
- Green display layout: two digits for set temp 40 to 99, third digit off, rightmost digit 1 or 2 for the mode from pin `X1`.
- Sensor displays still show temperatures.
- Doaa tested the board. All 3 displays kept blinking for a very short time. Working code now keeps the displays steady. A refresh does not blank first.
- Display and mode fix is on the board. `main.py` is running. After that copy, sensor 1 read 25 and sensor 2 read 24. Later recorded reading: sensor 1 17, sensor 2 16. Doaa still needs to confirm displays stay steady.
- Displays use TM1637 clock and data. They do not use SPI.
- On start, both sensor displays show their start value. The start value is `-254`.
- Mode 2 showed 25 on the bottom display. Back to mode 1, that display had shown `----`. Working code now keeps the sensor 2 start or current value when leaving mode 2.
- Third display pins are answered: clock `Y3`, data `Y4`. The recovered files do not name a third CLK or DIO pair.

### Buttons

- First pin names: plus `Y11` and `5V`, minus `Y12` and `5V`.
- Live test: plus and minus were swapped. Minus increased. Plus decreased.
- Working pins after that test: plus `Y12` and `5V`. Minus `Y11` and `5V`.
- Hold a button to keep changing the set temperature. Working code now does that. Button swap and hold-to-repeat were written.
- Button code is in `controller/tmp_set.py`. Recovered files do not name `Y11` or `Y12`.
- The plus and minus buttons set the set temperature.
- Button test is partly done. Issues found: swapped buttons, and no hold-to-repeat.
- The plan has no later button retest result. Board retest of buttons is still pending.

### Valve relays

- `fau` in the code means the valve.
- Relay 1 pin: `X12`. Relay 2 pin: `X11`.
- Relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly.
- Doaa confirmed relay 1 on and relay 2 off when only `X12` was on.
- Both relays are active-low. On means the pin is 0. Off means the pin is 1.
- Doaa said 105 seconds was her real measurement. Working config has `open_travel_time` 105 and `close_travel_time` 105. Open uses `open_travel_time`. Close uses `close_travel_time`. A later live check can still update those two config values.
- Old recovered code used one 105 second time for open and close.
- Open: relay 2 off, relay 1 on. One relay on and one relay off.
- Close: both relays on.
- Hold: both relays off.
- After a timed middle move, `faucet.py` turns both relays off and holds 3 seconds.
- Target 0: keep both close relays on with no time limit until a new target is needed.
- Target full travel: open for the remaining travel, then both relays off.
- Valve 0%: both relays on. Valve 100%: both relays off.
- The close end drive does not sleep, so temperature reads continue.
- Live serial about 10:00 IST: sensor 1 52, sensor 2 51, target 0, both close relays on.
- Bench relay cases with fake sensors passed. Live system test is next.

### Valve label, from Doaa's notes

These notes come from the valve image. They are label notes. They are not a measured test.

- Model on the label: Belimo LR230.
- Supply on the label: AC230V.
- Torque on the label: 4 Nm.
- Travel on the label: 80 to 110 seconds.
- Terminals from Doaa: 1 = N, 2 = L1, 3 = switched control.

### Official Belimo datasheet

Official LR230(-S) datasheet, products no longer available:

https://www.belimo.com/mam/general-documents/datasheets/Phased_Out_products/belimo_LR24_-S_datasheet_en-gb.pdf

Facts stated on that official LR230(-S) sheet:

- Model: LR230(-S).
- Supply: AC 230 V 50/60 Hz.
- Supply range on that sheet: AC/DC 198...264 V.
- Torque: min. 4 Nm at nominal voltage.
- Running time: 80...110 s (0...4 Nm).
- The sheet states one running time. It does not state a separate open time and a separate close time.
- Control: open-close, 1-wire control.
- Wiring diagram: N and L1, terminals 1, 2, and 3. Switch position 1: A-AB = 100%. Switch position 0: A-AB = 0%.
- These are stated datasheet facts. They are not a measured travel time on this valve.

Current Belimo sheet for the later LR230A model:

https://www.belimo.com/mam/general-documents/datasheets/en-gb/belimo_LR230A_datasheet_en-gb.pdf

Facts stated on that LR230A sheet:

- Model: LR230A. This is not the LR230 name on Doaa's label notes.
- Supply: AC 100...240 V.
- Torque: 5 Nm.
- Running time motor: 90 s / 90°.
- The sheet states one motor running time. It does not state a separate open time and a separate close time.
- Wire colours: 1 = blue, 2 = brown, 3 = white.
- AC 230 V open/close drawing: N to terminal 1, L to terminal 2, terminal 3 to the switch, other side of the switch to L.

The label notes and the official LR230(-S) sheet agree on LR230, AC 230 V, 4 Nm, and 80 to 110 seconds. The current LR230A sheet disagrees: LR230A, AC 100...240 V, 5 Nm, 90 s / 90°. Write both. Do not pick one as Doaa's measurement.

Doaa's terminal notes: 1 = N, 2 = L1, 3 = switched control. The official LR230(-S) sheet shows N, L1, and terminals 1, 2, and 3. The LR230A sheet names 1, 2, and 3 as above. These are stated facts. They are not a live wire check.

### Sensor boards

- Sensor boards are `MAX6675K`, from Doaa's photo.
- They are not `MAX31865`.
- Earlier photo labels that looked like `MAX31865` were wrong or misread.
- Record `MAX6675K`.
- Doaa says the sensors are K type. That matches `MAX6675K` boards.
- Recovered `temp_sens.py` still has a commented import of `adafruit_max31865`. That comment is in the recovered file. It is not the board name from Doaa's photo.
- Live decode in recovered `temp_sens.py` is MAX6675-style, not MAX31865. The bit math still does not match the MAX6675 sheet. See `docs/sensor-check.md`.
- MAX6675 decode module `controller/max6675.py` is written. It is connected in `controller/temp_sens.py`. Recovered `temp_sens.py` is unchanged. Do not edit the recovered file.

## Sensor calibration

Doaa thinks the sensors may need calibration. That is a thought to check. It is not a proven fault. Recorded readings exist. A calibration fix was not added. This stays pending.

- Sensor 1 is installed. It cannot be brought to the bench.
- Sensor 2 can be tested offline.
- A spare K type 200 mm probe can also be used offline.
- Calibrating sensor 2 or the spare probe does not prove the same calibration is valid for installed sensor 1.
- Each sensor and its board should be checked on its own.
- Do not invent a calibration method as fact.
- Do not invent an offset from a recorded reading.
- The MAX6675 sheet gives no user calibration method. The project check with another thermometer is in `docs/sensor-check.md`.
- Doaa named the other thermometer `c_sens`.
- Earlier sensor notes: other thermometers 21.6, 22.6, 23. Sensor 1 shows 26. Sensor 2 shows 25. This is a record only. No calibration fix was added.
- After an earlier board copy, `main.py` ran. Sensor 1 read 25. Sensor 2 read 24. Valve target 0. Those board readings are also a record only. They are not a calibration.
- Cold-water check, 2026-12-31: Doaa put both sensors and another thermometer in cold water. The other thermometer showed 12. After a long time, sensor 1 showed 16 and sensor 2 showed 15. This is a recorded reading, not a calibration fix. No offset was added.
- Later recorded reading, 2026-12-31: `c_sens` 13.8, sensor 1 17, sensor 2 16. Close relays stayed on. This is a recorded reading only. No calibration fix. No offset was added.
- Live readings after the freeze fix and the faster display change, 2026-12-31: `c` is `c_sens`. `1` is sensor 1 display. `2` is sensor 2 display. c=16.2 1=20 2=19; c=32 1=32 2=32; c=37.1 1=38 2=37; c=39.4 1=41 2=40; c=40.9 1=44 2=42; c=44.5 1=45 2=44; c=40.9 1=42 2=42; c=54.3 1=54 2=55; c=58.2 1=58 2=58; c=56.8 1=56 2=56; c=56.2 1=55 2=54; c=55.5 1=54 2=53; c=56.8 1=58 2=58; c=50.4 1=51 2=51; c=59.6 1=60 2=60; c=61.9 1=64 2=64; c=63.5 1=66 2=65. Displays follow `c_sens` up and down. Freeze looks fixed. Faster display shows the latest sample about every 0.25 s. Most gaps are about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant, so calibration stays open. Doaa is not fully sure about `c_sens`. This is a recorded reading only. No calibration fix. No offset was added. Calibration stays pending.

## Set temperature and limits

Doaa answered these set-temp rules.

- The low setting is the lower limit.
- The lower limit is 40. Doaa asked to set it to 40.
- The high limit stays 99. Doaa confirmed that number.
- The set temperature is between the lower limit and the high limit. That means between 40 and 99.
- Live set temperature is 61. Doaa said 61 is OK.
- The plus and minus buttons set the set temperature.
- Save the last set temperature in `set_temp.txt`. Read that file on start.
- Doaa named the save file `set_temp.txt`.
- Old `config.py` named that file `last_tmp.txt`. Recovered `last_tmp.txt` is empty. `last_tmp.txt` is not the new file name.
- If the file is empty, the initial set temp is 75, and blink 3 times.
- If trying to go above the high limit, blink HI 3 times and return to the high limit. The high limit is 99.
- If the set temperature tries to go below the lower limit, blink LO 3 times and return to the lower limit. The lower limit is 40. Doaa confirmed this LO rule is exactly like the high temp rule.
- Doaa said LO was not seen blinking. Working code now uses 0.5 seconds between each HI or LO blink. Recovered `tm1637.py` is unchanged.
- Doaa later tested the board. HI and LO blinked at the limits, but HI/LO and the set temperature were swapped in order. Working code now shows the set temperature normally. HI or LO blinks only when a limit is hit, 3 times, 0.5 seconds apart, then returns to the set temperature.
- All 3 displays kept blinking for a very short time. Working `tm1637.py` `show()` writes all 4 digits and does not blank first, so the displays stay steady. `show('')` still clears, so a real blink can be seen.
- Display and mode fix is on the board. `main.py` is running. Doaa still needs to confirm displays stay steady, HI/LO order, and middle switch holds last mode.
- Green display: two set-temp digits, third digit off, mode on the rightmost digit.

The set temperature stays, as in her earlier answer. The new rule does not use only the low and high settings.

## The new rule

The stove heats water for the floor tubes. Cold water from the floor goes to a pump, then to the 3-way valve.

- Valve closed, 0%: water bypasses the stove and returns to the floor.
- Valve open, 100%: water goes through the stove heating tubes, then back to the floor.

New rule, using measured temperature, the set temperature, and the lower limit:

- At or below the lower limit 40: valve 0%.
- At or above the set temperature: valve 100%.
- Between the lower limit and the set temperature: open in proportion.

The lower limit is 40. The high limit is 99. The set temperature stays between 40 and 99. The valve acts from the set temperature and the lower limit.

Example of the proportion, with names only:

`open_part = (measured_temp - low_temp) / (set_temp - low_temp)`

Then turn that part into a timed valve position. Doaa said 105 seconds was her real measurement. Working config uses `open_travel_time` 105 and `close_travel_time` 105. A later live check can still update those two config values.

The timed valve rule is written in `controller/valve_rule.py`. At or below 40: closed, position 0. At or above the set temperature: open, full travel. Between 40 and the set temperature: open in proportion. The target is clamped between 0 and full travel. Room temp 25 stays at 0. Start still closes for `close_travel_time`. Step time for 1 degree = `105 / (set_temp - 40)`. Live set 61 gives `105 / 21 = 5` seconds per degree. Bench relay cases with fake sensors passed. Live system test is next.

Doaa corrected the end positions. Valve 0% means both relays on. Valve 100% means both relays off. Working `controller/faucet.py` keeps both relays on at target 0. At target full travel it opens for the remaining travel, then both relays off. Middle positions use timed steps, then both relays off, then a 3 second hold. Unit tests: 120 passed on commit `c4a1a472a330105c2cf294fd78b1feb4bdd7ca14`.

Two modes stay:

- Mode 1, one sensor: use sensor 1, the hot outlet.
- Mode 2, two sensors: the valve follows both sensors. There is a delta between them. The delta is not constant. Do not invent a delta number. Sensor 2 can heat up when the valve is closed, because inlet water can sit near the stove side.
- Doaa agreed to this two-sensor order:
  - When the valve is open and water is moving, use sensor 1 as the main heat reading.
  - When the valve is closed, if sensor 2 reaches the set temperature, open the valve.
  - If sensor 1 jumps high while the valve is closed, do not treat that alone as proof the water is that hot.

Both valve outputs are joined. There is no reverse system. The new rule must not try to drive the valve both ways as two separate moves.

## What stays from the old code

- Keep timed steps for middle positions. The actuator is timed. It is not a true analog valve.
- Keep timed full travel for middle moves. Doaa said 105 seconds was her real measurement. Working config has `open_travel_time` and `close_travel_time`, both 105. A later live check can still update those two config values.
- At 0%, keep both relays on until the target changes. At 100%, open for the remaining travel, then both relays off.
- Keep the two modes on pin `X1`. The switch is 3-state: 1, middle, 2. Middle keeps the latest stable mode.
- Keep sensor reading, displays, and relay on/off from the recovered files, unless a later check finds a fault. Working copies are in `controller/`. Live sensor reads in `controller/temp_sens.py` use `controller/max6675.py`.
- Keep moving the valve by the time difference between the current timed position and the new timed position for middle targets, as `faucet.py` already does.
- Everything kept from the old code must have unit tests and must be verified working before it is treated as done.

## What to fix first

Do this before any new code can run:

1. Done. A valid `boot.py` is on the board. The recovered file was all `0xFF`. The reset already happened on 2026-12-30. New `boot.py` ran. `main.py` failed because `tmp_set.py` is missing. The valve did not start. Do not write to the board in this plan step.
2. Partly done. `tmp_set.py` is written. Button swap and hold-to-repeat were written. First board test found plus and minus swapped, and hold did not repeat. The plan has no later button retest result. Board retest of buttons is still pending.
3. Check the sensor 0 reading. After install, sensors read 0. After uninstall, they worked again. That is a risk to check. The cause is not known from the files. This test was not run.
4. Done. Doaa identified the sensor boards as `MAX6675K` from her photo. Earlier photo labels that looked like `MAX31865` were wrong or misread. Record `MAX6675K`.
5. Check each sensor and its board on its own. Sensor 2 and the spare K type 200 mm probe can be tested offline. Sensor 1 is installed and cannot be brought to the bench. A calibration of sensor 2 or the spare probe does not prove the same calibration for sensor 1. Do not invent a calibration method as fact. Doaa named the other thermometer `c_sens`. Earlier sensor notes: other thermometers 21.6, 22.6, 23. Sensor 1 shows 26. Sensor 2 shows 25. Cold-water check: other thermometer 12. After a long time, sensor 1 showed 16 and sensor 2 showed 15. Later recorded reading: `c_sens` 13.8, sensor 1 17, sensor 2 16. Live readings after the freeze fix and the faster display change: displays followed `c_sens` up and down, from 16.2 to 63.5. Freeze looks fixed. Faster display shows the latest sample about every 0.25 s. Most gaps are about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant. Record only. Do not invent an offset. Calibration stays open. Doaa is not fully sure about `c_sens`.
6. Done as Doaa's measurement. Doaa said 105 seconds was her real measurement. Config has `open_travel_time` and `close_travel_time`, both 105. A later live check can still update those two config values. Do not treat a datasheet time or a label time as Doaa's measurement.
7. Done. MAX6675 decode module is written and connected in `controller/temp_sens.py`. Recovered `temp_sens.py` is unchanged.
8. Done in `controller/`: the timed valve rule is written. Unit tests passed. `main.py` ran and valve target was 0. Close relays stayed on. Bench relay cases with fake sensors passed. Live system test is next. Live log NEW around `-119` is clamped in the new rule.
9. Display and mode fix is on the board. `main.py` is running. Later recorded reading: sensor 1 17, sensor 2 16. Valve target 0. Doaa still needs to confirm displays stay steady, HI/LO order, and middle switch holds last mode.
10. Done in `controller/`: valve 0% keeps both relays on. Valve 100% opens for the remaining travel, then both relays off. The main loop still reads temperature. Middle positions still use timed steps. Unit tests passed. Close relays stayed on.
11. Copy script keeps the pyboard clean. It copies only the controller modules. It keeps `boot.py` and `set_temp.txt`. It removes unused files before the copy. After each write it removes sidecar files. Unit tests: 124 passed on commit `e7fb30efe268149d65aaedf4b4de572da31f6c08`.
12. Done. Lower limit is 40. High limit stays 99. Live set temperature is 61. Doaa said 61 is OK.
13. Done. Bench relay cases with fake sensors passed. Live system test is next. Doaa will take the board to the heating system. The board is ready for that live test.

What to check for the 0 reading:

- Sensor wires and plugs after install.
- Whether the sensor bodies or cables touch metal, water, or stove parts.
- Whether sensor 1 and sensor 2 are swapped.
- Whether the displays show 0, or a fault mark such as `----`.
- Whether the board still reads the sensors when they are off the pipes.
- Whether install work moved or pinched the SPI or chip-select wires. Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`.
- Whether a short K type probe on sensor 1 reads a real room temperature offline.

Do not write a cause as fact until those checks are done.

## Open questions

### Answered

- Display colors: live check. There is no blue display. Top is green set temp. Middle is red sensor 1. Bottom is red sensor 2. Recovered code does not name colors.
- First tests: the controller is off the heating system.
- Button pins: first names were plus `Y11` and minus `Y12`. Live test found them swapped. Working pins are plus `Y12` and minus `Y11`. The button test is partly done.
- Travel time: Doaa said 105 seconds was her real measurement. Config has `open_travel_time` and `close_travel_time`, both 105. A later live check can still update those two config values.
- `tmp_set.py`: written in `controller/`. Button swap and hold-to-repeat were written. The plan has no later button retest result. Board retest of buttons is still pending.
- MAX6675 decode: module is written and connected in `controller/temp_sens.py`. Recovered file unchanged.
- Low setting: Doaa said the low setting is the lower limit. Doaa set the lower limit to 40.
- High limit: Doaa confirmed the high limit stays 99.
- Set temperature: it stays between 40 and 99. The plus and minus buttons set it. Live set temperature is 61. Doaa said 61 is OK. The set temperature stays, as in her earlier answer. The new rule does not use only the low and high settings.
- Last set point: save it in a file and read it on start.
- Save file name: Doaa named `set_temp.txt`. The last set temperature is saved in `set_temp.txt` and read on start. Old `last_tmp.txt` is not the new file name.
- Empty set-point file: initial set temp is 75, and blink 3 times.
- Above the high limit: blink HI 3 times and return to the high limit.
- Below the lower limit: if the set temperature tries to go below 40, blink LO 3 times and return to 40. Doaa confirmed this is exactly like the high temp rule.
- LO blink: Doaa said LO was not seen blinking. Working code blinks HI and LO 3 times, with 0.5 seconds between each blink, then returns to 99 or 40. Display and mode fix is on the board. Doaa still needs to confirm HI/LO order.
- HI/LO order: Doaa tested the board. HI and LO blinked at the limits, but HI/LO and the set temperature were swapped in order. Working code shows the set temperature normally, blinks HI or LO only when a limit is hit, then returns to the set temperature. Display and mode fix is on the board. Doaa still needs to confirm HI/LO order.
- Display flash: all 3 displays kept blinking for a very short time. Working code keeps them steady. Display and mode fix is on the board. Doaa still needs to confirm displays stay steady.
- Green display mode: two set-temp digits, third digit off, rightmost digit 1 for one sensor and 2 for two sensors. Sensor displays still show temperatures.
- Mode switch: 3-state, 1 / middle / 2. Middle kept switching. Working code keeps the latest stable mode. No latest mode yet: mode 1. Display and mode fix is on the board. Doaa still needs to confirm middle switch holds last mode.
- Earlier sensor notes: other thermometers 21.6, 22.6, 23. Sensor 1 shows 26. Sensor 2 shows 25. Record only. No calibration fix. Calibration stays pending.
- Other thermometer name: Doaa named the other thermometer `c_sens`.
- Cold-water check: both sensors and another thermometer in cold water. Other thermometer 12. After a long time, sensor 1 showed 16 and sensor 2 showed 15. Recorded reading, not a calibration fix. Do not invent an offset. Calibration stays pending.
- Later recorded reading: `c_sens` 13.8, sensor 1 17, sensor 2 16. Close relays stayed on. Recorded reading only. No calibration fix. Calibration stays pending.
- Live readings after the freeze fix and the faster display change: displays followed `c_sens` up and down, from 16.2 to 63.5. Freeze looks fixed. Faster display shows the latest sample about every 0.25 s. Most gaps are about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant. Recorded reading only. No calibration fix. Do not add an offset. Calibration stays pending. Doaa is not fully sure about `c_sens`.
- After an earlier board copy: `main.py` is running. Sensor 1 read 25. Sensor 2 read 24. Valve target 0.
- User setpoint: the old user setpoint stays. The new rule does not use only the low and high settings.
- Two-sensor mode: the valve follows both sensors. There is a delta between them. The delta is not constant. Do not invent a delta number.
- Two-sensor order: Doaa agreed. When the valve is open and water is moving, use sensor 1 as the main heat reading. When the valve is closed, if sensor 2 reaches the set temperature, open the valve. If sensor 1 jumps high while the valve is closed, do not treat that alone as proof the water is that hot.
- Sensor 2 hot while the valve is closed: the valve should open. Hot means sensor 2 reached the set temperature.
- Sensor boards: `MAX6675K`, from Doaa's photo. Not `MAX31865`. Earlier photo labels that looked like `MAX31865` were wrong or misread.
- Display pins Doaa asked about: code says display 1 is `Y1`/`Y2` and display 2 is `X9`/`X10`.
- Third display pins: Doaa answered. Clock `Y3`. Data `Y4`. Recovered code does not name display 3. Working `controller/tmp_set.py` uses those pins.
- SPI: SPI is for the sensor boards. Displays use TM1637 clock and data, not SPI.
- SPI wire check: Doaa answered. Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. SO and SCK match the default SPI data-in and clock pins.
- Unused SPI data-out pins: `X8` and `Y8` are not used. Sensor reads use chip select, clock, and data in only.
- Timed valve rule: written in `controller/valve_rule.py`. Valve target was 0. Close relays stayed on. Bench relay cases with fake sensors passed. Live system test is next.
- Valve ends: Doaa corrected this. Valve 0% means both relays on. Valve 100% means both relays off. Working code does that.
- Relay hold: close both on, open one on and one off, hold both off. After a middle step, hold 3 seconds.
- Valve target: uses the set temperature and the lower limit 40. High limit 99 still caps the set.
- Relay wiring: relay 1 / `X12` goes to L1. Relay 2 / `X11` goes to the switched control. N is connected directly. Doaa confirmed relay 1 on and relay 2 off when only `X12` was on.
- Bench relay: cases with fake sensors passed.
- Board ready: the board is ready for the live system test. Doaa will take it to the heating system.

### Still open

- Why did sensors read 0 after install? That check was not run. Do not treat a cause as known.
- Do the sensors need calibration? Calibration is still open. Doaa is not fully sure about `c_sens`. Doaa named the other thermometer `c_sens`. Earlier sensor notes: other thermometers 21.6, 22.6, 23; sensor 1 shows 26; sensor 2 shows 25. Cold-water check: other thermometer 12; after a long time, sensor 1 showed 16 and sensor 2 showed 15. Later recorded reading: `c_sens` 13.8, sensor 1 17, sensor 2 16. Live readings after the freeze fix and the faster display change: displays followed `c_sens` up and down, from 16.2 to 63.5. Most gaps are about 1 to 3 degrees. Cold start was high (16.2 vs 20 and 19). Gap is not constant. Do not invent a calibration method or an offset as fact. No offset was added. Calibration stays pending.
- Do plus increase, minus decrease, and hold-to-repeat work on the board? Button swap and hold-to-repeat were written. The plan has no later button retest result. Board retest of buttons is still pending.
- Does the live system test keep the target between 0 and full travel? Bench relay cases with fake sensors passed. Live system test is next. Doaa will take the board to the heating system. The board is ready for that live test.
- Do HI and LO blink 3 times with 0.5 seconds between blinks, and does LO show? Display and mode fix is on the board. Doaa still needs to confirm HI/LO order.
- Does the set temperature show normally, with HI or LO only when a limit is hit, then a return to the set temperature? Display and mode fix is on the board. Doaa still needs to confirm HI/LO order.
- Do all 3 displays stay steady, with no short blink on each refresh? Display and mode fix is on the board. `main.py` is running. Doaa still needs to confirm displays stay steady.
- Does the 3-state mode switch keep the latest stable mode in the middle position? Display and mode fix is on the board. Doaa still needs to confirm middle switch holds last mode.
- Does the green display show two set-temp digits, a blank third digit, and mode 1 or 2 on the right? Sensor displays should still show temperatures.
- A later live check can still update `open_travel_time` and `close_travel_time`.
- Close relays stayed on at target 0. At 100%, does the valve hold with both relays off after the open travel? Working code does that. Bench relay cases passed. Live system test is next.
