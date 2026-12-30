# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard. The valve was not run.
This is not a board release. Doaa still needs to press the buttons on the board.

Test command: `python3 scripts/run_unit_tests.py`

Result: 36 tests, all passed.

Code and tests commit: `6be6d58a1714313dcfcede0c3b006e4b30dd05df`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_steps_only_once` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `6be6d58a1714313dcfcede0c3b006e4b30dd05df` | pass |
