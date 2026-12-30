# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard. The valve was not run.
This is not a board release. Doaa still needs to press the buttons on the board.

Test command: `python3 scripts/run_unit_tests.py`

Result: 25 tests, all passed.

Code and tests commit: `ee42328db36348750c9ecef23367383d0df987ab`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_steps_only_once` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `ee42328db36348750c9ecef23367383d0df987ab` | pass |
