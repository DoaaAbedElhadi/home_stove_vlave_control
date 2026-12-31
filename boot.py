# Restore short main.py from main.ok when no USB host.
import pyb

END_MARK = '# MAIN_FILE_END'
GOOD_COPY = 'main.ok'

REFUSE_MAIN = 'no_main.py'

def usb_host_connected():
    try:
        return bool(pyb.USB_VCP().isconnected())
    except Exception:
        return False

def read_bytes(path):
    try:
        handle = open(path, 'rb')
    except OSError:
        return None
    try:
        return handle.read()
    except OSError:
        return None
    finally:
        try:
            handle.close()
        except OSError:
            pass

def is_complete(data):
    if not data:
        return False
    return data.rstrip().endswith(END_MARK.encode())

def write_bytes(path, data):
    handle = open(path, 'wb')
    try:
        handle.write(data)
    finally:
        handle.close()
    try:
        import os
        os.sync()
    except (ImportError, AttributeError, OSError):
        pass

def save_good_copy(data):
    if usb_host_connected():
        return False
    current = read_bytes(GOOD_COPY)
    if current == data:
        return True
    try:
        write_bytes(GOOD_COPY, data)
    except OSError:
        print('BOOT: main.ok write fail')
        return False
    return read_bytes(GOOD_COPY) == data

def restore_main():
    good = read_bytes(GOOD_COPY)
    if not is_complete(good):
        return False
    try:
        write_bytes('main.py', good)
    except OSError:
        print('BOOT: main.py restore fail')
        return False
    return read_bytes('main.py') == good

def guard_main():
    data = read_bytes('main.py')
    if data is None:
        return False
    if is_complete(data):
        save_good_copy(data)
        return False
    print('BOOT: main.py cut')
    restored = False
    if not usb_host_connected():
        restored = restore_main()
        if restored:
            print('BOOT: main.py restored')
    if restored:
        return False
    print('BOOT: refuse short main.py')
    return True

if guard_main():
    pyb.main(REFUSE_MAIN)
else:
    pyb.main('main.py')

pyb.usb_mode('VCP+MSC')
