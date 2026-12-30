# Check that recovered-pyboard/ was not changed.

import hashlib
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECOVERED = os.path.join(ROOT, 'recovered-pyboard')

# SHA-256 of the recovered files on main before this work.
EXPECTED = {
    'boot.py': 'b5957260819a167544d22862a080313d1f70aa033a7ac5eeb486462b6b310555',
    'config.py': '87180511acffec922348d754dd8286bc802a055df49f508cec69b7cc7b371ed3',
    'faucet.py': 'd14090f3fe8393c221eddf98fea175e6c494f57445d4445f58300e4211f8bb37',
    'last_tmp.txt': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
    'lastÿÿýÿ.txt': '29db0c6782dbd5000559ef4d9e953e300e2b479eed26d887ef3f92b921c06a67',
    'main.py': 'f1c7726db81cbf6391ca01b066fd66d17bf82724d09aa1ff2d60925e236e2692',
    'relay.py': '076c425f0cd426714d4b0972973010ca9a6ad0fab247a9b6e67ec18eb9e387be',
    'temp_sens.py': 'e3f009341bacfffd69a0fc6a35c76a3cdfb1cbfad51699ed48949da2dfbe5abe',
    'tm1637.py': '02e35e0d8438a2a304d3d61d969f49b2aef73f385bdabc7305dd569df8a456c6',
}


class RecoveredUntouchedTest(unittest.TestCase):
    def test_recovered_files_match_saved_hashes(self):
        names = sorted(os.listdir(RECOVERED))
        self.assertEqual(names, sorted(EXPECTED.keys()))
        for name, expected in EXPECTED.items():
            path = os.path.join(RECOVERED, name)
            handle = open(path, 'rb')
            data = handle.read()
            handle.close()
            digest = hashlib.sha256(data).hexdigest()
            self.assertEqual(digest, expected, name)

    def test_recovered_folder_has_no_tmp_set(self):
        self.assertFalse(os.path.exists(os.path.join(RECOVERED, 'tmp_set.py')))


if __name__ == '__main__':
    unittest.main()
