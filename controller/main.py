# Working controller main loop.
# Recovered copy stays in recovered-pyboard/main.py.
# Valve travel uses open_travel_time, not one shared range.
# The new timed valve rule is a later step. This file keeps the recovered loop.

from time import sleep
from temp_sens import SENSOR
from temp_sens import DISPLAY
from tmp_set import TMPSET
from config import config
from machine import Pin
from faucet import FAU


class Main():

    MAX_TMP_DIFF = config.main.max_tmp_diff
    SSR_MAX_VAL = config.main.ssr_max_val
    MODE = Pin(Pin.board.X1, Pin.IN)

    def __init__(self):

        # self.temp_sensor_1: the upper sensor
        # self.temp_sensor_2: the lower sensor
        self.temp_sensor_1 = SENSOR(1, cs=Pin(Pin.board.X5, Pin.OUT))
        self.temp_sensor_2 = SENSOR(2, cs=Pin(Pin.board.Y5, Pin.OUT))
        self.fau = FAU()
        self.tmp_set = TMPSET()

        self.sens2_initialized = False

    def run(self):
        while True:

            mode = Main.MODE.value()
            DISPLAY.ACTIVE_SENSORS = mode + 1
            print('MODE: {} => Active sensors: {}'.format(mode, DISPLAY.ACTIVE_SENSORS))

            current_tmp_1 = self.temp_sensor_1.get_temp()
            print('MAIN: SENSE 1: {}'.format(current_tmp_1))
            current_tmp_2 = None
            if mode:
                current_tmp_2 = self.temp_sensor_2.get_temp()
                print('MAIN: SENSE 2: {}'.format(current_tmp_2))
                self.sens2_initialized = True
            else:
                if self.sens2_initialized:
                    print('reset disp 2')
                    DISPLAY.reset_display(2)
            print('')

            usr_tmp = self.tmp_set.get_temp()
            new_position = self.calc(usr_tmp, current_tmp_1, current_tmp_2)
            print('[MAIN]:NEW=>{}'.format(new_position))
            self.fau.positioning(new_position)
            sleep(config.main.loop_delay)

    def calc(self, usr_tmp, current_tmp_1, current_tmp_2=None):
        new_position = 0
        if current_tmp_2:
            if current_tmp_1 >= config.tmp_set.max and current_tmp_2 <= config.tmp_set.min:
                new_position = self.fau.set_lowr_position(update=True, inc=True, dec=False)
            if current_tmp_1 < config.tmp_set.max or current_tmp_2 > config.tmp_set.min:
                new_position = self.fau.set_lowr_position(update=True, inc=False, dec=True)

        self.temp_range = config.tmp_set.max - config.tmp_set.min  # 99 - 55 = 44
        self.fau_range = config.fau.open_travel_time - new_position
        self.position_step = self.fau_range / self.temp_range

        if current_tmp_1 < (usr_tmp - config.calc.lower_temp_delta):
            current_position = self.fau.get_current_position()
            new_position = current_position - self.position_step * (usr_tmp - current_tmp_1)

        if current_tmp_1 > (usr_tmp + config.calc.upper_temp_delta):
            current_position = self.fau.get_current_position()
            new_position = current_position + self.position_step * (current_tmp_1 - usr_tmp)

        return new_position


# Do not start the loop when tests import this file.
if __name__ == '__main__':
    main = Main()
    main.run()
