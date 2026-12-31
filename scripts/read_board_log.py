#!/usr/bin/env python3
# Fixed script: print log.txt from the pyboard USB drive.
# Does not write board files. Does not reboot.
# Does not keep a live copy of the log on the iMac.
# Use this after Doaa brings the board back and plugs in USB.
# Production may use USB only as a power supply. The board still writes log.txt then.
# If the board stored a compressed log, unpack it for reading.

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
if CONTROLLER not in sys.path:
    sys.path.insert(0, CONTROLLER)

from board_volume import board_volume
from log import unpack_log

BOARD = board_volume()
LOG_NAME = 'log.txt'


def read_board_log(board=None):
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        raise SystemExit('pyboard volume is not mounted at ' + board)
    path = os.path.join(board, LOG_NAME)
    if not os.path.isfile(path):
        raise SystemExit('log.txt is missing on the board')
    handle = open(path, 'rb')
    try:
        data = handle.read()
    finally:
        handle.close()
    return unpack_log(data)


def save_board_log(out_path, board=None):
    # OUT_PATH is only for a later read on the iMac. The live log stays on the board.
    text = read_board_log(board)
    sys.stdout.write(text)
    if text and not text.endswith('\n'):
        sys.stdout.write('\n')
    handle = open(out_path, 'w')
    try:
        handle.write(text)
        if text and not text.endswith('\n'):
            handle.write('\n')
        handle.write('log_bytes {}\n'.format(len(text)))
    finally:
        handle.close()
    return text


def main():
    if len(sys.argv) not in (1, 2):
        raise SystemExit('usage: read_board_log.py [OUT_PATH]')
    if len(sys.argv) == 2:
        save_board_log(sys.argv[1])
    else:
        text = read_board_log()
        sys.stdout.write(text)
        if text and not text.endswith('\n'):
            sys.stdout.write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
