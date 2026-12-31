#!/usr/bin/env python3
# Fixed script: restore controller files over USB serial.
# Use this when the PYBOARD USB drive is hung or a board file cannot be read.
# Turns USB drive mode off, writes the known files, then turns the drive back on.
# Keeps set_temp.txt and log.txt when those files can still be read.
# Formats the flash only when a needed file cannot be read,
# or when flash has no space to write a needed file.
# Does not copy recovered-pyboard/.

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

PORT = os.environ.get('PYBOARD_SERIAL', '/dev/cu.usbmodem5375395B57312')
BOOT = os.path.join(ROOT, 'boot.py')
CHUNK = 180


def sha256_bytes(data):
    return copy_script.sha256_bytes(data) if hasattr(copy_script, 'sha256_bytes') else None


def file_sha256(path):
    return copy_script.sha256(path)


def reach_repl(fd, log):
    bench.serial_read(fd, 0.3)
    tries = 0
    while tries < 12:
        bench.serial_write(fd, b'\x03')
        time.sleep(0.3)
        chunk = bench.serial_read(fd, 0.4)
        if chunk:
            log.append(chunk)
            sys.stdout.write(chunk)
            sys.stdout.flush()
        if '>>>' in chunk:
            return True
        tries += 1
    raise SystemExit('could not reach the pyboard REPL')


def enter_raw(fd, log):
    bench.serial_write(fd, b'\x01')
    time.sleep(0.2)
    chunk = bench.serial_read(fd, 0.6)
    if chunk:
        log.append(chunk)
    if 'raw REPL' not in chunk:
        raise SystemExit('could not enter raw REPL')


def exit_raw(fd, log):
    bench.serial_write(fd, b'\x02')
    time.sleep(0.2)
    chunk = bench.serial_read(fd, 0.4)
    if chunk:
        log.append(chunk)


def raw_exec(fd, code, log, timeout_s=8):
    if isinstance(code, str):
        code = code.encode('utf-8')
    bench.serial_write(fd, code)
    bench.serial_write(fd, b'\x04')
    end = time.time() + timeout_s
    buf = b''
    while time.time() < end:
        chunk = bench.serial_read(fd, 0.3)
        if chunk:
            buf += chunk.encode('utf-8', 'replace') if isinstance(chunk, str) else chunk
            if b'\x04>' in buf:
                break
    text = buf.decode('utf-8', 'replace')
    log.append(text)
    if 'Traceback' in text or 'Error' in text:
        raise SystemExit('raw REPL failed: ' + text)
    return text


def write_file_raw(fd, dest_name, src_path, log):
    data = open(src_path, 'rb').read()
    raw_exec(fd, "f=open(%r,'wb')" % dest_name, log)
    offset = 0
    while offset < len(data):
        chunk = data[offset:offset + CHUNK]
        raw_exec(fd, 'f.write(%r)' % chunk, log)
        offset += CHUNK
    raw_exec(fd, 'f.close()', log)
    raw_exec(fd, 'import os', log)
    raw_exec(fd, 'os.sync()', log)
    # Use the directory size. Reading a large file can run out of RAM.
    text = raw_exec(fd, 'print(os.stat(%r)[6])' % dest_name, log)
    compact = text.replace('\r', '').replace('\n', '')
    if ('OK' + str(len(data))) not in compact and str(len(data)) not in compact:
        raise SystemExit('serial write size mismatch: ' + dest_name)
    print('wrote {} {}'.format(dest_name, file_sha256(src_path)))


def wait_for_serial(timeout_s=15):
    end = time.time() + timeout_s
    while time.time() < end:
        if os.path.exists(PORT):
            return PORT
        time.sleep(0.3)
    raise SystemExit('pyboard serial did not come back')


def reset_with_mode(mode, log):
    # usb_mode takes effect after reset. Drive mode must be off before flash writes.
    fd = bench.open_serial(PORT)
    try:
        reach_repl(fd, log)
        bench.serial_write(fd, b'import pyb\r')
        time.sleep(0.2)
        log.append(bench.serial_read(fd, 0.4))
        bench.serial_write(fd, ("pyb.usb_mode(%r)\r" % mode).encode())
        time.sleep(0.3)
        log.append(bench.serial_read(fd, 0.6))
        bench.serial_write(fd, b'pyb.hard_reset()\r')
        time.sleep(0.4)
    finally:
        try:
            os.close(fd)
        except OSError:
            pass
    time.sleep(2.0)
    wait_for_serial()


def filesystem_needs_format(fd, log):
    # True when the filesystem itself cannot be read.
    try:
        raw_exec(fd, 'print(os.listdir())', log)
        text = raw_exec(fd, "print(len(open('boot.py','rb').read()))", log)
    except SystemExit:
        return True
    compact = text.replace('\r', '').replace('\n', '')
    if 'OK0' in compact:
        return True
    return False


def save_text_file(fd, name, log):
    try:
        text = raw_exec(fd, "print(open(%r).read())" % name, log)
    except SystemExit:
        return None
    # raw REPL wraps output as OK<payload>\x04\x04>
    start = text.find('OK')
    end = text.find('\x04')
    if start < 0 or end < 0:
        return None
    return text[start + 2:end]


def format_flash(fd, log):
    print('formatting flash')
    raw_exec(fd, 'import os, pyb', log)
    try:
        raw_exec(fd, "os.umount('/flash')", log)
    except SystemExit:
        try:
            raw_exec(fd, "os.umount('/')", log)
        except SystemExit:
            pass
    raw_exec(fd, 'flash=pyb.Flash(start=0)', log, timeout_s=12)
    raw_exec(fd, 'os.VfsFat.mkfs(flash)', log, timeout_s=20)
    raw_exec(fd, "os.mount(flash, '/flash')", log)
    raw_exec(fd, "os.chdir('/flash')", log)
    raw_exec(fd, 'print(os.listdir())', log)


def no_space_error(err):
    text = str(err)
    return 'OSError: 28' in text or 'Errno 28' in text


def write_needed_files(fd, log):
    write_file_raw(fd, 'boot.py', BOOT, log)
    for name in copy_script.FILES:
        write_file_raw(fd, name, os.path.join(CONTROLLER, name), log)
    write_file_raw(fd, 'main.ok', os.path.join(CONTROLLER, 'main.py'), log)
    raw_exec(
        fd,
        "keep=%r\n"
        "for name in os.listdir():\n"
        "    if name not in keep:\n"
        "        try:\n"
        "            os.remove(name)\n"
        "        except OSError:\n"
        "            pass\n"
        "print(os.listdir())" % (copy_script.KEEP,),
        log,
        timeout_s=12,
    )


def restore_saved_text(fd, log, saved_set, saved_log):
    if saved_set:
        raw_exec(fd, "f=open('set_temp.txt','w')", log)
        raw_exec(fd, 'f.write(%r)' % saved_set, log)
        raw_exec(fd, 'f.close()', log)
    else:
        raw_exec(fd, "f=open('set_temp.txt','w')", log)
        raw_exec(fd, "f.write('61\\n')", log)
        raw_exec(fd, 'f.close()', log)
    if saved_log:
        raw_exec(fd, "f=open('log.txt','w')", log)
        raw_exec(fd, 'f.write(%r)' % saved_log, log)
        raw_exec(fd, 'f.close()', log)


def restore_over_serial(log_path=None):
    log = []
    saved_set = None
    saved_log = None
    reset_with_mode('VCP', log)
    fd = bench.open_serial(PORT)
    try:
        reach_repl(fd, log)
        enter_raw(fd, log)
        raw_exec(fd, 'import os', log)
        saved_set = save_text_file(fd, 'set_temp.txt', log)
        saved_log = save_text_file(fd, 'log.txt', log)
        if filesystem_needs_format(fd, log):
            format_flash(fd, log)
        raw_exec(fd, 'print(os.listdir())', log)
        try:
            write_needed_files(fd, log)
        except SystemExit as err:
            if not no_space_error(err):
                raise
            print('flash has no space, formatting')
            format_flash(fd, log)
            write_needed_files(fd, log)
        restore_saved_text(fd, log, saved_set, saved_log)
        raw_exec(fd, 'os.sync()', log)
        raw_exec(fd, "print('boot', len(open('boot.py','rb').read()))", log)
        raw_exec(fd, "print('main', len(open('main.py','rb').read()))", log)
        raw_exec(fd, "print('logpy', len(open('log.py','rb').read()))", log)
        raw_exec(fd, "print('tm', len(open('tm1637.py','rb').read()))", log)
        exit_raw(fd, log)
    finally:
        os.close(fd)
    reset_with_mode('VCP+MSC', log)
    text = ''.join(item if isinstance(item, str) else item.decode('utf-8', 'replace') for item in log)
    if log_path:
        handle = open(log_path, 'w')
        try:
            handle.write(text)
        finally:
            handle.close()
    print('serial restore finished')
    return 0


def main():
    if len(sys.argv) not in (1, 2):
        raise SystemExit('usage: restore_board_over_serial.py [LOG_PATH]')
    log_path = sys.argv[1] if len(sys.argv) == 2 else None
    return restore_over_serial(log_path)


if __name__ == '__main__':
    sys.exit(main())
