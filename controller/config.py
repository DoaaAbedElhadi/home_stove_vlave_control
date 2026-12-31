# Working controller config.
# Recovered values stay, unless a later rule conflicts.
# Recovered copy stays in recovered-pyboard/config.py. Do not edit that copy.

class Config(dict):
    """A configuration dict that also sets each key as an attribute."""

    def __setitem__(self, key, val):
        super().__setitem__(key, val)
        setattr(self, key, val)


config = Config()

config['main'] = Config()
config.main['loop_delay'] = 1
config.main['ssr_max_val'] = 4095
config.main['max_tmp_diff'] = 5

config['tmp_set'] = Config()
config.tmp_set['max'] = 99
config.tmp_set['min'] = 40
config.tmp_set['default'] = 75
# Old warning limits 255 and -254 conflict with set temp 40 to 99.
# Set temp now uses min and max. Keep the blink count from recovered config.
# HI and LO blink 3 times. 0.5 seconds is the gap between each blink.
config.tmp_set['wrn_blk_times'] = 3
config.tmp_set['wrn_blk_delay'] = 0.5
# Doaa named the save file set_temp.txt. Old last_tmp.txt is not used.
config.tmp_set['set_temp_file'] = 'set_temp.txt'
config.tmp_set['sample_interval'] = 0.2
# Live button test: plus and minus were swapped on the first pin names.
# Working pins after that test: plus Y12 and 5V, minus Y11 and 5V.
# A press connects the pin to 5V, so the pin reads high.
config.tmp_set['plus_pin'] = 'Y12'
config.tmp_set['minus_pin'] = 'Y11'
# Hold a button to keep changing the set temperature.
# These two times are code choices for the hold. They are not a measured test.
config.tmp_set['hold_delay'] = 0.6
config.tmp_set['hold_repeat'] = 0.2
# Display 3 shows the set temperature. Clock Y3, data Y4.
# Two digits for 40 to 99. Third digit off. Rightmost digit is the mode.
config.tmp_set['display_clk'] = 'Y3'
config.tmp_set['display_dio'] = 'Y4'

config['temp_sens'] = Config()
config.temp_sens['fault_data'] = -254
# History length for the serial print. The display uses the latest sample.
config.temp_sens['len_array'] = 30
# MAX6675 conversion takes up to 220 ms. 250 ms leaves a margin.
# The old value was loop_delay / len_array = 1/30 s. That was too fast:
# CS went low again before the chip finished a new conversion, so
# every read returned the same word.
# 0.25 s is the wait after each read. Do not go back to 1/30 s.
config.temp_sens['sample_interval'] = 0.25
config.temp_sens['fault_data_str'] = '----'

config['calc'] = Config()
config.calc['upper_temp_delta'] = 5
config.calc['lower_temp_delta'] = 0

config['fau'] = Config()
# Doaa said 105 was her real measurement.
# Open and close each have their own time. Do not use one shared range.
config.fau['open_travel_time'] = 105
config.fau['close_travel_time'] = 105
config.fau['lower_position'] = 1
# After a timed middle move, both relays turn off to hold the valve.
# Wait this many seconds before the next position change.
# 3 seconds is a few seconds. It is not a measured valve time.
config.fau['hold_seconds'] = 3

config['log'] = Config()
# Offline debug log. Live runs write this file on pyboard flash only.
# The live log is not stored on the iMac.
# Production may use USB only as a power supply. Write the log then.
config.log['file'] = 'log.txt'
config.log['flash_dir'] = '/flash'
# Cap so the small flash does not fill. 4096 bytes is 8 FAT clusters.
config.log['max_bytes'] = 4096
# Keep this many free bytes. A full flash can cut files short.
# After main.ok, free space is about 8192. Reserve 4096 so the log can still write.
config.log['reserve_bytes'] = 4096
# Slow interval. Do not write every 1 s loop.
config.log['interval_s'] = 60
