#!/usr/bin/env python3
# Fixed script: prove boot.py restores a short main.py on the pyboard.
# Back up first. Cut main.py to 5120 bytes. Soft reboot.
# USB is connected, so boot.py must refuse to run the short file.
# Then restore main.py from main.ok over the REPL, reboot, and check the run.
# Does not format the board. Does not change log.txt rules.
# Leaves the known good controller files on the board.

import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import copy_controller_to_pyboard as copy_script
import run_bench_relay_test as bench
from board_volume import board_volume

BOARD = board_volume()
CUT = 5120


def write_bytes(path, data):
    handle = open(path, 'wb')
    try:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    finally:
        handle.close()


def read_bytes(path):
    handle = open(path, 'rb')
    try:
        return handle.read()
    finally:
        handle.close()


def wait_text(fd, log, seconds, needles):
    end = time.time() + seconds
    text = ''
    while time.time() < end:
        chunk = bench.serial_read(fd, 0.4) or ''
        if chunk:
            text += chunk
            log.append(chunk)
            sys.stdout.write(chunk)
            sys.stdout.flush()
        for needle in needles:
            if needle in text:
                return text
    return text


def test_main_restore(backup_dir, log_path=None):
    if not os.path.isdir(BOARD):
        raise SystemExit('pyboard volume is not mounted at ' + BOARD)
    copy_script.backup(backup_dir, BOARD)
    print('backed up board files to {}'.format(backup_dir))
    main_path = os.path.join(BOARD, 'main.py')
    good_path = os.path.join(BOARD, 'main.ok')
    repo_main = read_bytes(os.path.join(CONTROLLER, 'main.py'))
    if read_bytes(good_path) != repo_main:
        raise SystemExit('main.ok does not match repo main.py')
    write_bytes(main_path, repo_main[:CUT])
    copy_script.remove_unused(BOARD)
    if os.path.getsize(main_path) != CUT:
        raise SystemExit('could not write a short main.py')
    print('wrote short main.py {}'.format(CUT))

    log = []
    fd = bench.open_serial()
    try:
        bench.soft_reboot(fd, log)
        boot_text = ''.join(log)
        boot_text += wait_text(
            fd,
            log,
            8,
            ['BOOT: refuse short main.py'],
        )
        after = boot_text.split('soft reboot')[-1]
        if 'SET:' in after:
            raise SystemExit('short main.py still ran the controller')
        if 'BOOT: refuse short main.py' not in after:
            raise SystemExit('boot.py did not refuse the short main.py')
        print('short main.py did not run the controller')

        # USB is connected, so boot.py must not rewrite flash.
        # Restore from main.ok at the REPL, then reboot.
        bench.serial_write(fd, b'\x03')
        time.sleep(0.3)
        bench.serial_read(fd, 0.4)
        for cmd in [
            'src=open("main.ok","rb")',
            'data=src.read()',
            'src.close()',
            'dst=open("main.py","wb")',
            'dst.write(data)',
            'dst.close()',
            'import os',
            'os.sync()',
            'print("restored", len(data))',
        ]:
            bench.serial_write(fd, (cmd + '\r').encode())
            time.sleep(0.25)
            out = bench.serial_read(fd, 0.5) or ''
            log.append(out)
            sys.stdout.write(out)
        bench.soft_reboot(fd, log)
        # Start close can take close_travel_time 105 s. Wait for SET.
        run_text = wait_text(fd, log, 160, ['SET:'])
        if 'SET:' not in run_text:
            raise SystemExit('controller did not run after main.py restore')
        print('controller ran after restore')
    finally:
        os.close(fd)

    # Free sidecar files first. Then put the repo main.py back if needed.
    if os.path.isdir(BOARD):
        copy_script.remove_unused(BOARD)
        main_now = os.path.join(BOARD, 'main.py')
        if (not os.path.isfile(main_now)) or read_bytes(main_now) != repo_main:
            write_bytes(main_now, repo_main)
            copy_script.remove_unused(BOARD)
    text = ''.join(log)
    if log_path:
        handle = open(log_path, 'w')
        try:
            handle.write(text)
        finally:
            handle.close()
    return 0


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(
            'usage: test_main_restore_on_board.py BACKUP_DIR [LOG_PATH]'
        )
    log_path = sys.argv[2] if len(sys.argv) == 3 else None
    return test_main_restore(sys.argv[1], log_path)


if __name__ == '__main__':
    sys.exit(main())
