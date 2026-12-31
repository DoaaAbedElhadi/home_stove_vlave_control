# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
This record is for the valve drive fix. The new code is on the board.
Serial showed close, open, hold, and full-open drive. Live valve motion was not watched.

Cause: mode 1 ignored the set temperature. The valve used 55 and 99 only.
A middle move did not wait before the next position change.
Live serial at about 10:00 IST showed both close relays staying on
while sensor 1 was 52 and sensor 2 was 51. That is target 0, below 55.

Fix: close both relays on. Open one relay on and one off.
After a middle step, both relays off. Hold 3 seconds.
Target uses the set temperature and the lower limit 55.
At 0% or 100% the drive still stays on until a new target is needed.
Limits stay 55 and 99. Travel stays 105 s. No temperature offset.

Test command: `python3 scripts/run_unit_tests.py`

Result: 119 tests, all passed.

Code and tests commit: `b32de88f3f88ed570fd3f0579088dc7dd10868df`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_end_drive_does_not_block_with_a_sleep_loop` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_full_to_zero_switches_from_open_drive_to_close_drive` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_main_loop_reads_temperature_before_positioning` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_close_then_opens_with_timed_step` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_open_then_closes_with_timed_step` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_open_relays_on_across_calls` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_opening_without_sleep` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_close_relays_on_across_calls` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_closing_without_sleep` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetEndDriveTest.test_zero_to_full_switches_from_close_drive_to_open_drive` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetRelayHoldTest.test_after_step_both_relays_off_to_hold` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetRelayHoldTest.test_close_turns_both_relays_on` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetRelayHoldTest.test_faucet_source_names_close_open_and_hold_relay_states` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_seconds_is_at_least_a_few_seconds` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_waits_a_few_seconds_before_next_move` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetRelayHoldTest.test_open_turns_one_relay_on_and_one_relay_off` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_middle_open_still_uses_timed_step` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_relay.RelayTest.test_close_sets_both_active_low_pins_to_0` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_relay.RelayTest.test_hold_sets_both_active_low_pins_to_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_relay.RelayTest.test_open_sets_one_active_low_pin_on_and_one_off` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_display_updates_when_a_valid_sample_is_ready` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_reads_again_when_no_thread_is_running` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_new_reads_replace_a_frozen_sample_window` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_once_waits_for_max6675_conversion` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_thread_marks_itself_stopped_when_it_exits` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_sample_interval_is_at_least_conversion_time` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_shown_temp_follows_the_latest_sample` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDecodeTest.test_stopped_read_thread_does_not_freeze_last_temp` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_restarts_a_stopped_read_thread` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_set_temp_is_full_open` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion_when_set_temp_is_99` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_between_lower_limit_and_set_temp_opens_in_proportion` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_lower_limit_closes_even_if_set_temp_is_high` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_set_temp_changes_the_valve_target` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `b32de88f3f88ed570fd3f0579088dc7dd10868df` | pass |
