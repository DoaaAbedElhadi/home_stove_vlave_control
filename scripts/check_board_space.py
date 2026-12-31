#!/usr/bin/env python3
# Fixed script: report pyboard used and free bytes.
# Reads the USB drive with statvfs. Does not write board files.
# Does not reboot. Use this before and after a board copy.

import os
import sys

BOARD = os.environ.get('PYBOARD_VOLUME', '/Volumes/PYBOARD')


def measure_space(board=None):
    # Return total, used, and free bytes for the mounted board.
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        raise SystemExit('pyboard volume is not mounted at ' + board)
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
