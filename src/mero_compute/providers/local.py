"""Trusted local execution, not a sandbox."""
import subprocess
import sys
import time
from mero_compute.contracts import BatchJob, BatchResult

class LocalAdapter:
    def run(self, job: BatchJob) -> BatchResult:
        if job.timeout_seconds <= 0:
            raise ValueError("timeout must be positive")
        script = job.script.resolve(strict=True)
        if not script.is_file():
            raise ValueError("script must be a file")
        started = time.monotonic()
        result = subprocess.run(
            [sys.executable, str(script), *job.args],
            timeout=job.timeout_seconds, check=False,
        )
        return BatchResult(result.returncode, time.monotonic() - started)
