import json
import unittest
from evaluation_data import records


class ExportFileChecks(unittest.TestCase):
    def test_optional_file_is_utf8_lf_and_exclusive(self):
        from pathlib import Path
        import subprocess
        import sys
        from tempfile import TemporaryDirectory

        root = Path(__file__).resolve().parent
        with TemporaryDirectory(dir=root) as folder:
            output = Path(folder) / 'turns.jsonl'
            cmd = [sys.executable, '-B', str(root / 'evaluation_data.py'), 'candidate', '--output', str(output)]
            subprocess.run(cmd, check=True)
            data = output.read_bytes()
            self.assertNotIn(b'\r', data)
            self.assertEqual([json.loads(line) for line in data.decode('utf-8').splitlines()], list(records('candidate')))
            cmd[3] = 'corrected'
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(output.read_bytes(), data)


if __name__ == '__main__':
    unittest.main()
