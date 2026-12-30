# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
Nothing was written to the pyboard in this step. The valve was not run.
This is not a board release.

Doaa said when closing to 0% or opening to 100%, there is no time limit
or time step. Working code now:

- Target 0: keep closing until a new target is needed.
- Target 100%: keep opening until a new target is needed.
- Those end drives stay on across loops. They do not block temperature reads.
- Middle positions still use timed steps from open_travel_time and close_travel_time.

These changes are in `controller/`. They are not on the board yet.

Test command: `python3 scripts/run_unit_tests.py`

Result: 97 tests, all passed.

Code and tests commit: `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_end_drive_does_not_block_with_a_sleep_loop` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_full_to_zero_switches_from_open_drive_to_close_drive` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_main_loop_reads_temperature_before_positioning` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_close_then_opens_with_timed_step` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_open_then_closes_with_timed_step` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_open_relays_on_across_calls` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_opening_without_sleep` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_close_relays_on_across_calls` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_closing_without_sleep` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetEndDriveTest.test_zero_to_full_switches_from_close_drive_to_open_drive` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_middle_open_still_uses_timed_step` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `bf2f0a900127c0d1f786fbda21b86fc1f7cd07c6` | pass |
