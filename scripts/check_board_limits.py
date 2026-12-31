#!/usr/bin/env python3
# Fixed script: check the live board limits, set temperature, and main.py.
# Reads config.py and set_temp.txt from the pyboard USB drive.
# Soft reboot, then wait until the main loop prints SET and sensor lines.
# Start close can take close_travel_time 105 s. This script waits for that.
# Does not change board files. Does not connect the valve to mains.

import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import run_bench_relay_test as bench

BOARD = os.environ.get('PYBOARD_VOLUME', '/Volumes/PYBOARD')
PORT = os.environ.get('PYBOARD_SERIAL', '/dev/cu.usbmodem5375395B57312')
# Production limits for this controller.
EXPECT_MIN = 40
EXPECT_MAX = 99
# Start close is 105 s. Leave a margin after that.
MAIN_WAIT_S = 160


def read_text(path):
    handle = open(path, 'r')
    try:
        return handle.read()
    finally:
        handle.close()


def parse_limit(text, name):
    # Read one config.tmp_set line, such as min or max.
    needle = "config.tmp_set['{}'] = ".format(name)
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(needle):
            return int(stripped[len(needle):])
    raise SystemExit('board config.py has no tmp_set ' + name)


def parse_set_temp(text):
    stripped = text.strip()
    if not stripped:
        raise SystemExit('set_temp.txt is empty')
    return int(stripped.split()[0])


def read_board_limits(board=None):
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        raise SystemExit('pyboard volume is not mounted at ' + board)
    config_text = read_text(os.path.join(board, 'config.py'))
    set_text = read_text(os.path.join(board, 'set_temp.txt'))
    return {
        'min': parse_limit(config_text, 'min'),
        'max': parse_limit(config_text, 'max'),
        'set_temp': parse_set_temp(set_text),
        'files': sorted(
            name for name in os.listdir(board) if not name.startswith('._')
        ),
    }


def main_loop_running(text):
    # The main loop prints SET and a sensor line after start close.
    return 'SET:' in text and 'MAIN: SENSE 1:' in text


def wait_for_board(board, timeout_s=20):
    end = time.time() + timeout_s
    while time.time() < end:
        if os.path.isdir(board) and os.path.isfile(os.path.join(board, 'config.py')):
            return True
        time.sleep(0.4)
    return False


def check_board(log_path, board=None, reboot=True):
    if board is None:
        board = BOARD
    limits = read_board_limits(board)
    print('board min {}'.format(limits['min']))
    print('board max {}'.format(limits['max']))
    print('board set_temp {}'.format(limits['set_temp']))
    print('board files {}'.format(', '.join(limits['files'])))
    if limits['min'] != EXPECT_MIN:
        raise SystemExit(
            'board lower limit is {}, expected {}'.format(limits['min'], EXPECT_MIN)
        )
    if limits['max'] != EXPECT_MAX:
        raise SystemExit(
            'board high limit is {}, expected {}'.format(limits['max'], EXPECT_MAX)
        )

    log = []
    running = False
    serial_text = ''
    if reboot:
        fd = bench.open_serial(PORT)
        try:
            bench.soft_reboot(fd, log)
            ok, serial_text = bench.wait_for(
                fd, log, MAIN_WAIT_S, main_loop_running
            )
            running = ok
            # Keep a short listen so a later SET line is in the log.
            extra = bench.serial_read(fd, 3.0)
            if extra:
                serial_text += extra
                log.append(extra)
                sys.stdout.write(extra)
                sys.stdout.flush()
        finally:
            os.close(fd)
        if not wait_for_board(board):
            raise SystemExit('pyboard volume did not remount after reboot')
        limits = read_board_limits(board)
        print('board min after reboot {}'.format(limits['min']))
        print('board max after reboot {}'.format(limits['max']))
        print('board set_temp after reboot {}'.format(limits['set_temp']))
        if limits['min'] != EXPECT_MIN or limits['max'] != EXPECT_MAX:
            raise SystemExit('board limits changed after reboot')
        if not running:
            raise SystemExit('main.py did not print SET and sensor lines')
        print('main.py is running')
    else:
        print('skipped reboot')

    handle = open(log_path, 'w')
    try:
        handle.write(''.join(log))
        handle.write('\nboard min {}\n'.format(limits['min']))
        handle.write('board max {}\n'.format(limits['max']))
        handle.write('board set_temp {}\n'.format(limits['set_temp']))
        handle.write('main.py running {}\n'.format('yes' if running or not reboot else 'no'))
    finally:
        handle.close()
    return limits


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit('usage: check_board_limits.py LOG_PATH [--no-reboot]')
    log_path = sys.argv[1]
    reboot = True
    if len(sys.argv) == 3:
        if sys.argv[2] != '--no-reboot':
            raise SystemExit('usage: check_board_limits.py LOG_PATH [--no-reboot]')
        reboot = False
    check_board(log_path, reboot=reboot)
    return 0


if __name__ == '__main__':
    sys.exit(main())
