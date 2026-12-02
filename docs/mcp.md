# MCP integration (planned)

Mero Compute will expose a Model Context Protocol server as an optional transport on top of the same Python application services used by the CLI and SDK. It will not duplicate lifecycle policy or introduce a supervising agent.

## Proposed tool surface

| Tool | Purpose |
|---|---|
| compute_discover | Read available provider offers and capability evidence |
| compute_estimate | Estimate resource consumption and explain assumptions |
| compute_submit | Start a validated, authorized bounded job; return job ID |
| compute_status | Inspect state, usage and actual hardware |
| compute_cancel | Request cancellation and confirm cleanup independently |
| compute_artifacts | Return output metadata and authorized retrieval references |
| compute_reconcile | Inspect and reconcile owned resources within scope |

Use typed schemas; idempotency keys; stable errors; explicit budget and provider allowlists; job ownership and access control. Restrict submitted workloads to approved manifests or sandboxed code; never expose arbitrary shell execution as an unrestricted tool. Do not expose secrets or raw private prompts in responses. A cancellation request is not proof of release. Tool responses distinguish estimated, observed and unknown costs. Mutating tools must enforce authorization even when called directly, not rely on agent prompts.

Use stdio for local development, then authenticated Streamable HTTP only when needed and properly scoped. Follow [MCP specification](https://modelcontextprotocol.io/specification/) and validate against the chosen SDK version. Audio streaming, model serving and large artifact transfers use dedicated data paths; MCP is a control plane.

## Mero Protocol Lite and Full

Test on Lite (Sera) first with bounded research jobs and known failure cases; port the same interface to Full (Suzy). Each agent requests compute when useful to its own focus and decides what results mean. No second agent, judge, or mandatory polling loop. Persistent agent memory and Postgres remain outside ephemeral runtimes. Integrations reside in the consuming projects, not in provider adapters. Acceptance includes authorization, unavailable hardware, budget exhaustion, interrupted sessions, artifact integrity and verified cleanup.
