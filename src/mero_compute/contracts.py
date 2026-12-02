"""Minimal reference contract; remote lifecycle and budget contracts are planned."""
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

@dataclass(frozen=True)
class BatchJob:
    script: Path
    args: tuple[str, ...] = ()
    timeout_seconds: int = 60

@dataclass(frozen=True)
class BatchResult:
    returncode: int
    elapsed_seconds: float

class BatchAdapter(Protocol):
    """Trusted batch workloads only; no implied remote lease support."""
    def run(self, job: BatchJob) -> BatchResult: ...
