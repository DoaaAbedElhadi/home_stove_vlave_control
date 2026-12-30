# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard in this step. The valve was not run.
This is not a board release.

Doaa tested the board. Working code now:

- Keeps all 3 displays steady. A refresh does not blank first.
- Shows the set temperature normally. HI or LO blinks only when a limit is hit, 3 times, 0.5 seconds apart, then returns to the set temperature.
- Holds the latest stable mode on the 3-state switch. Middle does not keep switching. No latest mode yet: mode 1.

Sensor readings from this test, record only, no calibration fix:

- Other thermometers: 21.6, 22.6, 23
- Sensor 1 shows 26
- Sensor 2 shows 25

These changes are in `controller/`. They are not on the board yet.

Test command: `python3 scripts/run_unit_tests.py`

Result: 86 tests, all passed.

Code and tests commit: `fdc2d82a7095381c2cb8597acf93d7b69449cc41`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `fdc2d82a7095381c2cb8597acf93d7b69449cc41` | pass |
