#!/usr/bin/env python3
# Fixed bench test for the valve relays.
# For this test only: lower limit 10, high limit 40.
# Fake sensor reads come from sim_temp.txt. Real sensors stay the normal path.
# The script changes the set point, watches serial relay lines, then
# restores the production limits 55 and 99 and removes the fake file.
# Copy uses scripts/copy_controller_to_pyboard.py.
# Does not connect the valve to mains.

import os
import sys
import termios
import time
import select

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import copy_controller_to_pyboard as copy_script

BOARD = os.environ.get('PYBOARD_VOLUME', '/Volumes/PYBOARD')
PORT = os.environ.get('PYBOARD_SERIAL', '/dev/cu.usbmodem5375395B57312')
# Bench limits for this test only. Production stays 55 and 99.
BENCH_MIN = 10
BENCH_MAX = 40
# Fake reads and set points that cover the relay cases.
# The board reads this sequence from sim_temp.txt. Do not rewrite it while main.py runs.
# sim 8 <= 10: close, both relays on.
# sim 25, set 40: middle open, then both off.
# sim 25, set 25: full open, then both off. Set point change.
# sim 25, set 40: middle close, then both off. Set point change.
# sim 8: close again, both relays on.
CASES = [
    {'name': 'close', 'sim': 8, 'set': 40, 'expect': 'close'},
    {'name': 'middle_open', 'sim': 25, 'set': 40, 'expect': 'middle'},
    {'name': 'full_open', 'sim': 25, 'set': 25, 'expect': 'full'},
    {'name': 'middle_close', 'sim': 25, 'set': 40, 'expect': 'middle'},
    {'name': 'close_again', 'sim': 8, 'set': 40, 'expect': 'close'},
]


def sequence_text():
    lines = []
    for case in CASES:
        lines.append('{} {}'.format(case['sim'], case['set']))
    return '\n'.join(lines) + '\n'
# X12 is relay 1, Pin.cpu.C5. X11 is relay 2, Pin.cpu.C4. Both active-low.
PIN_X12 = 'C5'
PIN_X11 = 'C4'


def write_text(path, text):
    handle = open(path, 'w')
    try:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    finally:
        handle.close()
    # macOS can add a 4 KB sidecar next to a USB write.
    folder = os.path.dirname(path)
    name = os.path.basename(path)
    sidecar = os.path.join(folder, '._' + name)
    if os.path.exists(sidecar):
        os.remove(sidecar)


def remove_sidecars(board):
    if not os.path.isdir(board):
        return
    for name in os.listdir(board):
        if name.startswith('._'):
            try:
                os.remove(os.path.join(board, name))
            except OSError:
                pass


def read_text(path):
    handle = open(path, 'r')
    try:
        return handle.read()
    finally:
        handle.close()


def patch_bench_limits(config_path):
    # Change only the set-temp limits on the board copy.
    text = read_text(config_path)
    text = text.replace("config.tmp_set['max'] = 99", "config.tmp_set['max'] = 40")
    text = text.replace("config.tmp_set['min'] = 55", "config.tmp_set['min'] = 10")
    text = text.replace("config.tmp_set['default'] = 75", "config.tmp_set['default'] = 25")
    if "config.tmp_set['min'] = 10" not in text:
        raise SystemExit('bench min 10 was not written')
    if "config.tmp_set['max'] = 40" not in text:
        raise SystemExit('bench max 40 was not written')
    write_text(config_path, text)


def open_serial(port=None):
    if port is None:
        port = PORT
    fd = os.open(port, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
    attrs = termios.tcgetattr(fd)
    attrs[4] = termios.B115200
    attrs[5] = termios.B115200
    termios.tcsetattr(fd, termios.TCSANOW, attrs)
    return fd


def serial_write(fd, data):
    os.write(fd, data)


def serial_read(fd, wait_s):
    end = time.time() + wait_s
    buf = b''
    while time.time() < end:
        ready, _, _ = select.select([fd], [], [], 0.2)
        if not ready:
            continue
        try:
            chunk = os.read(fd, 4096)
        except BlockingIOError:
            chunk = b''
        if chunk:
            buf += chunk
    return buf.decode('utf-8', 'replace')


def soft_reboot(fd, log=None):
    # Running main.py often needs several Ctrl-C presses to reach the REPL.
    if log is None:
        log = []
    serial_read(fd, 0.4)
    reached_repl = False
    tries = 0
    while tries < 12 and not reached_repl:
        serial_write(fd, b'\x03')
        time.sleep(0.35)
        chunk = serial_read(fd, 0.4)
        if chunk:
            log.append(chunk)
            sys.stdout.write(chunk)
            sys.stdout.flush()
        if '>>>' in chunk:
            reached_repl = True
        tries += 1
    if not reached_repl:
        raise SystemExit('could not reach the pyboard REPL')
    serial_write(fd, b'\x04')
    wait_for(fd, log, 15, lambda t: 'soft reboot' in t or 'Init display' in t)


def pin_events(text):
    events = []
    for line in text.splitlines():
        if 'activate, set to 0' in line or 'deactivate, set to 1' in line:
            events.append(line)
    return events


def saw_close(text):
    # Close: both relays on. Active-low pins set to 0.
    return (
        PIN_X12 in text and 'activate, set to 0' in text
        and PIN_X11 in text
        and text.count('activate, set to 0') >= 2
    )


def saw_open(text):
    # Open: X12 on, X11 off.
    return (
        PIN_X12 in text and 'activate, set to 0' in text
        and PIN_X11 in text and 'deactivate, set to 1' in text
    )


def saw_hold(text):
    # Hold: both relays off. Active-low pins set to 1.
    return text.count('deactivate, set to 1') >= 2


def wait_for(fd, log, timeout_s, check):
    end = time.time() + timeout_s
    chunk_all = ''
    while time.time() < end:
        chunk = serial_read(fd, 1.0)
        if chunk:
            chunk_all += chunk
            log.append(chunk)
            sys.stdout.write(chunk)
            sys.stdout.flush()
        if check(chunk_all):
            return True, chunk_all
    return False, chunk_all


def write_sequence(board):
    # Write the full sequence once, before reboot.
    write_text(os.path.join(board, 'sim_temp.txt'), sequence_text())
    write_text(os.path.join(board, 'set_temp.txt'), '{}\n'.format(CASES[0]['set']))
    print('wrote bench sequence')
    print(sequence_text().rstrip())


def restore_production(backup_dir, board, saved_set_temp):
    copy_script.copy_to_board(backup_dir, board)
    sim_path = os.path.join(board, 'sim_temp.txt')
    if os.path.exists(sim_path):
        os.remove(sim_path)
    if saved_set_temp is not None:
        write_text(os.path.join(board, 'set_temp.txt'), saved_set_temp)
    remove_sidecars(board)
    leftover = [name for name in os.listdir(board) if name not in copy_script.KEEP]
    if leftover:
        raise SystemExit('unused files remain after restore: ' + ', '.join(sorted(leftover)))
    print('restored production limits 55 and 99')
    print('removed sim_temp.txt')


def saw_case(text, case):
    return (
        'SIM: {}'.format(case['sim']) in text
        and 'SET: {}'.format(case['set']) in text
    )


def run_cases(fd, log):
    results = []
    for case in CASES:
        print('CASE {} sim={} set={}'.format(case['name'], case['sim'], case['set']))
        ok_step, text_step = wait_for(fd, log, 150, lambda t, c=case: saw_case(t, c))
        if case['expect'] == 'close':
            ok_drive, text_drive = wait_for(fd, log, 20, saw_close)
            ok = ok_step and ok_drive
            text = text_step + text_drive
        elif case['expect'] == 'full':
            # Full open can take the remaining travel, then both relays off.
            ok_open, text_open = wait_for(fd, log, 120, saw_open)
            ok_hold, text_hold = wait_for(fd, log, 120, saw_hold)
            ok = ok_step and ok_open and ok_hold
            text = text_step + text_open + text_hold
        else:
            # Middle: open or close for the step, then both relays off.
            ok_drive, text_drive = wait_for(
                fd, log, 120, lambda t: saw_open(t) or saw_close(t)
            )
            # The step can take about 52 s. Wait long enough for both relays off.
            ok_hold, text_hold = wait_for(fd, log, 120, saw_hold)
            ok = ok_step and ok_drive and ok_hold
            text = text_step + text_drive + text_hold
        results.append({'name': case['name'], 'ok': ok, 'text': text})
        print('RESULT {} {}'.format(case['name'], 'pass' if ok else 'fail'))
        if not ok:
            break
    return results


def main():
    if len(sys.argv) != 3:
        raise SystemExit('usage: run_bench_relay_test.py BACKUP_DIR LOG_PATH')
    backup_dir = sys.argv[1]
    log_path = sys.argv[2]
    if not os.path.isdir(BOARD):
        raise SystemExit('pyboard volume is not mounted at ' + BOARD)

    saved_set_temp = None
    set_path = os.path.join(BOARD, 'set_temp.txt')
    if os.path.isfile(set_path):
        saved_set_temp = read_text(set_path)

    copy_script.copy_to_board(backup_dir, BOARD)
    patch_bench_limits(os.path.join(BOARD, 'config.py'))
    write_sequence(BOARD)

    fd = open_serial()
    log = []
    results = []
    error = None
    try:
        soft_reboot(fd, log)
        # Start close uses close_travel_time 105 s. Then the loop prints SIM:.
        started, start_text = wait_for(fd, log, 150, lambda t: 'SIM:' in t)
        if not started:
            raise SystemExit('start close did not finish')
        results = run_cases(fd, log)
    except SystemExit as err:
        error = err
    finally:
        os.close(fd)
        write_text(log_path, ''.join(log))

    restore_dir = backup_dir.rstrip('/') + '-restore'
    restore_production(restore_dir, BOARD, saved_set_temp)
    fd = open_serial()
    try:
        soft_reboot(fd)
        serial_read(fd, 3.0)
        remove_sidecars(BOARD)
    finally:
        os.close(fd)

    if error is not None:
        raise error
    failed = [item['name'] for item in results if not item['ok']]
    if failed:
        raise SystemExit('bench relay test failed: ' + ', '.join(failed))
    print('bench relay test passed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
