# Working controller code

This folder is the working code for the stove valve controller.

`recovered-pyboard/` stays as the recovered board copy. Do not edit that folder.

## Files

- `tmp_set.py`: new set-temperature code. There was no old `tmp_set.py` to restore.
- `config.py`: recovered values, plus `open_travel_time` and `close_travel_time`.
- `main.py`, `faucet.py`: working copies that use the two travel time names.
- `relay.py`, `temp_sens.py`, `tm1637.py`: copies of the recovered modules.

## Pins used by `tmp_set.py`

- Plus button: `Y11` and `5V`
- Minus button: `Y12` and `5V`
- Display 3: clock `Y3`, data `Y4`

## Set temperature

- Stays between 55 and 99
- Saved in `set_temp.txt` and read on start
- Empty file: start at 75 and blink 3 times
- Above 99: blink HI 3 times and return to 99
- Below 55: blink LO 3 times and return to 55

Do not copy these files to the pyboard until a later step says to.
