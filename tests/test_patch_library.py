import copy
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('patch_library', ROOT / 'tools' / 'patch_library.py')
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)

class PatchSafetyTests(unittest.TestCase):
    def setUp(self):
        self.original = b'header-test-library'
        self.expected = b'headXX-test-library' + b'new-code'
        self.patch = dict(format=1, input_size=len(self.original), input_sha256=hashlib.sha256(self.original).hexdigest(),
                          output_size=len(self.expected), output_sha256=hashlib.sha256(self.expected).hexdigest(),
                          hunks=[dict(offset=4, before=b'er'.hex(), after=b'XX'.hex())], append=b'new-code'.hex())
    def test_exact_output_hash(self):
        self.assertEqual(module.apply_patch(self.original, self.patch), self.expected)
    def test_other_build_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unsupported input'):
            module.apply_patch(b'other native build!', self.patch)
    def test_instruction_precondition_is_required(self):
        p = copy.deepcopy(self.patch); p['hunks'][0]['before'] = b'no'.hex()
        with self.assertRaisesRegex(ValueError, 'precondition'):
            module.apply_patch(self.original, p)
    def test_overlap_is_rejected(self):
        p = copy.deepcopy(self.patch); p['hunks'].append(copy.deepcopy(p['hunks'][0]))
        with self.assertRaisesRegex(ValueError, 'overlapping'):
            module.apply_patch(self.original, p)
    def test_tampered_new_code_is_rejected(self):
        p = copy.deepcopy(self.patch); p['append'] = b'changed!'.hex()
        with self.assertRaisesRegex(ValueError, 'output failed'):
            module.apply_patch(self.original, p)
    def test_cli_will_not_overwrite_existing_output(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / 'input.so'; dst = Path(d) / 'output.so'
            src.write_bytes(b'anything'); dst.write_bytes(b'keep-this-file')
            p = subprocess.run([sys.executable, str(ROOT / 'tools' / 'patch_library.py'), '--input', str(src), '--output', str(dst)], capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(dst.read_bytes(), b'keep-this-file')
    def test_cli_bad_input_creates_no_output(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / 'input.so'; dst = Path(d) / 'new.so'; src.write_bytes(b'wrong-build')
            p = subprocess.run([sys.executable, str(ROOT / 'tools' / 'patch_library.py'), '--input', str(src), '--output', str(dst)], capture_output=True)
            self.assertNotEqual(p.returncode, 0); self.assertFalse(dst.exists())

if __name__ == '__main__':
    unittest.main()
