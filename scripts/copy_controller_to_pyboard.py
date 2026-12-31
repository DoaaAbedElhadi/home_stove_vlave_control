#!/usr/bin/env python3
# Fixed script: back up pyboard files, then copy controller code.
# Does not format the board. Does not copy recovered-pyboard/.

import hashlib
import os
import shutil
import sys

BOARD = '/Volumes/PYBOARD'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
FILES = [
    'config.py',
    'faucet.py',
    'main.py',
    'max6675.py',
    'mode_switch.py',
    'relay.py',
    'temp_sens.py',
    'tm1637.py',
    'tmp_set.py',
    'valve_rule.py',
]


def sha256(path):
    digest = hashlib.sha256()
    handle = open(path, 'rb')
    digest.update(handle.read())
    handle.close()
    return digest.hexdigest()


def backup(backup_dir):
    if not os.path.isdir(BOARD):
        raise SystemExit('pyboard volume is not mounted at ' + BOARD)
    os.makedirs(backup_dir, exist_ok=True)
    names = os.listdir(BOARD)
    copied = []
    for name in names:
        src = os.path.join(BOARD, name)
        if not os.path.isfile(src):
            continue
        if name.startswith('._'):
            continue
        dst = os.path.join(backup_dir, name)
        try:
            shutil.copy2(src, dst)
        except OSError as err:
            print('skip backup {}: {}'.format(name, err))
            continue
        copied.append(name)
        if sha256(src) != sha256(dst):
            raise SystemExit('backup hash mismatch: ' + name)
    return copied


def remove_sidecars():
    if not os.path.isdir(BOARD):
        return
    for name in os.listdir(BOARD):
        if name.startswith('._'):
            path = os.path.join(BOARD, name)
            try:
                os.remove(path)
            except OSError:
                pass


def copy_controller():
    # Write bytes only. Do not copy macOS xattrs. Those become 4 KB
    # sidecar files and can fill the small pyboard flash.
    os.environ['COPYFILE_DISABLE'] = '1'
    for name in FILES:
        src = os.path.join(CONTROLLER, name)
        dst = os.path.join(BOARD, name)
        data = open(src, 'rb').read()
        if os.path.exists(dst):
            os.remove(dst)
        handle = open(dst, 'wb')
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
        handle.close()
        remove_sidecars()
        if sha256(src) != sha256(dst):
            raise SystemExit('copy hash mismatch: ' + name)
        print('copied {} {}'.format(name, sha256(src)))


def main():
    if len(sys.argv) != 2:
        raise SystemExit('usage: copy_controller_to_pyboard.py BACKUP_DIR')
    backup_dir = sys.argv[1]
    copied = backup(backup_dir)
    print('backed up {} files to {}'.format(len(copied), backup_dir))
    copy_controller()
    remove_sidecars()
    for name in FILES:
        src = os.path.join(CONTROLLER, name)
        dst = os.path.join(BOARD, name)
        if sha256(src) != sha256(dst):
            raise SystemExit('read-back mismatch: ' + name)
    print('read-back matched controller files')
    return 0


if __name__ == '__main__':
    sys.exit(main())
