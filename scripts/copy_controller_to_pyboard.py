#!/usr/bin/env python3
# Fixed script: back up pyboard files, then copy controller code.
# Copy only the working controller modules and the known good boot.py.
# Keep set_temp.txt, log.txt, and main.ok.
# After a good copy, write main.ok as the known good main.py.
# Restore boot.py from the repo when it is missing, all 0xFF, or different.
# Remove unused files so the small pyboard flash stays clean.
# After a copy, eject or remount before trusting Mac file sizes.
# A USB host is connected during this copy. main.py skips log.txt then.
# USB used only as a power supply still writes log.txt.
# Remove unused files before the copy, so the small flash has room.
# After each write, remove macOS sidecar files. Those files are 4 KB each.
# Check free space before a write. Do not remove the old file first.
# If main.py is short after a failed copy, restore it from main.ok.
# Does not format the board. Does not copy recovered-pyboard/.
# Does not copy README.md or __pycache__.

import hashlib
import os
import shutil
import sys

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from board_volume import board_volume

BOARD = board_volume()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLLER = os.path.join(ROOT, 'controller')
BOOT = os.path.join(ROOT, 'boot.py')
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
# boot.py starts the board. set_temp.txt holds the saved set temperature.
# log.txt is the small offline debug log. Keep it across copies.
# main.ok is the known good main.py. boot.py can restore from it.
KEEP = FILES + [
    'boot.py',
    'set_temp.txt',
    'log.txt',
    'main.ok',
]


def sha256(path):
    digest = hashlib.sha256()
    handle = open(path, 'rb')
    digest.update(handle.read())
    handle.close()
    return digest.hexdigest()


def backup(backup_dir, board=None):
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        raise SystemExit('pyboard volume is not mounted at ' + board)
    os.makedirs(backup_dir, exist_ok=True)
    names = os.listdir(board)
    copied = []
    for name in names:
        src = os.path.join(board, name)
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


def remove_unused(board=None):
    # Keep only the controller modules, boot.py, set_temp.txt, and log.txt.
    if board is None:
        board = BOARD
    if not os.path.isdir(board):
        return []
    removed = []
    for name in sorted(os.listdir(board)):
        path = os.path.join(board, name)
        if name in KEEP:
            continue
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
        except OSError as err:
            print('skip unused {}: {}'.format(name, err))
            continue
        removed.append(name)
        print('removed unused {}'.format(name))
    return removed


def file_clusters(size, block=512):
    if size <= 0:
        return 0
    return (size + block - 1) // block


def free_bytes(board):
    info = os.statvfs(board)
    return info.f_bfree * info.f_frsize


def can_replace(board, dst, new_size, block=512):
    # True when free space plus the current file can hold the new bytes.
    have = free_bytes(board)
    if os.path.isfile(dst):
        have += file_clusters(os.path.getsize(dst), block) * block
    need = file_clusters(new_size, block) * block
    return have >= need


def write_file(src, dst):
    # Write in place. Do not remove the old file first.
    # A failed write can still leave a short file, so check space first.
    data = open(src, 'rb').read()
    board = os.path.dirname(dst) or '.'
    if not can_replace(board, dst, len(data)):
        raise OSError(28, 'No space left on device')
    handle = open(dst, 'wb')
    try:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    finally:
        handle.close()
    if os.path.getsize(dst) != len(data):
        raise OSError(5, 'short write: ' + dst)


def copy_controller(board=None):
    # Write bytes only. Do not copy macOS xattrs. Those become 4 KB
    # sidecar files and can fill the small pyboard flash.
    if board is None:
        board = BOARD
    os.environ['COPYFILE_DISABLE'] = '1'
    for name in FILES:
        src = os.path.join(CONTROLLER, name)
        dst = os.path.join(board, name)
        try:
            write_file(src, dst)
        except OSError:
            # Free sidecar space, then try this file again.
            remove_unused(board)
            try:
                write_file(src, dst)
            except OSError:
                restore_main_from_ok(board)
                raise
        remove_unused(board)
        if sha256(src) != sha256(dst):
            restore_main_from_ok(board)
            raise SystemExit('copy hash mismatch: ' + name)
        print('copied {} {}'.format(name, sha256(src)))


def restore_main_from_ok(board=None):
    # Put the known good main.py back if a copy left it short.
    if board is None:
        board = BOARD
    src = os.path.join(board, 'main.ok')
    dst = os.path.join(board, 'main.py')
    if not os.path.isfile(src):
        return False
    good = open(src, 'rb').read()
    if not good.rstrip().endswith(b'# MAIN_FILE_END'):
        return False
    if os.path.isfile(dst) and open(dst, 'rb').read() == good:
        return True
    try:
        write_file(src, dst)
    except OSError:
        return False
    return os.path.isfile(dst) and open(dst, 'rb').read() == good


def copy_main_ok(board=None):
    # Write the known good main.py copy used by boot.py restore.
    if board is None:
        board = BOARD
    src = os.path.join(CONTROLLER, 'main.py')
    dst = os.path.join(board, 'main.ok')
    try:
        write_file(src, dst)
    except OSError:
        remove_unused(board)
        write_file(src, dst)
    remove_unused(board)
    if sha256(src) != sha256(dst):
        raise SystemExit('copy hash mismatch: main.ok')
    print('copied main.ok {}'.format(sha256(src)))


def boot_needs_restore(board=None):
    # True when boot.py is missing, empty, all 0xFF, or not the repo file.
    if board is None:
        board = BOARD
    path = os.path.join(board, 'boot.py')
    if not os.path.isfile(path):
        return True
    data = open(path, 'rb').read()
    if not data:
        return True
    if all(byte == 0xFF for byte in data):
        return True
    return sha256(path) != sha256(BOOT)


def copy_boot(board=None):
    # Write the known good boot.py from the repo.
    if board is None:
        board = BOARD
    dst = os.path.join(board, 'boot.py')
    try:
        write_file(BOOT, dst)
    except OSError:
        remove_unused(board)
        write_file(BOOT, dst)
    remove_unused(board)
    if sha256(BOOT) != sha256(dst):
        raise SystemExit('copy hash mismatch: boot.py')
    print('copied boot.py {}'.format(sha256(BOOT)))


def read_back(board=None):
    if board is None:
        board = BOARD
    if sha256(BOOT) != sha256(os.path.join(board, 'boot.py')):
        raise SystemExit('read-back mismatch: boot.py')
    for name in FILES:
        src = os.path.join(CONTROLLER, name)
        dst = os.path.join(board, name)
        if sha256(src) != sha256(dst):
            raise SystemExit('read-back mismatch: ' + name)
    main_ok = os.path.join(board, 'main.ok')
    if sha256(os.path.join(CONTROLLER, 'main.py')) != sha256(main_ok):
        raise SystemExit('read-back mismatch: main.ok')
    leftover = [name for name in os.listdir(board) if name not in KEEP]
    if leftover:
        raise SystemExit('unused files remain: ' + ', '.join(sorted(leftover)))
    print('read-back matched controller files')
    print('board kept only needed files')


def keep_log_file(board=None):
    # Keep an existing log.txt. Create an empty one if it is missing.
    if board is None:
        board = BOARD
    path = os.path.join(board, 'log.txt')
    if os.path.isfile(path):
        print('kept log.txt')
        return
    handle = open(path, 'wb')
    try:
        handle.write(b'')
        handle.flush()
        os.fsync(handle.fileno())
    finally:
        handle.close()
    print('created empty log.txt')


def copy_to_board(backup_dir, board=None):
    if board is None:
        board = BOARD
    copied = backup(backup_dir, board)
    print('backed up {} files to {}'.format(len(copied), backup_dir))
    # Free space before writing. Unused files can fill the small flash.
    remove_unused(board)
    if boot_needs_restore(board):
        print('boot.py needs restore')
    copy_boot(board)
    copy_controller(board)
    copy_main_ok(board)
    keep_log_file(board)
    remove_unused(board)
    read_back(board)
    return 0


def main():
    if len(sys.argv) != 2:
        raise SystemExit('usage: copy_controller_to_pyboard.py BACKUP_DIR')
    return copy_to_board(sys.argv[1])


if __name__ == '__main__':
    sys.exit(main())
