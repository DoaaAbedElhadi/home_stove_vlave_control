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
config.tmp_set['min'] = 55
config.tmp_set['default'] = 75
# Old warning limits 255 and -254 conflict with set temp 55 to 99.
# Set temp now uses min and max. Keep the blink count from recovered config.
config.tmp_set['wrn_blk_times'] = 3
config.tmp_set['wrn_blk_delay'] = config.main.loop_delay / config.tmp_set.wrn_blk_times
# Doaa named the save file set_temp.txt. Old last_tmp.txt is not used.
config.tmp_set['set_temp_file'] = 'set_temp.txt'
config.tmp_set['sample_interval'] = 0.2
# Plus button: Y11 and 5V. Minus button: Y12 and 5V.
# A press connects the pin to 5V, so the pin reads high.
config.tmp_set['plus_pin'] = 'Y11'
config.tmp_set['minus_pin'] = 'Y12'
# Display 3 shows the set temperature. Clock Y3, data Y4.
config.tmp_set['display_clk'] = 'Y3'
config.tmp_set['display_dio'] = 'Y4'

config['temp_sens'] = Config()
config.temp_sens['fault_data'] = -254
config.temp_sens['len_array'] = 30
config.temp_sens['sample_interval'] = config.main.loop_delay / config.temp_sens.len_array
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
