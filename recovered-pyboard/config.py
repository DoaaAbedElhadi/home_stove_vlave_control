
class Config(dict):
	"""A configuration dict that adds the configuration as a memers."""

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
config.tmp_set['max_wrn'] = 255
config.tmp_set['min_wrn'] = -254
config.tmp_set['wrn_blk_times'] = 3
config.tmp_set['wrn_blk_delay'] = config.main.loop_delay / config.tmp_set.wrn_blk_times
config.tmp_set['last_tmp_file'] = 'last_tmp.txt'
config.tmp_set['sample_interval'] = 0.2

config['temp_sens'] = Config()
config.temp_sens['fault_data'] = -254
config.temp_sens['len_array'] = 30
config.temp_sens['sample_interval'] = config.main.loop_delay / config.temp_sens.len_array
config.temp_sens['fault_data_str'] = '----'

config['calc'] = Config()
config.calc['upper_temp_delta'] = 5
config.calc['lower_temp_delta'] = 0

config['fau'] = Config()
config.fau['range'] = 1 * 60 + 45
config.fau['lower_position'] = 1
