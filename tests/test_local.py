import subprocess
import tempfile
import unittest
from pathlib import Path
from mero_compute.contracts import BatchJob
from mero_compute.providers.local import LocalAdapter

class LocalAdapterTests(unittest.TestCase):
    def test_exit_status(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / "job.py"
            script.write_text("import sys\nraise SystemExit(int(sys.argv[1]))\n")
            result = LocalAdapter().run(BatchJob(script, ("7",)))
            self.assertEqual(result.returncode, 7)
            self.assertGreaterEqual(result.elapsed_seconds, 0)

    def test_timeout(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / "job.py"
            script.write_text("import time\ntime.sleep(10)\n")
            with self.assertRaises(subprocess.TimeoutExpired):
                LocalAdapter().run(BatchJob(script, timeout_seconds=1))

    def test_invalid_timeout(self):
        with self.assertRaises(ValueError):
            LocalAdapter().run(BatchJob(Path("unused"), timeout_seconds=0))

if __name__ == "__main__":
    unittest.main()
