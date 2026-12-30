# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard. The valve was not run.
This is not a board release. Doaa still needs to press the buttons on the board.

Test command: `python3 scripts/run_unit_tests.py`

Result: 48 tests, all passed.

Code and tests commit: `0962381d2a7286e13364656c53125e2915d8ef67`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_steps_only_once` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `0962381d2a7286e13364656c53125e2915d8ef67` | pass |
