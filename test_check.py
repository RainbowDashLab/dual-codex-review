import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Handoff(unittest.TestCase):
    def test_candidate(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            def run(*args):
                return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("check.py")),
                                       folder, *args], capture_output=True, text=True)
            self.assertEqual(run().returncode, 2)
            f = base / "示例.txt"
            f.write_bytes(b"1")
            digest = run().stdout.split()[-1]
            def check(expected):
                self.assertEqual(run("--expect", digest).returncode, expected)
            check(0)
            f.write_bytes(b"2")
            check(1)
            f.write_bytes(b"1")
            g = f.rename(base / "new.txt")
            check(1)
            g.rename(f)
            extra = base / "extra"
            extra.write_bytes(b"2")
            check(1)
            extra.unlink()
            check(0)


if __name__ == "__main__":
    unittest.main()
