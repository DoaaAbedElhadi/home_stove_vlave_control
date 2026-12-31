#!/usr/bin/env python3
# Fixed script: collect evidence about a short main.py.
# Reads board files, the truncated backup, and the controller source.
# Does not write board files. Does not reboot.
# Use this after a power cycle, before treating a cause as known.

import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from board_volume import board_volume

BOARD = board_volume()
BLOCK = 512
# Saved truncated board file from the lamp power-cycle check.
TRUNCATED_BACKUP = os.path.join(
    os.path.dirname(ROOT),
    'recovered-pyboard',
    'before-boot-recheck-2026-12-31',
    'main.py',
)
# Full main.py that was on the board before that power cycle.
FULL_BEFORE_CUT = os.path.join(
    os.path.dirname(ROOT),
    'recovered-pyboard',
    'before-board-log-2026-12-31',
    'main.py',
)
WRITE_NAMES = (
    'main.py',
    'log.txt',
    'set_temp.txt',
)


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def read_bytes(path):
    handle = open(path, 'rb')
    try:
        return handle.read()
    finally:
        handle.close()


def file_info(path):
    if not os.path.isfile(path):
        return None
    data = read_bytes(path)
    size = len(data)
    return {
        'path': path,
        'size': size,
        'sha256': sha256_bytes(data),
        'mod_block': size % BLOCK,
        'clusters': 0 if size == 0 else (size + BLOCK - 1) // BLOCK,
        'endswith_end_mark': data.rstrip().endswith(b'# MAIN_FILE_END'),
        'tail': data[-40:],
    }


def source_writes_name(folder, name):
    # True when a controller .py file opens that name for write.
    hits = []
    for filename in sorted(os.listdir(folder)):
        if not filename.endswith('.py'):
            continue
        path = os.path.join(folder, filename)
        text = read_bytes(path).decode('utf-8', 'replace')
        if name not in text:
            continue
        for line in text.splitlines():
            stripped = line.strip()
            if name in stripped and 'open(' in stripped and (
                "'w'" in stripped
                or '"w"' in stripped
                or "'wb'" in stripped
                or '"wb"' in stripped
                or "'ab'" in stripped
                or '"ab"' in stripped
            ):
                hits.append('{}: {}'.format(filename, stripped))
    return hits


def copy_script_rewrites_main():
    path = os.path.join(SCRIPTS, 'copy_controller_to_pyboard.py')
    text = read_bytes(path).decode('utf-8', 'replace')
    return {
        'removes_before_write': 'os.remove(dst)' in text,
        'checks_space_before_write': 'can_replace' in text,
        'restores_main_from_ok': 'restore_main_from_ok' in text,
        'writes_main': "'main.py'" in text,
    }


def collect(board=None):
    if board is None:
        board = BOARD
    report = {
        'board': board,
        'board_mounted': os.path.isdir(board),
        'block': BLOCK,
        'cut_size': 5120,
        'cut_is_whole_blocks': 5120 % BLOCK == 0,
        'cut_blocks': 5120 // BLOCK,
        'truncated_backup': file_info(TRUNCATED_BACKUP),
        'full_before_cut': file_info(FULL_BEFORE_CUT),
        'repo_main': file_info(os.path.join(CONTROLLER, 'main.py')),
        'board_main': None,
        'board_boot': None,
        'board_log': None,
        'board_set_temp': None,
        'truncated_is_prefix': False,
        'controller_writes_main': source_writes_name(CONTROLLER, 'main.py'),
        'controller_writes_log': source_writes_name(CONTROLLER, 'log.txt')
        or source_writes_name(CONTROLLER, 'self.path'),
        'controller_writes_set_temp': source_writes_name(
            CONTROLLER, 'set_temp.txt'
        )
        or source_writes_name(CONTROLLER, 'self.path'),
        'copy_script': copy_script_rewrites_main(),
        'free_bytes': None,
        'main_ok_fits': False,
    }
    if report['truncated_backup'] and report['full_before_cut']:
        trunc = read_bytes(TRUNCATED_BACKUP)
        full = read_bytes(FULL_BEFORE_CUT)
        report['truncated_is_prefix'] = full.startswith(trunc)
        report['cut_matches_backup_size'] = (
            report['truncated_backup']['size'] == 5120
        )
    if report['board_mounted']:
        report['board_main'] = file_info(os.path.join(board, 'main.py'))
        report['board_boot'] = file_info(os.path.join(board, 'boot.py'))
        report['board_log'] = file_info(os.path.join(board, 'log.txt'))
        report['board_set_temp'] = file_info(os.path.join(board, 'set_temp.txt'))
        info = os.statvfs(board)
        block = info.f_frsize
        report['free_bytes'] = info.f_bfree * block
        repo_main = report['repo_main']
        if repo_main is not None:
            need = repo_main['clusters'] * BLOCK
            report['main_ok_fits'] = report['free_bytes'] >= need
    return report


def format_info(label, info):
    if info is None:
        return '{} missing'.format(label)
    return (
        '{} size {} sha {} mod{} {} clusters {} end_mark {}'.format(
            label,
            info['size'],
            info['sha256'],
            BLOCK,
            info['mod_block'],
            info['clusters'],
            'yes' if info['endswith_end_mark'] else 'no',
        )
    )


def format_report(report):
    lines = [
        'board {}'.format(report['board']),
        'board mounted {}'.format('yes' if report['board_mounted'] else 'no'),
        'block {}'.format(report['block']),
        'cut size {} whole blocks {} blocks {}'.format(
            report['cut_size'],
            'yes' if report['cut_is_whole_blocks'] else 'no',
            report['cut_blocks'],
        ),
        format_info('truncated backup', report['truncated_backup']),
        format_info('full before cut', report['full_before_cut']),
        'truncated is prefix {}'.format(
            'yes' if report['truncated_is_prefix'] else 'no'
        ),
        format_info('repo main.py', report['repo_main']),
        format_info('board main.py', report['board_main']),
        format_info('board boot.py', report['board_boot']),
        format_info('board log.txt', report['board_log']),
        format_info('board set_temp.txt', report['board_set_temp']),
        'controller writes main.py {}'.format(
            'yes' if report['controller_writes_main'] else 'no'
        ),
        'copy removes dest before write {}'.format(
            'yes' if report['copy_script']['removes_before_write'] else 'no'
        ),
        'copy checks space before write {}'.format(
            'yes' if report['copy_script']['checks_space_before_write'] else 'no'
        ),
        'copy restores main.py from main.ok {}'.format(
            'yes' if report['copy_script']['restores_main_from_ok'] else 'no'
        ),
        'free bytes {}'.format(
            '-' if report['free_bytes'] is None else report['free_bytes']
        ),
        'known good main.py copy fits {}'.format(
            'yes' if report['main_ok_fits'] else 'no'
        ),
        'cause proven no',
        'unknown exact event that cut main.py',
    ]
    if report['truncated_backup']:
        lines.append(
            'truncated tail {}'.format(repr(report['truncated_backup']['tail']))
        )
    return '\n'.join(lines) + '\n'


def check_main_cut_cause(log_path=None, board=None):
    report = collect(board)
    text = format_report(report)
    sys.stdout.write(text)
    if log_path:
        handle = open(log_path, 'w')
        try:
            handle.write(text)
        finally:
            handle.close()
    return report


def main():
    if len(sys.argv) not in (1, 2):
        raise SystemExit('usage: check_main_cut_cause.py [LOG_PATH]')
    log_path = sys.argv[1] if len(sys.argv) == 2 else None
    check_main_cut_cause(log_path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
