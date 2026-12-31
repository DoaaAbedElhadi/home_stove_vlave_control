# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
This record is for the short main.py boot guard and the USB power log.

The log stays on pyboard flash. Cap 4096 bytes. Keep 8192 free bytes.
USB power alone still writes the log. A USB host still skips writes.
boot.py restores or refuses a short main.py. Copy checks free space before a write.

Test command: `python3 scripts/run_unit_tests.py`

Result: 190 tests, all passed.

Code and tests commit: pending

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.
