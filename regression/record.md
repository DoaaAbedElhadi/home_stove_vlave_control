# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard in this step. The valve was not run.
This is not a board release.

Doaa said LO was not seen blinking. Working code now blinks HI and LO 3 times,
with 0.5 seconds between each blink, then returns to 99 or 55.
The working TM1637 show path now clears all 4 digits, so the blink can be seen.

The green set-temperature display now shows 55 to 99 as two digits.
The third digit stays off. The rightmost digit shows the mode:
1 for one sensor, 2 for two sensors. Sensor displays still show temperatures.

These changes are in `controller/`. They are not on the board yet.

Test command: `python3 scripts/run_unit_tests.py`

Result: 73 tests, all passed.

Code and tests commit: `10d29c6ea53ce9ba35615d36ec82b70a5d111177`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_clears_then_writes_hi` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_clears_then_writes_lo` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `10d29c6ea53ce9ba35615d36ec82b70a5d111177` | pass |
