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

SIM_TEMP_FILE = 'sim_temp.txt'

def main_file_is_complete(path=None):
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
    steps = read_bench_steps(path)
    if not steps:
        return None
    return steps[0][0]

def read_bench_steps(path=None):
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
        self.temp_sensor_1 = SENSOR(1, cs=Pin(Pin.board.X5, Pin.OUT))
        self.temp_sensor_2 = SENSOR(2, cs=Pin(Pin.board.Y5, Pin.OUT))

        DISPLAY.show_start_values()
        self.temp_sensor_1.get_temp()
        self.temp_sensor_2.get_temp()
        self.fau = FAU()
        self.tmp_set = TMPSET()

        self.mode_switch = ModeSwitch()
        self._apply_mode(self._read_mode())

        self.sens2_initialized = False

        self.bench_steps = read_bench_steps()
        self.bench_index = 0
        self.bench_close_loops = 0

        self.bench_step_started = False
        self.bench_step_started_at = None

        self.log = BoardLog()

    def _bench_step(self):
        if not self.bench_steps:
            return None
        if self.bench_index >= len(self.bench_steps):
            return self.bench_steps[-1]
        return self.bench_steps[self.bench_index]

    def _advance_bench(self, target):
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
            if elapsed >= 5:
                self.bench_index += 1
                self.bench_step_started_at = None
            return

        if elapsed >= 60 and self.fau.end_drive is None and not self.fau._is_holding():
            self.bench_index += 1
            self.bench_step_started_at = None

    def _read_mode(self):
        samples = []
        count = 0
        while count < 3:
            samples.append(Main.MODE.value())
            count += 1
        return self.mode_switch.update_samples(samples)

    def _apply_mode(self, active_sensors):
        DISPLAY.ACTIVE_SENSORS = active_sensors

        self.tmp_set.set_mode(DISPLAY.ACTIVE_SENSORS)

    def run(self):
        self.log.write_file_sizes()
        while True:
            try:
                active_sensors = self._read_mode()
                self._apply_mode(active_sensors)

                mode = 1 if active_sensors == 2 else 0
                print('MODE: {} => Active sensors: {}'.format(mode, DISPLAY.ACTIVE_SENSORS))

                current_tmp_1 = self.temp_sensor_1.get_temp()
                print('MAIN: SENSE 1: {}'.format(current_tmp_1))

                current_tmp_2 = self.temp_sensor_2.get_temp()
                print('MAIN: SENSE 2: {}'.format(current_tmp_2))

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

if __name__ == '__main__':
    if not main_file_is_complete():
        print('MAIN: file cut')
    else:
        main = Main()
        main.run()
# MAIN_FILE_END
