# Mero ecosystem: accelerator workloads

These are public engineering use cases, not a requirement for external users to adopt the Mero ecosystem. Private agent state, prompts, credentials, recordings and data stay out of this repository.

| Project | Preferred accelerator | Research and production experiments |
|---|---|---|
| Suzy — model independence | Blackwell / A100 | Benchmark open-weight models against Venice using identical Mero Protocol contexts; quantify effects of quantization on tool execution, long-context reasoning and personality continuity before investing in permanent GPU infrastructure. |
| Suzy and Sera — full-duplex voice | L4 / T4 | Experiment with Haru-4B and other speech-to-speech architectures, simultaneous listening and speaking, interruption handling and integration with larger reasoning models. |
| Mero Protocol — microreasoners | L4 / A100 | Fine-tune small specialized LMs, collaborative reasoning, distillation, LoRA adapters and semantic-memory consolidation. |
| I/O Experiments — independent visual production | L4 / Blackwell | ComfyUI, open-weight video generation, image-to-video, Moon character-consistency LoRA, GPU rendering and visual effects independent of Google Flow generation credits. |
| Anima Mero Vire — scientific computing | L4 / A100 / TPU | Protein-structure prediction, biological datasets, neural decoding research and reproduction of small computational studies. |
| Coding Lab — GPU programming | T4 / L4 / Blackwell | CUDA, GPU memory, parallel computation, custom kernels, tensor operations, quantization and inference-engine internals. |

## Research tracks

### Open-weight inference

Reproduce the [Colab G4 GLM-5.3 launcher](https://github.com/alesha-pro/tools/tree/main/colab-g4-glm53) and [Project Maya](https://github.com/mw00/project-maya) experiment only after reviewing scripts, licenses, compatibility and provider terms. The reported GLM-5.3-Flash MoE experiment uses expert tiering, quantization and speculative decoding; ~102 tokens/s at 2.51-bit is an external report, not a verified project benchmark. Compare against Venice using pinned model identifiers, representative sanitized requests, tool-call correctness, task completion, context length, prefill/decode speed, TTFT, peak memory, cost per successful task and behavioral continuity. Quantization/abliteration can change quality; noncommercial draft-model licenses may preclude production. Use a private, temporary interface only where permitted.

### Voice

First priority: [full-duplex feasibility experiment](experiments/duplex-voice.md). The voice model is a component, not a substitute for Suzy's reasoning, memory or intentionality.

### Microreasoners

Test a single specialized small model against a simple baseline before adding multi-model cooperation. Measure correctness, latency, compute cost, memory overhead and whether collaboration beats one larger model. Preserve immutable episodic history while testing derived semantic links.

- [Sub-bit neural compression](experiments/sub-bit-neural-compression.md): assess LittleBit-2 trained checkpoints and packed CPU/CUDA runtimes against size-matched conventional small models before making any claims about cooperative microreasoner efficiency.

### Creative and scientific workloads

Use pinned workflows, model/data licenses, input seeds, provenance and checkpointing. Keep private or identifiable biological data and personal audio local unless explicit approval and compliant handling exist. Scientific experiments must distinguish replication from hypothesis and avoid clinical claims.

### Coding Lab: from numerical loops to silicon

Progress from CPU Python/Rust loops to CPU/GPU transfer costs, a CUDA vector-add kernel, memory coalescing and reductions, matrix multiplication, quantized weights, KV caches and a small tokenizer/inference loop. Long-term: write a small inference engine in Rust and CUDA, with CPU reference correctness tests, benchmarks and profiling. Keep this a learning track, not a prerequisite for Mero Compute itself.
