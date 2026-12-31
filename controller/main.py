# Working controller main loop.
# Recovered copy stays in recovered-pyboard/main.py.
# Valve travel uses open_travel_time and close_travel_time.
# Target 0 keeps both relays on. Target full travel holds with both relays off.
# Middle positions use timed steps, then both relays off to hold.
# After a middle hold, wait a few seconds before the next position change.
# The timed valve rule uses the set temperature and the lower limit.
# Temperature reads stay in this loop.
# The timed valve rule is in valve_rule.py.
# On start, both sensor displays show their start value.
# Mode 1 still shows sensor 2. Leaving mode 2 does not leave ----.
# Green set-temp display: two digits, third digit off, mode on the right.
# Mode switch is 3-state: 1, middle, 2. Middle keeps the latest stable mode.
# Normal path: real sensors. If sim_temp.txt is on the board, the valve
# uses that fake temperature so a bench test can drive the relays.

from time import sleep
from temp_sens import SENSOR
from temp_sens import DISPLAY
from tmp_set import TMPSET
from config import config
from machine import Pin
from faucet import FAU
from valve_rule import target_position
from mode_switch import ModeSwitch

# Bench test only. Missing file means use the real sensors.
SIM_TEMP_FILE = 'sim_temp.txt'


def read_sim_temp(path=None):
    # Return a fake temperature, or None to keep the real sensors.
    if path is None:
        path = SIM_TEMP_FILE
    try:
        handle = open(path, 'r')
    except OSError:
        return None
    try:
        text = handle.read().strip()
    finally:
        handle.close()
    if text == '':
        return None
    try:
        return int(text)
    except ValueError:
        return None


class Main():

    MAX_TMP_DIFF = config.main.max_tmp_diff
    SSR_MAX_VAL = config.main.ssr_max_val
    MODE = Pin(Pin.board.X1, Pin.IN)

    def __init__(self):

        # self.temp_sensor_1: the upper sensor
        # self.temp_sensor_2: the lower sensor
        self.temp_sensor_1 = SENSOR(1, cs=Pin(Pin.board.X5, Pin.OUT))
        self.temp_sensor_2 = SENSOR(2, cs=Pin(Pin.board.Y5, Pin.OUT))
        # On start, both sensor displays show their start value.
        DISPLAY.show_start_values()
        self.temp_sensor_1.get_temp()
        self.temp_sensor_2.get_temp()
        self.fau = FAU()
        self.tmp_set = TMPSET()
        # 3-state switch on X1. No latest mode yet: start in mode 1.
        self.mode_switch = ModeSwitch()
        self._apply_mode(self._read_mode())

        self.sens2_initialized = False

    def _read_mode(self):
        # Sample a few times. Mixed samples mean the middle position.
        samples = []
        count = 0
        while count < 3:
            samples.append(Main.MODE.value())
            count += 1
        return self.mode_switch.update_samples(samples)

    def _apply_mode(self, active_sensors):
        DISPLAY.ACTIVE_SENSORS = active_sensors
        # Rightmost green digit: 1 for one sensor, 2 for two sensors.
        self.tmp_set.set_mode(DISPLAY.ACTIVE_SENSORS)

    def run(self):
        while True:

            active_sensors = self._read_mode()
            self._apply_mode(active_sensors)
            # mode 0 means one sensor. mode 1 means two sensors.
            mode = 1 if active_sensors == 2 else 0
            print('MODE: {} => Active sensors: {}'.format(mode, DISPLAY.ACTIVE_SENSORS))

            current_tmp_1 = self.temp_sensor_1.get_temp()
            print('MAIN: SENSE 1: {}'.format(current_tmp_1))
            # Always show sensor 2, so both sensor displays keep a start or current value.
            current_tmp_2 = self.temp_sensor_2.get_temp()
            print('MAIN: SENSE 2: {}'.format(current_tmp_2))
            # Real sensors stay the normal path. A bench test can force a fake read.
            sim_temp = read_sim_temp()
            if sim_temp is not None:
                current_tmp_1 = sim_temp
                current_tmp_2 = sim_temp
                print('SIM: {}'.format(sim_temp))
            if mode:
                self.sens2_initialized = True
            elif self.sens2_initialized:
                print('leave mode 2, keep sensor 2 display value')
                self.sens2_initialized = False
            print('')

            usr_tmp = self.tmp_set.get_temp()
            print('SET: {}'.format(usr_tmp))
            new_position = self.calc(
                usr_tmp,
                current_tmp_1,
                current_tmp_2,
                two_sensor_mode=bool(mode),
            )
            print('[MAIN]:NEW=>{}'.format(new_position))
            self.fau.positioning(new_position)
            sleep(config.main.loop_delay)

    def calc(self, usr_tmp, current_tmp_1, current_tmp_2=None, two_sensor_mode=False):
        current_position = self.fau.get_current_position()
        sensor_2 = current_tmp_2 if two_sensor_mode else None
        return target_position(
            current_tmp_1,
            usr_tmp,
            sensor_2=sensor_2,
            current_position=current_position,
            two_sensor_mode=two_sensor_mode,
        )


# Do not start the loop when tests import this file.
if __name__ == '__main__':
    main = Main()
    main.run()
