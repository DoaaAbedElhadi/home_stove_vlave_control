# Unit tests for the board file check script. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import check_board_files as check
import copy_controller_to_pyboard as copy_script


def write_file(path, data):
    handle = open(path, 'wb')
    handle.write(data)
    handle.close()


def fill_good_board(board):
    write_file(os.path.join(board, 'boot.py'), open(check.BOOT, 'rb').read())
    for name in check.FILES:
        src = os.path.join(CONTROLLER, name)
        write_file(os.path.join(board, name), open(src, 'rb').read())
    write_file(os.path.join(board, 'set_temp.txt'), b'61\n')
    write_file(
        os.path.join(board, 'main.ok'),
        open(os.path.join(CONTROLLER, 'main.py'), 'rb').read(),
    )


class CheckBoardFilesTest(unittest.TestCase):
    def test_all_ff_detects_old_boot_corruption(self):
        self.assertTrue(check.all_ff(bytes([0xFF]) * 366))
        self.assertFalse(check.all_ff(b'# boot.py\n'))
        self.assertFalse(check.all_ff(b''))

    def test_good_board_matches_repo(self):
        board = tempfile.mkdtemp()
        fill_good_board(board)
        results = check.inspect_board(board)
        self.assertTrue(check.board_files_ok(results))
        boot = results[0]
        self.assertEqual(boot['name'], 'boot.py')
        self.assertEqual(boot['size'], os.path.getsize(check.BOOT))
        self.assertFalse(boot['all_ff'])

    def test_all_ff_boot_fails(self):
        board = tempfile.mkdtemp()
        fill_good_board(board)
        write_file(os.path.join(board, 'boot.py'), bytes([0xFF]) * 366)
        results = check.inspect_board(board)
        self.assertFalse(check.board_files_ok(results))
        self.assertEqual(results[0]['reason'], 'all 0xFF')
        self.assertEqual(results[0]['size'], 366)

    def test_truncated_main_fails(self):
        board = tempfile.mkdtemp()
        fill_good_board(board)
        full = open(os.path.join(CONTROLLER, 'main.py'), 'rb').read()
        write_file(os.path.join(board, 'main.py'), full[:5120])
        results = check.inspect_board(board)
        self.assertFalse(check.board_files_ok(results))
        main = [item for item in results if item['name'] == 'main.py'][0]
        self.assertEqual(main['size'], 5120)
        self.assertIn('size 5120 expected', main['reason'])

    def test_missing_main_fails(self):
        board = tempfile.mkdtemp()
        fill_good_board(board)
        os.remove(os.path.join(board, 'main.py'))
        results = check.inspect_board(board)
        self.assertFalse(check.board_files_ok(results))
        main = [item for item in results if item['name'] == 'main.py'][0]
        self.assertEqual(main['reason'], 'missing')

    def test_copy_script_restores_bad_boot(self):
        board = tempfile.mkdtemp()
        backup_dir = tempfile.mkdtemp()
        fill_good_board(board)
        write_file(os.path.join(board, 'boot.py'), bytes([0xFF]) * 366)
        self.assertTrue(copy_script.boot_needs_restore(board))
        copy_script.copy_to_board(backup_dir, board)
        self.assertEqual(
            copy_script.sha256(os.path.join(board, 'boot.py')),
            copy_script.sha256(copy_script.BOOT),
        )
        self.assertFalse(copy_script.boot_needs_restore(board))
