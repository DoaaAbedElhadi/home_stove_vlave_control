# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
This record is for the copy script space fix.

Cause: a copy filled the small pyboard flash. macOS sidecar
files took 4 KB each. Unused files also took space.

Fix: the copy script removes unused files before the copy.
After each write it removes sidecar files. It copies only
the controller modules. It keeps `boot.py` and `set_temp.txt`.

Valve 0% stays both relays on. Valve 100% opens for the remaining
travel, then both relays off.

Test command: `python3 scripts/run_unit_tests.py`

Result: 124 tests, all passed.

Code and tests commit: `e7fb30efe268149d65aaedf4b4de572da31f6c08`

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_copy_script.CopyScriptTest.test_copy_list_is_only_controller_modules` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_copy_script.CopyScriptTest.test_copy_script_source_names_clean_storage_rules` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_copy_script.CopyScriptTest.test_copy_writes_only_needed_files_and_removes_unused` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_copy_script.CopyScriptTest.test_keep_list_holds_boot_and_set_temp` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_close_end_drive_does_not_block_with_a_sleep_loop` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_full_to_zero_starts_close_with_both_relays_on` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_main_loop_reads_temperature_before_positioning` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_from_full_open_closes_with_timed_step` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_close_then_opens_with_timed_step` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_both_relays_off_across_calls` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_opens_then_holds_with_both_relays_off` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_close_relays_on_across_calls` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_closing_without_sleep` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetEndDriveTest.test_zero_to_full_stops_close_then_opens_then_holds_off` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_after_step_both_relays_off_to_hold` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_close_turns_both_relays_on` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_faucet_source_names_close_open_and_hold_relay_states` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_full_open_uses_open_relays_then_both_off` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_seconds_is_at_least_a_few_seconds` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_waits_a_few_seconds_before_next_move` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetRelayHoldTest.test_open_turns_one_relay_on_and_one_relay_off` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_middle_open_still_uses_timed_step` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_relay.RelayTest.test_close_sets_both_active_low_pins_to_0` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_relay.RelayTest.test_hold_sets_both_active_low_pins_to_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_relay.RelayTest.test_open_sets_one_active_low_pin_on_and_one_off` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_display_updates_when_a_valid_sample_is_ready` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_reads_again_when_no_thread_is_running` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_new_reads_replace_a_frozen_sample_window` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_once_waits_for_max6675_conversion` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_thread_marks_itself_stopped_when_it_exits` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_sample_interval_is_at_least_conversion_time` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_shown_temp_follows_the_latest_sample` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDecodeTest.test_stopped_read_thread_does_not_freeze_last_temp` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_restarts_a_stopped_read_thread` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_55_blinks_lo_3_times_and_returns_to_55` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_55_and_99` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_55_blinks_lo_and_returns_to_55` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_set_temp_is_full_open` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_55_is_closed` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_between_55_and_99_opens_in_proportion_when_set_temp_is_99` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_between_lower_limit_and_set_temp_opens_in_proportion` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_lower_limit_closes_even_if_set_temp_is_high` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_set_temp_changes_the_valve_target` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `e7fb30efe268149d65aaedf4b4de572da31f6c08` | pass |
