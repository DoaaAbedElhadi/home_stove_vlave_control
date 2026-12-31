# Unit tests for the pyboard copy script. These run without the pyboard.

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
CONTROLLER = os.path.join(ROOT, 'controller')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import copy_controller_to_pyboard as copy_script


def write_file(path, data):
    handle = open(path, 'wb')
    handle.write(data)
    handle.close()


class CopyScriptTest(unittest.TestCase):
    def test_copy_list_is_only_controller_modules(self):
        self.assertEqual(
            copy_script.FILES,
            [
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
            ],
        )
        self.assertNotIn('README.md', copy_script.FILES)
        self.assertNotIn('boot.py', copy_script.FILES)
        self.assertTrue(copy_script.BOOT.endswith('boot.py'))

    def test_keep_list_holds_boot_and_set_temp(self):
        self.assertIn('boot.py', copy_script.KEEP)
        self.assertIn('set_temp.txt', copy_script.KEEP)
        self.assertIn('log.txt', copy_script.KEEP)
        self.assertIn('main.ok', copy_script.KEEP)
        self.assertNotIn('last_tmp.txt', copy_script.KEEP)

    def test_boot_needs_restore_for_missing_ff_and_wrong_bytes(self):
        board = tempfile.mkdtemp()
        self.assertTrue(copy_script.boot_needs_restore(board))
        write_file(os.path.join(board, 'boot.py'), bytes([0xFF]) * 366)
        self.assertTrue(copy_script.boot_needs_restore(board))
        write_file(os.path.join(board, 'boot.py'), b'boot-keep\n')
        self.assertTrue(copy_script.boot_needs_restore(board))
        write_file(
            os.path.join(board, 'boot.py'),
            open(copy_script.BOOT, 'rb').read(),
        )
        self.assertFalse(copy_script.boot_needs_restore(board))

    def test_copy_writes_only_needed_files_and_removes_unused(self):
        board = tempfile.mkdtemp()
        backup_dir = tempfile.mkdtemp()
        write_file(os.path.join(board, 'boot.py'), b'boot-keep\n')
        write_file(os.path.join(board, 'set_temp.txt'), b'60\n')
        write_file(os.path.join(board, 'last_tmp.txt'), b'')
        write_file(os.path.join(board, 'old_extra.py'), b'unused\n')
        write_file(os.path.join(board, '._faucet.py'), b'sidecar\n')
        os.makedirs(os.path.join(board, '.fseventsd'))
        write_file(os.path.join(board, '.fseventsd', 'uuid'), b'x\n')

        copy_script.copy_to_board(backup_dir, board)

        names = sorted(os.listdir(board))
        self.assertEqual(names, sorted(copy_script.KEEP))
        self.assertEqual(
            open(os.path.join(board, 'boot.py'), 'rb').read(),
            open(copy_script.BOOT, 'rb').read(),
        )
        self.assertEqual(open(os.path.join(board, 'set_temp.txt'), 'rb').read(), b'60\n')
        self.assertTrue(os.path.exists(os.path.join(board, 'log.txt')))
        self.assertEqual(
            open(os.path.join(board, 'main.ok'), 'rb').read(),
            open(os.path.join(CONTROLLER, 'main.py'), 'rb').read(),
        )
        self.assertFalse(os.path.exists(os.path.join(board, 'last_tmp.txt')))
        self.assertFalse(os.path.exists(os.path.join(board, 'old_extra.py')))
        self.assertFalse(os.path.exists(os.path.join(board, '._faucet.py')))
        self.assertFalse(os.path.exists(os.path.join(board, '.fseventsd')))
        self.assertFalse(os.path.exists(os.path.join(board, 'README.md')))
        for name in copy_script.FILES:
            src = os.path.join(CONTROLLER, name)
            dst = os.path.join(board, name)
            self.assertEqual(copy_script.sha256(src), copy_script.sha256(dst))
        self.assertTrue(os.path.exists(os.path.join(backup_dir, 'last_tmp.txt')))
        self.assertTrue(os.path.exists(os.path.join(backup_dir, 'boot.py')))

    def test_copy_script_source_names_clean_storage_rules(self):
        path = os.path.join(SCRIPTS, 'copy_controller_to_pyboard.py')
        text = open(path).read()
        self.assertIn('Copy only the working controller modules and the known good boot.py.', text)
        self.assertIn('Restore boot.py from the repo', text)
        self.assertIn('Remove unused files', text)
        self.assertIn('Remove unused files before the copy', text)
        self.assertIn('Does not copy README.md or __pycache__.', text)
        self.assertIn('Check free space before a write', text)
        self.assertIn('Do not remove the old file first', text)
        self.assertIn('restore it from main.ok', text)

    def test_copy_restores_main_from_main_ok(self):
        board = tempfile.mkdtemp()
        good = open(os.path.join(CONTROLLER, 'main.py'), 'rb').read()
        write_file(os.path.join(board, 'main.ok'), good)
        write_file(os.path.join(board, 'main.py'), good[:5120])
        self.assertTrue(copy_script.restore_main_from_ok(board))
        self.assertEqual(open(os.path.join(board, 'main.py'), 'rb').read(), good)

    def test_can_replace_counts_the_current_file(self):
        board = tempfile.mkdtemp()
        path = os.path.join(board, 'main.py')
        write_file(path, b'x' * 100)
        self.assertTrue(copy_script.can_replace(board, path, 100))
        self.assertEqual(copy_script.file_clusters(0), 0)
        self.assertEqual(copy_script.file_clusters(5120), 10)
        self.assertEqual(copy_script.file_clusters(9423), 19)

    def test_copy_keeps_an_existing_log(self):
        board = tempfile.mkdtemp()
        backup_dir = tempfile.mkdtemp()
        write_file(os.path.join(board, 'boot.py'), open(copy_script.BOOT, 'rb').read())
        write_file(os.path.join(board, 'set_temp.txt'), b'61\n')
        write_file(os.path.join(board, 'log.txt'), b't=1 set=61 why=boot\n')
        copy_script.copy_to_board(backup_dir, board)
        self.assertEqual(
            open(os.path.join(board, 'log.txt'), 'rb').read(),
            b't=1 set=61 why=boot\n',
        )
