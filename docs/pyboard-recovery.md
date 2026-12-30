---
cursor:
  subagentId: "bc-b0205d57-ccbf-5afb-a16a-66d0a237a004"
---

# Pyboard recovery report

Updated 2026-12-30 about 20:24 IST (Asia/Jerusalem), after Doaa replaced the USB cable.
No files were written to the board. No serial REPL was opened. The valve was not run.

The home copy of this report is:

`/Users/tahamassalha/stove_valve/recovered-pyboard/REPORT.md`

## Current result

- USB sees the pyboard: `Pyboard Virtual Comm Port in FS Mode`, vendor `MicroPython`, serial `5375395B5731`.
- Serial device: `/dev/cu.usbmodem5375395B57312`. Not opened.
- Drive mounted: volume name `PYBOARD`, path `/Volumes/PYBOARD`, device `/dev/disk3s1`, FAT12, 114.7 KB.
- `boot.py` is corrupted: 366 bytes, every byte `0xFF`. It is not valid Python source.
- `tmp_set.py` is missing. `main.py` imports `from tmp_set import TMPSET`. Sidecar `._tmp_set.py` is present and is `0xFF` bytes.
- Copies were saved. Originals on the board were left in place.

## Volume file list

Path: `/Volumes/PYBOARD`

| Name | Bytes | Date on volume |
|---|---:|---|
| `boot.py` | 366 | 2015-01-01 00:00:00 |
| `main.py` | 2517 | 2024-12-15 22:52:28 |
| `config.py` | 1119 | 2025-01-11 14:12:06 |
| `faucet.py` | 1512 | 2025-01-11 12:34:40 |
| `relay.py` | 507 | 2025-01-11 13:25:26 |
| `temp_sens.py` | 5228 | 2025-01-11 12:43:44 |
| `tm1637.py` | 9118 | 2024-10-08 04:14:04 |
| `last_tmp.txt` | 0 | 2015-01-25 15:41:00 |
| `lastÿÿýÿ.txt` | 2 | 2015-01-18 09:47:12 |
| `._config.py` | 1024 | 2025-01-11 14:12:26 |
| `._main.py` | 4096 | 2025-01-11 14:10:52 |
| `._relay.py` | 4096 | 2025-01-11 13:25:52 |
| `._temp_sens.py` | 0 | 2025-01-11 12:44:00 |
| `._tm1637.py` | 3584 | 2025-01-11 12:27:02 |
| `._tmp_set.py` | 4096 | 2025-01-11 12:26:58 |
| `_BOO~17.PY` | 4096 | 2025-01-11 12:27:44 |
| `_FAUC~19.PY` | 4096 | 2025-01-11 12:35:04 |
| `_LAST~14.TXT` | 4096 | 2025-01-11 12:27:22 |
| `.fseventsd/fseventsd-uuid` | 36 | 2026-12-30 20:21:48 |

`tmp_set.py` is not on the volume. `last_tmp.txt` is empty. The 2-byte file contains ASCII `98`.

## boot.py verdict

Corrupted. 366 bytes, every byte `0xFF`. UTF-8 decode fails. There is no Python text to quote.

## Other .py files

`main.py`, `config.py`, `faucet.py`, `relay.py`, `temp_sens.py`, and `tm1637.py` are UTF-8 and parse as Python. `main.py` still cannot run as-is because `tmp_set.py` is missing.

## What main.py does

- Mode pin `X1` input. Active sensors = mode + 1.
- Sensor 1 CS `X5` (comment: upper). Sensor 2 CS `Y5` (comment: lower).
- SPI sensor decode in `temp_sens.py` matches MAX31865-style RTD data, then linear correction.
- Displays: sensor 1 CLK `Y1` DIO `Y2`; sensor 2 CLK `X9` DIO `X10`.
- Faucet relays: `X12` and `X11`, active-low.
- Loop: read temps, read setpoint from missing `TMPSET`, compute position, move faucet, sleep 1 s.
- `calc()` uses sensor 1 against the user setpoint, with lower delta 0 and upper delta 5. If sensor 2 is read, it also adjusts a stored lower position when sensor 1 is at/above 99 and sensor 2 is at/below 55, or the opposite condition.

## Copies saved

- `/Users/tahamassalha/stove_valve/recovered-pyboard/`
- `/Users/tahamassalha/stove_valve/recovered-pyboard/PYBOARD-volume/`
- `/Users/tahamassalha/Library/Application Support/Cursor/AgentStores/cursor_agent_stores/bc-3c63e409-c729-4438-afaf-d37c4ccd6bea/files/internal/recovered-pyboard/`

## Earlier check, 20:16 IST

USB did not see a pyboard. After the cable change, the board appeared.
