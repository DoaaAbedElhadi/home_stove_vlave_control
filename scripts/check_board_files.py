#!/usr/bin/env python3
# Fixed script: check pyboard boot.py and controller files.
# Reads the USB drive. Does not write board files. Does not reboot.
# Fails if boot.py is missing, all 0xFF, or not the repo file.
# Fails if a controller file is missing, truncated, or a hash mismatch.
# Use this after a power cycle, before treating the board as ready.

import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
BOOT = os.path.join(ROOT, 'boot.py')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from board_volume import board_volume

BOARD = board_volume()
FILES = [
    'config.py',
    'faucet.py',
    'log.py',
    'main.py',
    'max6675.py',
    'mode_switch.py',
    'relay.py',
    'temp_sens.py',
    'tm1637.py',
    'tmp_set.py',
    'valve_rule.py',
]


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256(path):
    handle = open(path, 'rb')
    try:
        return sha256_bytes(handle.read())
    finally:
        handle.close()


def read_bytes(path):
    handle = open(path, 'rb')
    try:
        return handle.read()
    finally:
        handle.close()


def all_ff(data):
    return bool(data) and all(byte == 0xFF for byte in data)


def inspect_file(board_path, repo_path, name):
    # Compare one board file with the repo copy.
    result = {
        'name': name,
        'present': os.path.isfile(board_path),
        'size': None,
        'repo_size': os.path.getsize(repo_path),
        'all_ff': False,
        'match': False,
        'ok': False,
        'reason': '',
    }
    if not result['present']:
        result['reason'] = 'missing'
        return result
    data = read_bytes(board_path)
    result['size'] = len(data)
    result['all_ff'] = all_ff(data)
    result['match'] = sha256_bytes(data) == sha256(repo_path)
    if result['all_ff']:
        result['reason'] = 'all 0xFF'
        return result
    if result['size'] != result['repo_size']:
        result['reason'] = 'size {} expected {}'.format(
            result['size'], result['repo_size']
        )
        return result
    if not result['match']:
        result['reason'] = 'hash mismatch'
        return result
    result['ok'] = True
    result['reason'] = 'ok'
    return result


def inspect_board(board=None):
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        raise SystemExit('pyboard volume is not mounted at ' + board)
    results = [inspect_file(os.path.join(board, 'boot.py'), BOOT, 'boot.py')]
    for name in FILES:
        results.append(
            inspect_file(
                os.path.join(board, name),
                os.path.join(CONTROLLER, name),
                name,
            )
        )
    results.append(
        inspect_file(
            os.path.join(board, 'main.ok'),
            os.path.join(CONTROLLER, 'main.py'),
            'main.ok',
        )
    )
    return results


def board_files_ok(results):
    return all(item['ok'] for item in results)


def format_report(results):
    lines = []
    for item in results:
        size = '-' if item['size'] is None else str(item['size'])
        lines.append(
            '{} size {} repo {} {}'.format(
                item['name'], size, item['repo_size'], item['reason']
            )
        )
    return '\n'.join(lines) + '\n'


def check_board_files(log_path=None, board=None):
    results = inspect_board(board)
    report = format_report(results)
    sys.stdout.write(report)
    if log_path:
        handle = open(log_path, 'w')
        try:
            handle.write(report)
            handle.write(
                'board files ok {}\n'.format(
                    'yes' if board_files_ok(results) else 'no'
                )
            )
        finally:
            handle.close()
    if not board_files_ok(results):
        failed = [item['name'] for item in results if not item['ok']]
        raise SystemExit('board file check failed: ' + ', '.join(failed))
    print('board files ok')
    return results


def main():
    if len(sys.argv) not in (1, 2):
        raise SystemExit('usage: check_board_files.py [LOG_PATH]')
    log_path = sys.argv[1] if len(sys.argv) == 2 else None
    check_board_files(log_path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
