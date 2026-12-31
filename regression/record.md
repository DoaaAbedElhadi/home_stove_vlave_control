# Regression record

## Status summary

Unit tests passed on a computer. They did not use the pyboard.
This record is for the short main.py boot guard and the USB power log.

The log stays on pyboard flash. Cap 4096 bytes. Keep 8192 free bytes.
USB power alone still writes the log. A USB host still skips writes.
boot.py restores or refuses a short main.py. Copy checks free space before a write.

Test command: `python3 scripts/run_unit_tests.py`

Result: 190 tests, all passed.

Code and tests commit: `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c`

Board check after restore: files matched the repo. `main.py` ran.
SET 61. Sensors about 25 and 23. Target 0. Both relays on.
The iMac was using USB serial, so `log.txt` stayed empty.
Production USB power still writes the log.
The exact event that cut `main.py` after the lamp power cycle is still not proven.

## Test map

Each test is mapped to the commit that was tested. The code is not copied here.

| Test | Commit | Result |
|---|---|---|
| `test_bench_relay.BenchRelayTest.test_bench_limits_are_10_and_40` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_cases_cover_close_middle_and_full` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_main_source_keeps_real_sensors_as_normal_path` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_patch_bench_limits_writes_10_and_40` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_production_limits_stay_40_and_99` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_read_sim_temp_missing_file_keeps_real_sensors` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_read_sim_temp_reads_a_forced_value` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_serial_checks_match_relay_rules` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_sim_reads_cover_relay_targets_with_limits_10_and_40` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_start_wait_uses_sim_line_after_reboot` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_bench_relay.BenchRelayTest.test_tmp_set_reloads_set_temp_only_in_sim_mode` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_boot_prints_when_main_is_cut` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_change_writes_a_new_line` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_compress_is_used_only_when_smaller` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_cut_main_file_is_not_complete` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_default_log_path_stays_off_the_imac_live_run` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_error_line_is_saved` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_file_size_line_is_written_on_start` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_first_write_is_boot_and_has_needed_values` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_interval_writes_when_values_stay_the_same` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_log_source_does_not_write_every_loop` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_log_stays_under_the_size_cap` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_low_flash_skips_the_write` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_main_writes_the_log_after_positioning` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_same_values_do_not_write_every_loop` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_trim_keeps_newest_lines` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_usb_host_skips_flash_writes` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_usb_power_only_writes_the_log` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_board_log.BoardLogTest.test_usb_vbus_alone_is_not_a_host` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_good_main_keeps_running_and_saves_copy_when_usb_is_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_short_main_is_refused_when_no_good_copy` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_short_main_is_refused_when_usb_is_on` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_short_main_restores_from_main_ok_when_usb_is_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_usb_power_alone_still_restores_short_main` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_boot_main_guard.BootMainGuardTest.test_usb_read_path_does_not_write_main_ok` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_all_ff_boot_fails` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_all_ff_detects_old_boot_corruption` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_copy_script_restores_bad_boot` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_good_board_matches_repo` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_missing_main_fails` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_files.CheckBoardFilesTest.test_truncated_main_fails` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_expected_limits_are_40_and_99` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_main_loop_running_needs_set_and_sensor_lines` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_parse_limit_reads_min_and_max` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_parse_set_temp_reads_saved_value` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_limits.CheckBoardLimitsTest.test_read_board_limits_from_a_fake_folder` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_board_volume_helper_names_both_drive_names` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_format_report_names_used_and_free_bytes` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_measure_space_reports_used_and_free_bytes` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_read_board_log_fails_when_missing` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_read_board_log_reads_log_txt` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_read_board_log_unpacks_a_compressed_log` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_check_board_space.CheckBoardSpaceTest.test_space_script_can_read_serial_when_drive_is_missing` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_config.ConfigTest.test_config_does_not_use_one_shared_range` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_config.ConfigTest.test_kept_recovered_values` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_config.ConfigTest.test_log_file_is_small_and_slow` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_config.ConfigTest.test_open_and_close_travel_times_are_105` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_config.ConfigTest.test_save_file_is_set_temp_txt` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_boot_needs_restore_for_missing_ff_and_wrong_bytes` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_can_replace_counts_the_current_file` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_copy_keeps_an_existing_log` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_copy_list_is_only_controller_modules` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_copy_restores_main_from_main_ok` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_copy_script_source_names_clean_storage_rules` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_copy_writes_only_needed_files_and_removes_unused` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_copy_script.CopyScriptTest.test_keep_list_holds_boot_and_set_temp` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_close_end_drive_does_not_block_with_a_sleep_loop` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_full_to_zero_starts_close_with_both_relays_on` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_main_loop_reads_temperature_before_positioning` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_from_full_open_closes_with_timed_step` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_middle_target_stops_endless_close_then_opens_with_timed_step` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_keeps_both_relays_off_across_calls` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_full_opens_then_holds_with_both_relays_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_close_relays_on_across_calls` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_target_zero_keeps_closing_without_sleep` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetEndDriveTest.test_zero_to_full_stops_close_then_opens_then_holds_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_after_step_both_relays_off_to_hold` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_close_turns_both_relays_on` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_faucet_source_names_close_open_and_hold_relay_states` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_full_open_uses_open_relays_then_both_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_seconds_is_at_least_a_few_seconds` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_hold_waits_a_few_seconds_before_next_move` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetRelayHoldTest.test_open_turns_one_relay_on_and_one_relay_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_close_move_uses_close_travel_time` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_faucet_source_uses_two_travel_names` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_main_source_uses_open_travel_time` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_middle_open_still_uses_timed_step` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_negative_target_clamps_to_zero` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_open_move_uses_open_travel_time_limit` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_relay_states_follow_close_open_and_hold` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_faucet.FaucetTravelTest.test_start_close_uses_close_travel_time` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_main_cut_cause.MainCutCauseTest.test_5120_is_ten_flash_blocks` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_main_cut_cause.MainCutCauseTest.test_truncated_backup_is_prefix_of_full_file` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_100_00_c` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_all_temperature_bits_are_1023_75_c` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_d0_is_not_the_open_bit` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_bytes_25_00_c` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_datasheet_word_25_00_c` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_decode_does_not_use_old_factor_fix` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_one_count_is_0_25_c` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_open_bit_is_a_fault` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_open_fault_on_25_c_word` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.Max6675DecodeTest.test_zero_word_is_0_c` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_max6675.RecoveredTempSensUntouchedTest.test_recovered_temp_sens_is_unchanged` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_main_uses_mode_switch_hold` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_keeps_latest_stable_mode_2` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_mixed_samples_keep_latest_mode` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_middle_with_no_latest_mode_uses_mode_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_no_latest_mode_starts_at_mode_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_0_is_mode_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_mode_switch.ModeSwitchTest.test_stable_pin_1_becomes_mode_2` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_files_match_saved_hashes` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_recovered_untouched.RecoveredUntouchedTest.test_recovered_folder_has_no_tmp_set` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_relay.RelayTest.test_active_low_off_sets_pin_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_relay.RelayTest.test_active_low_on_sets_pin_0` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_relay.RelayTest.test_close_sets_both_active_low_pins_to_0` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_relay.RelayTest.test_hold_sets_both_active_low_pins_to_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_relay.RelayTest.test_is_on_reads_active_low_pin` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_relay.RelayTest.test_open_sets_one_active_low_pin_on_and_one_off` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_restore_serial.RestoreSerialTest.test_serial_restore_source_turns_usb_drive_off_then_on` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_restore_serial.RestoreSerialTest.test_serial_restore_writes_controller_files_and_boot` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_d0_is_not_the_open_bit` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_datasheet_word_25_00_c_reads_as_25` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_display_updates_when_a_valid_sample_is_ready` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_reads_again_when_no_thread_is_running` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_get_temp_shows_the_decoded_value` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_open_read_stores_fault_data` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_live_read_uses_max6675_decode` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_new_reads_replace_a_frozen_sample_window` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_old_factor_fix_is_not_applied` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_bit_is_fault_data` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_open_fault_on_25_c_word` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_once_waits_for_max6675_conversion` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_read_thread_marks_itself_stopped_when_it_exits` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_sample_interval_is_at_least_conversion_time` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_shown_temp_follows_the_latest_sample` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDecodeTest.test_stopped_read_thread_does_not_freeze_last_temp` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_both_sensor_displays_show_start_value` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_display_temp_source_does_not_blank_first` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_leaving_two_sensor_mode_shows_start_value_not_dashes` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_main_shows_both_sensor_displays_on_start` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensDisplayStartTest.test_sensor_display_refresh_does_not_blank_first` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensSourceTest.test_display_pins_stay_the_same` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_factor_fix` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_does_not_use_old_wrong_decode` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_restarts_a_stopped_read_thread` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_temp_sens.TempSensSourceTest.test_source_uses_max6675_decode` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_blank_clears_all_4_digits` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_does_not_blank_before_a_refresh` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_hi_writes_hi_without_blank_first` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_lo_writes_lo_without_blank_first` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tm1637.Tm1637ShowTest.test_show_set_temp_leaves_third_digit_off_and_mode_on_right` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tm1637.Tm1637ShowTest.test_working_tm1637_is_not_the_recovered_copy` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_above_99_blinks_hi_3_times_and_returns_to_99` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_below_40_blinks_lo_3_times_and_returns_to_40` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_hi_and_lo_blink_3_times_with_half_second_gap` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_minus_repeats_after_delay` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_hold_plus_repeats_after_delay` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_minus_lowers_set_temp_and_saves` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_plus_raises_set_temp_and_saves` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempButtonTest.test_set_temp_stays_between_40_and_99` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_hi_and_lo_keep_third_digit_off_and_mode_on_right` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_limit_shows_set_temp_then_blinks_then_returns` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_main_updates_green_display_mode_from_x1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_1_shows_1_on_the_rightmost_digit` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_mode_2_shows_2_on_the_rightmost_digit` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_stays_on_when_mode_does_not_change` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempDisplayTest.test_set_temp_uses_two_digits_third_off_mode_on_right` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_empty_file_starts_at_75_and_blinks_3_times` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_missing_file_starts_at_75_and_blinks_3_times` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_reload_from_file_changes_set_temp_without_blink` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_40_is_kept` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_above_99_blinks_hi_and_returns_to_99` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_below_40_blinks_lo_and_returns_to_40` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempFileTest.test_saved_value_is_read_on_start` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_tmp_set.SetTempPinTest.test_plus_minus_and_display_3_pins` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_99_is_full_open` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_above_set_temp_is_full_open` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_at_or_below_40_is_closed` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_between_40_and_99_opens_in_proportion_when_set_temp_is_99` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_between_lower_limit_and_set_temp_opens_in_proportion` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_clamp_keeps_target_between_0_and_full_travel` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_lower_limit_closes_even_if_set_temp_is_high` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_mode_1_uses_sensor_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_room_temp_25_does_not_make_negative_target` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_set_temp_changes_the_valve_target` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_ignores_high_sensor_1_jump` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_closed_opens_when_sensor_2_reaches_set_temp` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
| `test_valve_rule.ValveRuleTest.test_two_sensor_open_valve_uses_sensor_1` | `abdb1c7b871dc6e405c413d99a8402e5ec7ccf1c` | pass |
