# Roadmap and acceptance gates

## Phase 0 — foundation

- [x] Public architecture, use cases, compute expansion and integration plan.
- [x] Minimal typed batch adapter and local trusted-code reference scaffold.
- [ ] Run local tests and CI; evolve domain contracts, registry, run state and budget service.

## Phase 1 — Colab first

- Install official CLI on Linux/macOS: uv tool install google-colab-cli.
- Inspect CLI help/version, authenticate interactively, inspect usage and available hardware. Record account-specific quota privately.
- Use the included GPU probe with `colab run --gpu L4 examples/gpu_probe.py`; this consumes allocation. Confirm actual accelerator, CUDA, VRAM, setup duration and CU delta. Review CLI help before running. Official CLI supports one-shot runs with teardown by default.
- Build adapter around documented CLI commands (new/status/exec/download/stop/sessions or run); inject command runner and test with fake outputs. Parse version-aware data; don't scrape brittle text if structured outputs exist.
- Persist lease ID, enforce deadlines, verify termination after success/failure/interruption and reconcile unknown state. Do not support unattended remote allocation until cleanup is verified.
- Acceptance: L4 and G4 probe (if available); no silent substitution; bounded session; artifact hash; actual usage captured; no orphaned resources. No new paid subscription required.

## Phase 2 — first research workloads

- Prioritize full-duplex voice feasibility on L4, T4 only after confirming kernel/precision support. See dedicated experiment.
- Reproduce Blackwell inference experiment after reviewing code, model licenses and policy. Compare with Venice baseline and record reproducible results.
- Add Coding Lab CUDA experiments and portable training/render jobs with versioned manifests.

## Phase 3 — additional adapters

- Kaggle: batch notebook/kernel submission, status, cancellation where supported and artifact retrieval. Verify quota and terms, test no inference service.
- Google Cloud: explicit billing opt-in; regional machine/accelerator discovery, Spot lifecycle, disk/network costs, TTL and reconciliation. Distinguish quota/credit from billing.
- RunPod: Pod and serverless adapters as appropriate, API credentials scoped; persistent-volume and endpoint costs; interruptible jobs and cleanup.
- Local GPU: CUDA inventory, memory checks, optional container isolation and local job limits. Provider contract suite; third-party adapter documentation.

## Phase 4 — MCP and Mero Protocol

- Build MCP as thin transport over tested application services; tools, typed validation, scoped authorization, policy and artifact references.
- Integrate first with Mero Protocol Lite as a testbed, then Full after identical contract tests and audit checks. Maintain agent sovereignty; no extra judge.
- Support full-duplex streaming only via a dedicated data-plane protocol, not MCP tool calls carrying continuous audio.

## Release criteria

Versioned package, runnable examples, automated tests and linting, documentation of supported vs planned features, license selected by owner, safe defaults, reproducible results, no public secrets. No performance numbers or live support claims without evidence. Do not conflate a successful command with verified cleanup.
