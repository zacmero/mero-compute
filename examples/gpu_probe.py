"""Read-only hardware probe; allocating a remote runtime may consume credits."""
import json
import platform
import subprocess

def probe():
    result = {"platform": platform.platform()}
    try:
        process = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
            capture_output=True, text=True, check=False, timeout=15,
        )
        result["nvidia_smi"] = {"returncode": process.returncode, "stdout": process.stdout.strip(), "stderr": process.stderr.strip()}
    except (OSError, subprocess.TimeoutExpired) as exc:
        result["nvidia_smi"] = {"error": str(exc)}
    try:
        import torch
        result["torch"] = {"version": torch.__version__, "cuda": torch.cuda.is_available()}
    except ImportError:
        result["torch"] = None
    return result

if __name__ == "__main__":
    print(json.dumps(probe(), indent=2))
