# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard in this step. The valve was not run.
This is not a board release.

Doaa ran a live board test. The button test is partly done. Issues found:

- Plus and minus were swapped.
- Holding a button did not keep changing the value.
- There is no blue display. Top is green set temp. Middle is red sensor 1. Bottom is red sensor 2.
- Display pins stay Y1/Y2 for sensor 1 and X9/X10 for sensor 2.
- Mode 2 showed 25 on the bottom sensor display. Back to mode 1, that display showed ----.
- Live log showed NEW position around -119.

Working code now swaps the buttons, adds hold-to-repeat, shows both sensor start values, and uses the timed valve proportion with a clamp. Those fixes are not on the board yet.

Test command: `python3 scripts/run_unit_tests.py`

Result: 62 tests, all passed.

Code and tests commit: `0c1fc78fce33929990fada27b39c1fbecbe3ed9e`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `0c1fc78fce33929990fada27b39c1fbecbe3ed9e` | pass |
