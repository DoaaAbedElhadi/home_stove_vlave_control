#!/usr/bin/env python3
# Fixed script: report pyboard used and free bytes.
# Reads the USB drive with statvfs. Does not write board files.
# Does not reboot. Use this before and after a board copy.
# If the USB drive is missing, read /flash over serial.

import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from board_volume import board_volume

BOARD = board_volume()
PORT = os.environ.get('PYBOARD_SERIAL', '/dev/cu.usbmodem5375395B57312')


def measure_space_serial():
    # Read free space from the board when the USB drive is not mounted.
    import run_bench_relay_test as bench
    fd = bench.open_serial(PORT)
    text = ''
    try:
        for _ in range(12):
            bench.serial_write(fd, b'\x03')
            time.sleep(0.25)
            chunk = bench.serial_read(fd, 0.35)
            if chunk:
                text += chunk
            if '>>>' in text:
                break
        bench.serial_write(fd, b'import os\r')
        time.sleep(0.2)
        bench.serial_read(fd, 0.4)
        bench.serial_write(fd, b'print(os.statvfs("/flash"))\r')
        time.sleep(0.3)
        out = bench.serial_read(fd, 0.8) or ''
        bench.serial_write(fd, b'\x04')
        bench.serial_read(fd, 1.0)
    finally:
        os.close(fd)
    tuple_text = None
    for line in out.splitlines():
        stripped = line.strip()
        if stripped.startswith('(') and stripped.endswith(')') and ',' in stripped:
            tuple_text = stripped
    if tuple_text is None:
        raise SystemExit('could not read board statvfs over serial')
    parts = [int(item.strip()) for item in tuple_text[1:-1].split(',')]
    block = parts[1] or parts[0]
    total = parts[2] * block
    free = parts[3] * block
    return {
        'board': 'serial:/flash',
        'block_size': block,
        'total_bytes': total,
        'used_bytes': total - free,
        'free_bytes': free,
        'files': [],
    }


def measure_space(board=None):
    # Return total, used, and free bytes for the mounted board.
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        return measure_space_serial()
    info = os.statvfs(board)
    block = info.f_frsize
    total = info.f_blocks * block
    free = info.f_bfree * block
    used = total - free
    files = []
    for name in sorted(os.listdir(board)):
        if name.startswith('._'):
            continue
        path = os.path.join(board, name)
        if os.path.isfile(path):
            files.append((name, os.path.getsize(path)))
    return {
        'board': board,
        'block_size': block,
        'total_bytes': total,
        'used_bytes': used,
        'free_bytes': free,
        'files': files,
    }


def format_report(space):
    lines = [
        'board {}'.format(space['board']),
        'block_size {}'.format(space['block_size']),
        'total_bytes {}'.format(space['total_bytes']),
        'used_bytes {}'.format(space['used_bytes']),
        'free_bytes {}'.format(space['free_bytes']),
    ]
    for name, size in space['files']:
        lines.append('file {} {}'.format(name, size))
    return '\n'.join(lines) + '\n'


def check_board_space(log_path=None, board=None):
    space = measure_space(board)
    report = format_report(space)
    sys.stdout.write(report)
    if log_path:
        handle = open(log_path, 'w')
        try:
            handle.write(report)
        finally:
            handle.close()
    return space


def main():
    if len(sys.argv) not in (1, 2):
        raise SystemExit('usage: check_board_space.py [LOG_PATH]')
    log_path = sys.argv[1] if len(sys.argv) == 2 else None
    check_board_space(log_path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
