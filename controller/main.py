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
from time import time as wall_time
from temp_sens import SENSOR
from temp_sens import DISPLAY
from tmp_set import TMPSET
from config import config
from machine import Pin
from faucet import FAU
from valve_rule import target_position
from mode_switch import ModeSwitch
from log import BoardLog
from log import flash_path

# Bench test only. Missing file means use the real sensors.
SIM_TEMP_FILE = 'sim_temp.txt'


def main_file_is_complete(path=None):
    # A cut main.py often ends before main.run(). Check the start of this file
    # so a short file can still stop before it runs a half controller.
    if path is None:
        path = flash_path('main.py')
    try:
        handle = open(path, 'r')
    except OSError:
        return False
    try:
        text = handle.read()
    finally:
        handle.close()
    return text.rstrip().endswith('# MAIN_FILE_END')


def read_sim_temp(path=None):
    # Return a fake temperature, or None to keep the real sensors.
    steps = read_bench_steps(path)
    if not steps:
        return None
    return steps[0][0]


def read_bench_steps(path=None):
    # sim_temp.txt lines: fake_temp set_temp
    # Missing file means use the real sensors.
    if path is None:
        path = SIM_TEMP_FILE
    try:
        handle = open(path, 'r')
    except OSError:
        return None
    try:
        text = handle.read()
    finally:
        handle.close()
    steps = []
    for line in text.splitlines():
        parts = line.split()
        if not parts:
            continue
        try:
            sim_temp = int(parts[0])
        except ValueError:
            continue
        set_temp = None
        if len(parts) > 1:
            try:
                set_temp = int(parts[1])
            except ValueError:
                set_temp = None
        steps.append((sim_temp, set_temp))
    if not steps:
        return None
    return steps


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
        # Bench sequence stays on the board. Do not rewrite the file while running.
        self.bench_steps = read_bench_steps()
        self.bench_index = 0
        self.bench_close_loops = 0
        # True after this step has started a drive or a hold.
        self.bench_step_started = False
        self.bench_step_started_at = None
        # Small local log. Writes log.txt only on change, boot, or interval.
        self.log = BoardLog()

    def _bench_step(self):
        if not self.bench_steps:
            return None
        if self.bench_index >= len(self.bench_steps):
            return self.bench_steps[-1]
        return self.bench_steps[self.bench_index]

    def _advance_bench(self, target):
        # Close stays a few loops, then the next fake read and set point.
        # A middle or full move waits until both relays are off and the hold ends.
        if not self.bench_steps:
            return
        if self.bench_index >= len(self.bench_steps) - 1:
            return
        now = wall_time()
        if self.bench_step_started_at is None:
            self.bench_step_started_at = now
        elapsed = now - self.bench_step_started_at
        print('BENCH: {}'.format(self.bench_index))
        if target == 0:
            # Close stays a few seconds, then the next fake read.
            if elapsed >= 5:
                self.bench_index += 1
                self.bench_step_started_at = None
            return
        # Middle or full: wait for the step and the 3 s hold, then go idle.
        if elapsed >= 60 and self.fau.end_drive is None and not self.fau._is_holding():
            self.bench_index += 1
            self.bench_step_started_at = None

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
        # File sizes matter after a power cycle. A later file check can compare them.
        self.log.write_file_sizes()
        while True:
            try:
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
                bench = self._bench_step()
                if bench is not None:
                    current_tmp_1 = bench[0]
                    current_tmp_2 = bench[0]
                    print('SIM: {}'.format(bench[0]))
                    if bench[1] is not None:
                        self.tmp_set.control.set_temp = bench[1]
                        self.tmp_set.control.show_temp()
                if mode:
                    self.sens2_initialized = True
                elif self.sens2_initialized:
                    print('leave mode 2, keep sensor 2 display value')
                    self.sens2_initialized = False
                print('')

                usr_tmp = self.tmp_set.get_temp()
                # get_temp can reload set_temp.txt. The bench sequence set point must win.
                if bench is not None and bench[1] is not None:
                    usr_tmp = bench[1]
                    self.tmp_set.control.set_temp = usr_tmp
                    self.tmp_set.control.show_temp()
                print('SET: {}'.format(usr_tmp))
                new_position = self.calc(
                    usr_tmp,
                    current_tmp_1,
                    current_tmp_2,
                    two_sensor_mode=bool(mode),
                )
                print('[MAIN]:NEW=>{}'.format(new_position))
                self.fau.positioning(new_position)
                relay_1_on, relay_2_on = self.fau.relay_states()
                self.log.maybe_write(
                    usr_tmp,
                    current_tmp_1,
                    current_tmp_2,
                    new_position,
                    relay_1_on,
                    relay_2_on,
                )
                self._advance_bench(new_position)
            except KeyboardInterrupt:
                raise
            except Exception as err:
                print('MAIN: error {}'.format(err))
                self.log.write_error(err)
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
    if not main_file_is_complete():
        print('MAIN: file cut')
    else:
        main = Main()
        main.run()
# MAIN_FILE_END
