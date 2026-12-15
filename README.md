# Mero Compute

**Provider-agnostic compute orchestration for reproducible AI, scientific and creative workloads.**

Mero Compute is a Python-first toolkit for using heterogeneous local and cloud accelerators through a common lifecycle, with explicit budgets, portable jobs and auditable results. It is being developed in the Mero ecosystem, but is intended to be useful independently of it.

> Status: early development. The architecture and reference implementation are the foundation; remote providers and MCP are roadmap items until validated against real accounts.

## Design principles

- Adapter pattern first: provider-specific details stay behind typed interfaces; no cloud SDK leaks into consumers.
- Modular, capability-aware backends: local, Google Colab, Kaggle, Google Cloud, RunPod and future providers. Unsupported operations fail explicitly, never silently.
- Jobs and leases are bounded; cost estimates are not billing guarantees. Explicit opt-in to paid resources, no silent paid fallback, cleanup and reconciliation after failure.
- Reproducible experiments: record hardware, model revision, environment, configuration, measurements, and artifact checksums.
- CLI and eventual MCP server share the same application services; no duplicate orchestration logic.
- Agents retain sovereignty over goals and interpretation. Compute is a tool, not a second agent or judge.

## Architecture

```mermaid
flowchart TD
    CLI[CLI] --> Core[Application services]
    MCP[Planned MCP server] --> Core
    SDK[Python SDK] --> Core
    Core --> Policy[Budget and lifecycle policy]
    Core --> Contract[Provider adapter contract]
    Contract --> Local[Local]
    Contract --> Colab[Colab]
    Contract --> Kaggle[Kaggle]
    Contract --> GCP[Google Cloud]
    Contract --> RunPod[RunPod]
    Core --> Records[Run records and artifacts]
```

## Documentation

- [Architecture and engineering directives](docs/architecture.md)
- [Mero ecosystem use cases](docs/ecosystem.md)
- [Compute budget and expansion](docs/compute-budget.md)
- [Provider implementation roadmap](docs/roadmap.md)
- [Suzy full-duplex voice experiment](docs/experiments/duplex-voice.md)
- [Sub-bit neural compression research (LittleBit / LittleBit-2)](docs/experiments/sub-bit-neural-compression.md)
- [MCP integration](docs/mcp.md)

## First milestone

Build and test a local reference adapter, then integrate the official Google Colab CLI for short-lived, budgeted experiments. Measure actual accelerator availability and credit burn before adding paid capacity. Start with a GPU inspection and a duplex voice feasibility experiment, then benchmark large-model inference.

The public project contains no private agent memories, credentials, recordings or proprietary datasets. Each workload remains subject to provider terms and model/data licenses.
