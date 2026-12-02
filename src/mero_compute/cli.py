"""Minimal local-only reference CLI."""
import argparse
import subprocess
from pathlib import Path
from mero_compute.contracts import BatchJob
from mero_compute.providers.local import LocalAdapter

def main() -> int:
    parser = argparse.ArgumentParser(description="Mero Compute (local trusted batch scaffold)")
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("script", type=Path)
    parser.add_argument("args", nargs=argparse.REMAINDER)
    ns = parser.parse_args()
    try:
        result = LocalAdapter().run(BatchJob(ns.script, tuple(ns.args), ns.timeout))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"Execution failed: {exc}\n")
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
