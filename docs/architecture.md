# Architecture and engineering directives

## Scope

Mero Compute is a reusable infrastructure library and CLI, not an agent framework, model server or scheduler replacement. Its clients include humans, Mero Protocol Lite and Full, and unrelated external projects. A workload must not need to know which cloud executes it.

## Dependency direction

CLI / MCP / SDK -> application services -> domain contracts <- provider adapters.

The core owns job specifications, capability negotiation, budget policy, run records and lifecycle state. Providers own authentication, hardware discovery, allocation, execution, retrieval and teardown. Only adapters may import provider SDKs or invoke provider CLI commands. Dependencies are injected through a registry at the composition root; no provider-name branching in domain logic. Prefer small protocols and composition over deep inheritance.

### Contracts

- AcceleratorRequest: accelerator class, minimum memory, optional preferred SKU, required capabilities (batch, interactive, streaming, artifacts).
- Offer: provider, SKU, accelerator count, VRAM per device, RAM, availability evidence/time, currency or quota unit, estimated rate and limitations. Unknown is not zero.
- JobSpec: versioned workload reference, arguments, environment lock/revision, input/output manifest, resource requirements, time limit, budget cap, allowed providers, explicit cost authorization, data classification.
- Lease: opaque provider resource identifier, owner, creation/expiry time, actual hardware, cleanup token/reference, state.
- ExecutionResult: exit status, timing, logs reference, artifacts with hashes, actual usage if available, error category.
- Provider adapter: discover, provision, inspect, execute, collect, release and reconcile. Optional streaming and interactive interfaces are separate capabilities, not fake implementations. Batch-only platforms can implement a separate batch job contract with submit/status/cancel/fetch.

Do not assume equivalent VRAM, speed, quota, availability, networking or service policies between providers. A TPU is not a CUDA GPU. A notebook is not a persistent server. Never silently substitute accelerator or paid provider.

### Lifecycle

planned -> authorized -> allocating -> active -> running -> collecting -> releasing -> released.
Failures and interruptions can enter cleanup_pending or unknown; only provider confirmation proves release. Use idempotency keys where supported; persist the lease identifier before launching work. A reconciliation command discovers orphaned resources after process or host failure. Bound timeouts on provider calls; use explicit retry policy and cancellation. Teardown in finally plus reconciliation; a local process timeout does not prove remote teardown.

### Budget and records

Keep quota units (CU, GPU hours, USD) separate. Estimate startup, idle, execution, artifact transfer and storage; reserve with a safety margin; reject unknown paid exposure unless explicitly authorized. Never automatically buy credits or fail over to billable infrastructure. Track estimate versus observed usage, source, timestamp and billing lag. Provider billing controls and time-limited resources are preferable to a local timer alone. Persist job state outside ephemeral workers (initially local SQLite or JSON records, with concurrency-safe writes); no credentials or private prompts in records. Artifact retrieval must precede deletion when possible; distinguish missing artifacts from successful runs.

### Security

Use provider-native auth; never pass credentials in job payloads or publish account data. Treat user code as trusted in the initial local CLI; untrusted/agent-originated workloads require isolation, validated manifests, scoped credentials, restricted network and authorization. Use argument vectors rather than shell interpolation. Private workloads require explicit data policy, minimal transfers, encryption, retention limits and appropriate provider terms. No public inference tunnels by default. Pin dependencies/model revisions and inspect third-party scripts. No hard-coded secrets, automatic account creation, quota circumvention or idle keepalive tricks.

### Modularity

Start Python 3.11+, standard library where practical, optional dependency groups per provider. Use a src layout and dependency injection. Keep experiments outside adapters. Rust/CUDA kernels may become separate packages or executable workloads without coupling the orchestration core to a language. Provider contract tests use fakes; opt-in live tests must be bounded and budgeted. CLI and future MCP invoke identical service methods.

## Initial repository boundary

The included protocol and local reference implementation are deliberately small, trusted-code-only batch scaffolding, not the complete lifecycle or a remote billing system. No automatic GPU allocation, remote endpoints or claims of provider support yet. See roadmap for acceptance criteria.
