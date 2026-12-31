# Regression record

## Status summary

Unit tests ran on a computer. They did not use the pyboard.
This record is for freeing pyboard space and printing a sensor 0 raw read.

A shown 0 is decoded from raw word 0. Open fault stays -254.
Board files were trimmed. A 0 or bad raw read prints S0, sensor number, raw word, and decoded value.
Nothing was copied to the pyboard in this step.

Test command: `python3 scripts/run_unit_tests.py`

Result: 194 tests, 193 passed, 1 skipped.
Skipped: truncated backup is not on this computer.

Code and tests commit: `69dc86a38772d8241f8e69e4a879ab2aa0ee2285`

Board copy is left for the iMac worker after merge.

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_bench_relay.BenchRelayTest.test_bench_limits_are_10_and_40` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_cases_cover_close_middle_and_full` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_main_source_keeps_real_sensors_as_normal_path` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_patch_bench_limits_writes_10_and_40` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_production_limits_stay_40_and_99` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_read_sim_temp_missing_file_keeps_real_sensors` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_read_sim_temp_reads_a_forced_value` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_serial_checks_match_relay_rules` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_sim_reads_cover_relay_targets_with_limits_10_and_40` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_start_wait_uses_sim_line_after_reboot` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_bench_relay.BenchRelayTest.test_tmp_set_reloads_set_temp_only_in_sim_mode` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_boot_prints_when_main_is_cut` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_change_writes_a_new_line` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_compress_is_used_only_when_smaller` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_cut_main_file_is_not_complete` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_default_log_path_stays_off_the_imac_live_run` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_error_line_is_saved` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_file_size_line_is_written_on_start` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_first_write_is_boot_and_has_needed_values` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_interval_writes_when_values_stay_the_same` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_log_source_does_not_write_every_loop` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_log_stays_under_the_size_cap` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_low_flash_skips_the_write` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_main_writes_the_log_after_positioning` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_same_values_do_not_write_every_loop` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_trim_keeps_newest_lines` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_usb_host_skips_flash_writes` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_usb_power_only_writes_the_log` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_board_log.BoardLogTest.test_usb_vbus_alone_is_not_a_host` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_good_main_keeps_running_and_saves_copy_when_usb_is_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_short_main_is_refused_when_no_good_copy` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_short_main_is_refused_when_usb_is_on` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_short_main_restores_from_main_ok_when_usb_is_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_usb_power_alone_still_restores_short_main` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_usb_read_path_does_not_write_main_ok` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_all_ff_boot_fails` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_all_ff_detects_old_boot_corruption` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_copy_script_restores_bad_boot` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_good_board_matches_repo` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_missing_main_fails` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_truncated_main_fails` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_expected_limits_are_40_and_99` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_main_loop_running_needs_set_and_sensor_lines` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_parse_limit_reads_min_and_max` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_parse_set_temp_reads_saved_value` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_read_board_limits_from_a_fake_folder` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_board_volume_helper_names_both_drive_names` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_format_report_names_used_and_free_bytes` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_measure_space_reports_used_and_free_bytes` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_read_board_log_fails_when_missing` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_read_board_log_reads_log_txt` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_read_board_log_unpacks_a_compressed_log` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_space_script_can_read_serial_when_drive_is_missing` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_config.ConfigTest.test_log_file_is_small_and_slow` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_boot_needs_restore_for_missing_ff_and_wrong_bytes` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_can_replace_counts_the_current_file` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_copy_keeps_an_existing_log` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_copy_list_is_only_controller_modules` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_copy_restores_main_from_main_ok` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_copy_script_source_names_clean_storage_rules` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_copy_writes_only_needed_files_and_removes_unused` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_copy_script.CopyScriptTest.test_keep_list_holds_boot_and_set_temp` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_close_end_drive_does_not_block_with_a_sleep_loop` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_full_to_zero_starts_close_with_both_relays_on` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_main_loop_reads_temperature_before_positioning` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_from_full_open_closes_with_timed_step` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_close_then_opens_with_timed_step` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_both_relays_off_across_calls` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_opens_then_holds_with_both_relays_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_close_relays_on_across_calls` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_closing_without_sleep` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetEndDriveTest.test_zero_to_full_stops_close_then_opens_then_holds_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_after_step_both_relays_off_to_hold` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_close_turns_both_relays_on` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_faucet_source_names_close_open_and_hold_relay_states` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_full_open_uses_open_relays_then_both_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_seconds_is_at_least_a_few_seconds` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_waits_a_few_seconds_before_next_move` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetRelayHoldTest.test_open_turns_one_relay_on_and_one_relay_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_middle_open_still_uses_timed_step` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_relay_states_follow_close_open_and_hold` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_main_cut_cause.MainCutCauseTest.test_5120_is_ten_flash_blocks` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_main_cut_cause.MainCutCauseTest.test_truncated_backup_is_prefix_of_full_file` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | skip |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_relay.RelayTest.test_close_sets_both_active_low_pins_to_0` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_relay.RelayTest.test_hold_sets_both_active_low_pins_to_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_relay.RelayTest.test_is_on_reads_active_low_pin` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_relay.RelayTest.test_open_sets_one_active_low_pin_on_and_one_off` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_restore_serial.RestoreSerialTest.test_serial_restore_source_turns_usb_drive_off_then_on` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_restore_serial.RestoreSerialTest.test_serial_restore_writes_controller_files_and_boot` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_display_updates_when_a_valid_sample_is_ready` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_empty_spi_buffer_stays_zero_and_reads_as_0` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_reads_again_when_no_thread_is_running` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_new_reads_replace_a_frozen_sample_window` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_normal_read_does_not_print_zero_debug` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_once_waits_for_max6675_conversion` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_thread_marks_itself_stopped_when_it_exits` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_sample_interval_is_at_least_conversion_time` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_shown_temp_follows_the_latest_sample` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_stopped_read_thread_does_not_freeze_last_temp` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_zero_or_bad_read_prints_raw_decoded_and_sensor` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDecodeTest.test_zero_word_reads_as_0_not_open_fault` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_restarts_a_stopped_read_thread` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_40_blinks_lo_3_times_and_returns_to_40` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_40_and_99` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_reload_from_file_changes_set_temp_without_blink` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_40_is_kept` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_40_blinks_lo_and_returns_to_40` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_set_temp_is_full_open` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_40_is_closed` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_between_40_and_99_opens_in_proportion_when_set_temp_is_99` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_between_lower_limit_and_set_temp_opens_in_proportion` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_lower_limit_closes_even_if_set_temp_is_high` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_set_temp_changes_the_valve_target` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `69dc86a38772d8241f8e69e4a879ab2aa0ee2285` | pass |
