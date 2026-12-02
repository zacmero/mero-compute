# Repository engineering rules

Read docs/architecture.md, docs/roadmap.md and the relevant workload document before changing code. Adapter pattern is mandatory: isolate provider SDKs/CLIs, inject dependencies, use typed contracts, model capability differences explicitly. Keep CLI, MCP and SDK on shared services. No hardcoded provider-specific decisions in the core. No extra agent/judge. Preserve agent sovereignty and independent persistent state.

Prefer small, testable increments. Do not claim planned adapters work until tested. Never allocate remote compute in default tests; explicit authorization, deadlines, budget, teardown and reconciliation are required for live runs. Do not publish credentials, private prompts, audio or raw datasets. No silent paid fallback or quota evasion. Record evidence, hardware, revisions and measured costs. Do not commit generated artifacts. Do not choose a project license without owner approval.

Local reference scaffold: `python -m pip install -e .`, `python -m unittest discover -s tests`, `mero-compute examples/gpu_probe.py`. Local execution is trusted-code-only and not a sandbox or full process-tree supervisor.
