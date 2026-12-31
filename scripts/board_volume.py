# Find the pyboard USB drive. The name can be PYBOARD or PYBFLASH.

import os


def board_volume():
    env = os.environ.get('PYBOARD_VOLUME')
    if env:
        return env
    for path in ('/Volumes/PYBOARD', '/Volumes/PYBFLASH'):
        if os.path.isdir(path):
            return path
    return '/Volumes/PYBOARD'
