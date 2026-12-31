# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
This record is for the MAX6675 conversion-wait fix. Board copy comes after merge.

Cause: the sample thread read SPI every 1/30 s. MAX6675 needs up to
220 ms after CS goes high. Fast reads kept returning the same word.

Fix: wait 250 ms after CS goes high before the next read.
`sample_interval` is 0.25 s.

Test command: `python3 scripts/run_unit_tests.py`

Result: 104 tests, all passed.

Code and tests commit: `59da71be95321457bcc9b8295bc1c6116532ee98`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_end_drive_does_not_block_with_a_sleep_loop` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_full_to_zero_switches_from_open_drive_to_close_drive` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_main_loop_reads_temperature_before_positioning` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_close_then_opens_with_timed_step` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_open_then_closes_with_timed_step` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_open_relays_on_across_calls` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_opening_without_sleep` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_close_relays_on_across_calls` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_closing_without_sleep` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetEndDriveTest.test_zero_to_full_switches_from_close_drive_to_open_drive` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_middle_open_still_uses_timed_step` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_reads_again_when_no_thread_is_running` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_new_reads_replace_a_frozen_sample_window` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_once_waits_for_max6675_conversion` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_sample_interval_is_at_least_conversion_time` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_thread_marks_itself_stopped_when_it_exits` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDecodeTest.test_stopped_read_thread_does_not_freeze_last_temp` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_restarts_a_stopped_read_thread` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `59da71be95321457bcc9b8295bc1c6116532ee98` | pass |
