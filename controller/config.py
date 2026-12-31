class Config(dict):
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

config.tmp_set['wrn_blk_times'] = 3
config.tmp_set['wrn_blk_delay'] = 0.5

config.tmp_set['set_temp_file'] = 'set_temp.txt'
config.tmp_set['sample_interval'] = 0.2

config.tmp_set['plus_pin'] = 'Y12'
config.tmp_set['minus_pin'] = 'Y11'

config.tmp_set['hold_delay'] = 0.6
config.tmp_set['hold_repeat'] = 0.2

config.tmp_set['display_clk'] = 'Y3'
config.tmp_set['display_dio'] = 'Y4'

config['temp_sens'] = Config()
config.temp_sens['fault_data'] = -254

config.temp_sens['len_array'] = 30

config.temp_sens['sample_interval'] = 0.25
config.temp_sens['fault_data_str'] = '----'

config['calc'] = Config()
config.calc['upper_temp_delta'] = 5
config.calc['lower_temp_delta'] = 0

config['fau'] = Config()

config.fau['open_travel_time'] = 105
config.fau['close_travel_time'] = 105
config.fau['lower_position'] = 1

config.fau['hold_seconds'] = 3

config['log'] = Config()

config.log['file'] = 'log.txt'
config.log['flash_dir'] = '/flash'

config.log['max_bytes'] = 4096

config.log['reserve_bytes'] = 4096

config.log['interval_s'] = 60
