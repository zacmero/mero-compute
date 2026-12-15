# Sub-bit neural compression — LittleBit / LittleBit-2

**Status:** research candidate; external results only, no Mero Compute run yet. Evidence checked 2026-12-15. Related tracks: [microreasoners and open-weight inference](../ecosystem.md), [roadmap](../roadmap.md), [benchmark calibration issue #1](https://github.com/zacmero/mero-compute/issues/1).

## Why it matters

LittleBit replaces a dense projection with two low-rank binary factors plus learned scales, optionally adding a second factorized residual. LittleBit-2 uses a shared orthogonal latent rotation (Joint-ITQ) to improve the alignment of both factors to binary coordinates before quantization-aware training (QAT) and teacher distillation. The unquantized factor product is invariant to the paired rotation; the binarized approximation is not. The rotation is folded into initialization, not another inference operation. The claim is greater spectral retention at a fixed bit budget, not lossless compression or guaranteed reasoning quality.

Use this to explore local auxiliary models for Mero Protocol, Suzy and Sera; size-matched, task-specific microreasoners; and CPU/Rust/CUDA inference engineering. Do not replace agents' reasoning engines, delegate write permissions to experimental models or conflate compressed parameters with preserved intentionality. RVI representation transfer is a separate hypothesis, requiring recalibrated probes and held-out tests.

## Published results (not released checkpoints)

[LittleBit-2, ICML 2026, arXiv v2](https://arxiv.org/abs/2603.00042v2), [conference proceedings](https://proceedings.mlr.press/v306/lee26y.html), Tables 1, 2 and 4 in [PDF](https://arxiv.org/pdf/2603.00042). PPL = WikiText-2 perplexity (lower better); mean accuracy across five zero-shot tasks (HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge, PIQA). Model weight footprints include uncompressed head/embedding in total; not measured peak runtime VRAM. BPW targets primarily apply to compressed blocks.

| Model | Method / target BPW | PPL | Mean accuracy % | Body GB | Total GB |
|---|---|---:|---:|---:|---:|
| Llama-3 8B | FP16 | 6.10 | 72.97 | 14.0 | 16.1 |
| Llama-3 8B | EfficientQAT 2 | 9.80 | 63.49 | 2.0 | 4.1 |
| Llama-3 8B | LittleBit 1 | 16.30 | 47.11 | 0.9 | 3.0 |
| Llama-3 8B | LittleBit-2 1 | 11.53 | 57.33 | 0.9 | 3.0 |
| Llama-3 8B | LittleBit-2 0.55 | 14.01 | 51.33 | 0.5 | 2.6 |
| Llama-3 8B | LittleBit-2 0.1 | 23.74 | 41.64 | 0.1 | 2.2 |
| Llama-2 7B | FP16 | 5.47 | 68.88 | 13.0 | 13.5 |
| Llama-2 7B | LittleBit-2 1 | 8.27 | 55.79 | 0.8 | 1.3 |
| Llama-2 7B | LittleBit-2 0.55 | 9.65 | 50.97 | 0.5 | 1.0 |
| Llama-2 7B | LittleBit-2 0.1 | 14.70 | 42.06 | 0.1 | 0.6 |
| Llama-2 13B | FP16 | 4.88 | 71.87 | 25.4 | 26.1 |
| Llama-2 13B | LittleBit-2 1 | 7.37 | 60.53 | 1.6 | 2.3 |
| Llama-2 13B | LittleBit-2 0.55 | 8.56 | 55.64 | 0.9 | 1.6 |
| Llama-2 13B | LittleBit-2 0.1 | 13.94 | 42.18 | 0.2 | 0.8 |
| Gemma-3 27B | FP16 | 4.58 | 79.48 | not reported in Table 2 | not reported in Table 2 |
| Gemma-3 27B | LittleBit-2 0.1 | 16.38 | 47.06 | not reported in Table 2 | not reported in Table 2 |

At a useful weight budget, Llama-2 13B @0.55 offers 55.64% mean vs its FP16 71.87% and uses 1.6 GB of stored weights. Do not extrapolate these results to 70B, reasoning, chat, long context or tool use. More severe compression eventually sacrifices large amounts of quality. The paper's trained Llama/Gemma models are targets of interest, but no official downloadable trained artifacts were located in the official implementation or targeted checkpoint searches. Supported architectures are not released weights.

## Downloadable model survey

| Candidate | Evidence and availability | Recommendation |
|---|---|---|
| [LittleBitLLM/littlebit-qwen3-8b-0.55bpw](https://huggingface.co/LittleBitLLM/littlebit-qwen3-8b-0.55bpw) | Community LittleBit-2 (Joint-ITQ, residual, SmoothSign), QAT/distillation for 0.5 epoch; 1x H200 (about 8.5 hours / 10,350 steps per [recipe](https://huggingface.co/LittleBitLLM/littlebit)). [Files](https://huggingface.co/LittleBitLLM/littlebit-qwen3-8b-0.55bpw/tree/main): 2.97 GB model.safetensors, BF16 head/embedding, packed factors, config. Seen revision 6b2c47a. | First exact-technique candidate; runtime, structured extraction and narrow classification experiments only; no dependable reasoning. Noncommercial. |
| [DaddyDevam/littlebit-qwen3-0.6b](https://huggingface.co/DaddyDevam/littlebit-qwen3-0.6b) | Trained LittleBit-family model, original LittleBit paper cited; Joint-ITQ not established by card. QAT/distillation ~99.2M tokens on 2x T4; packed checkpoint 357 MB, GGUF 131,172,416 bytes, 0.6792 BPW projections, Q4_K embedding/output. | Cheapest CPU tooling / bitpacking smoke test. Poor quality even relative to similar-size baseline. Not a confirmed LittleBit-2 checkpoint. |
| [Haverbex 27B 1-bit](https://huggingface.co/Haverbex/Qwen3.8-27B-LittleBit-1bit), [0.55-bit](https://huggingface.co/Haverbex/Qwen3.8-27B-LittleBit-0.55bit) | Joint-ITQ initialization, residuals, only MLP projections compressed, 0 recovery training steps. Stored weights 23.51 / 22.54 GB, original 55.56 GB; PPL 3981.19 / 32012.83 vs 8.73; 0.55 chose A every time on 346 subset items. | Negative controls, not trained LittleBit-2 models, skip downloads. |
| [LittleBitLLM Qwen3-4B GGUF](https://huggingface.co/LittleBitLLM/littlebit-qwen3-4b-gguf) and MLX | Conventional 4-bit quantization, not LittleBit. 4B and 14B sub-bit releases listed as planned in recipe. | Don't count as sub-bit results; normal GGUF can be baseline. |

### Released 8B checkpoint quality

Publisher evaluation (A40, sequence 2048, zero-shot raw accuracy), from model card and logs:

| Metric | Qwen3-8B BF16 | LittleBit-2 0.55 BPW |
|---|---:|---:|
| WikiText-2 PPL | 9.73 | 24.48 |
| C4 PPL | 13.30 | 32.10 |
| ARC-Easy % | 83.5 | 44.4 |
| ARC-Challenge % | 55.5 | 19.5 |
| PIQA % | 76.5 | 62.6 |

HellaSwag and WinoGrande not run. This model is seriously degraded (ARC-Challenge around/below the nominal four-way chance baseline); the longer five-epoch reference recipe is not proof of future recovered quality.

### Small model negative result

Publisher CPU measurements: 2048-token windows, latter half scored. Bits per byte (BPB) compares different tokenizers more fairly than PPL; lower is better.

| Model | File MB | WikiText-2 BPB | Book BPB | Python BPB |
|---|---:|---:|---:|---:|
| LittleBit Qwen3-0.6B | 131 | 1.168 | 1.597 | 1.399 |
| Qwen3-0.6B Q2_K imatrix | 296 | 1.185 | 1.382 | 0.773 |
| SmolLM2-135M Q6_K | 138 | 0.901 | 1.023 | 0.681 |

LittleBit slightly improves over Q2_K only on the training-adjacent WikiText-2. Choose it for engineering, not intelligent task execution. Use size-matched small dense baselines.

## Runtime and actual deployment evidence

Official [SamsungLabs/LittleBit](https://github.com/SamsungLabs/LittleBit) is Python/PyTorch with DeepSpeed QAT, a custom LittleBitModel loader and eval.py. Use `--use_itq True` for v2 training. Its README specifies Python 3.12, PyTorch 2.8/CUDA 12.8 and Transformers 4.51.* for original reproduction. The checkpoint is not a standard dense Transformers/GGUF/vLLM model despite auto-generated Hub usage snippets. Inspect loader and peak memory: unpacking signs into normal tensors forfeits some storage savings at runtime. [Author response #18](https://github.com/SamsungLabs/LittleBit/issues/18) clarifies custom CUDA kernel timing is not released PyTorch end-to-end throughput. No claim that a 3 GB file fits within 6 GB VRAM.

**Packed inference is now a concrete research path**: [GeniusDevam/littlebit-gguf](https://github.com/GeniusDevam/littlebit-gguf), [luben93/littlebit-llamacpp](https://github.com/luben93/littlebit-llamacpp), [upstream discussion #32671](https://github.com/ggml-org/llama.cpp/discussions/32671), [cross-fork compatibility thread](https://github.com/GeniusDevam/littlebit-gguf/issues/1). These are experimental patches using Q1_0 factor matrices and two-stage matmuls rather than rebuilding W. Upstream merge and stock Ollama/llama.cpp support not established; inspect, pin and test. One reported comparison from Nov 20, RTX A1000 laptop GPU 6 GB, CPU 6 threads, WikiText-2 full test set 2048 windows:

| Metric | LittleBit-2 8B 0.55 w/ Q4_K_M head/embeddings | Standard Qwen3-8B Q4_K_M |
|---|---:|---:|
| GGUF file MB | 1457 | 5028 |
| PPL | 22.31 ± 0.18 | 8.78 ± 0.07 |
| CPU generation tok/s | 18.1 | 7.7 |
| CUDA generation tok/s | 57.8 | 30.0 |
| CPU prompt tok/s | 34.8 | 40.8 |
| CUDA prompt tok/s | 1129 | 1155 |

External measurements, not independently reproduced. Approx. 3.45x smaller file, 2.35x CPU and 1.93x CUDA decode, but weaker quality and slower prompt processing. Do not mix with publisher's PPL (different evaluation and embedding quantization). Same-size counterexample from cross-fork thread (RX 9070 XT): 8B LittleBit 1225 MiB, PPL 24.70, 88 tok/s unfused; 1.7B Qwen3 Q4_K_M 1223 MiB, PPL 16.90, 241 tok/s. A conventional smaller model may dominate. Fused GPU kernels also reported by [ScarionWorkspace](https://github.com/ScarionWorkspace/littlebit-gguf); inspect backend-specific compatibility. `Q1_0` stores binary signs, not full-model one-bit precision; padding, scales, embeddings and output head add bytes.

Critical provenance check: [SamsungLabs issue #21 / fix #22](https://github.com/SamsungLabs/LittleBit/issues/21) documented an unpacker bit-shift bug (roughly half of signs wrong), closed as completed Oct 8. Pin a revision containing the fix, test exact sign packing/unpacking for non-multiple-of-word dimensions, compare converted logits to reference before scoring. A weak checkpoint is not proof of a method's ceiling; also do not assume loader bugs caused any particular benchmark.

## Proposed staged experiment (no new compute authorization)

1. **CPU first** (no training): make a seeded NumPy synthetic heavy-tailed and fast-decay matrix experiment; compare rank-restricted float, SVD binary factors, random orthogonal rotation and Joint-ITQ at equal *actual* storage including scale and residual. Report normalized Frobenius error, spectral energy, reconstruction and random-input output error. Confirm product invariance before binarization. Repeat multiple seeds. Keep experiments outside adapters.
2. **Packed small model first:** reviewed, pinned GeniusDevam patch (CPU build default, llama.cpp submodule `6aee50801d091f78b3baacd505f5e95d8e8f6838`). Use downloadable 131 MB GGUF; card SHA256 `32b4d986f6738a6a985eed80eaeece31a788876b0caa46aea5d2fa59468c2245`; verify SHA256, build tests, local-only invocation, then compare Qwen3-0.6B Q2_K and similar-size SmolLM2-135M. It is a plain-text model; use passthrough template, not chat instructions.
3. **8B checkpoint:** pin full HF revision, audit Samsung code and model file schema, use LittleBitModel/eval.py reference (no unreviewed trust_remote_code). On sufficient memory, evaluate a bounded subset first: `python eval.py --model_id LittleBitLLM/littlebit-qwen3-8b-0.55bpw --seqlen 2048 --ppl_task wikitext2 --zeroshot_task arc_easy,arc_challenge,piqa`. Verify CLI and dataset flags at pinned revision; full run requires explicit approval. Convert via the reviewed community converter (F16 embeddings as reference, Q4_K_M embeddings/head for compact variant); validate packed CPU logits within predeclared dtype tolerance on fixed inputs, then GPU. Use same seed and sampling, no automatic tool actions.
4. **Hardware ladder:** local x86 CPU first, short contexts and batch one; GTX 1060 6 GB (Pascal) only if supported by chosen runtime/build; no BF16 assumption, no guaranteed support from newer CUDA wheels/kernels. RTX 3060 (Ampere) is next CUDA test, check actual VRAM and WSL driver/toolkit first; use employer hardware only with permission. L4/T4/A100 Colab only after local test is blocked and authorized quota/deadline are set; T4/Pascal need compatible precision/kernel checks. A 2.97 GB checkpoint may load into much larger runtime tensors. Record RSS, peak VRAM, KV cache and long-context scaling (512/2048/4096), batch, disk size, load time, TTFT, prompt and generation tok/s, energy if available, and weighted task correctness. No silent paid fallback or training.
5. **Compare by actual size and by base model**: Qwen3-8B FP16/BF16 where possible, same-base Q4_K_M, Qwen3-1.7B Q4_K_M at near-equal bytes, small dedicated classifiers and deterministic rules. Evaluate held-out domain tasks (balanced and randomized answer positions, explicit abstain) plus PPL/zero-shot; preserve identical templates, data splits and evaluator version. Test schema validation, exact field extraction, classification F1, false routing and abstention; no private data. Include cost per correct output, p50/p95 latency, failure modes and confidence intervals.
6. **Gate:** accept a workload only if it beats or gives a measured resource/quality tradeoff over a conventional smaller baseline. Predefine task-specific accuracy and abstention floors before evaluation. For multiple microreasoners, compare against one stronger model under equal aggregate memory/latency. Stop early if no meaningful benefit. Do not treat an attached tool call as proof of execution. Training is out of scope until inference/quality gates justify a separately authorized budget.

### Workload suitability (hypotheses only)

| Workload | Candidate and gate |
|---|---|
| Memory routing / log tagging / intent classes | 8B as frozen candidate with label-constrained output; compare simple classifier and small Q4 model; require held-out F1, false-route and abstention limits. |
| Structured fields / lightweight semantic indexing | 8B extraction only with schema checks, verification and escalation; no silent edits of persistent memory. Prefer dedicated embedding models for similarity. |
| Edge runtime / Coding Lab | 0.6B for offline CPU portability, bitpacking, cache/memory and low-rank binary kernels; compare reference versus Q1_0. |
| Suzy / Sera auxiliary cognition | Test on isolated sanitized workloads, not sovereign reasoning, persona, unrestricted agent tools or safety-critical decisions. |
| RVI | Exploratory probe alignment and functional continuity after compression; compare base and compressed hidden-state distributions, recalibrate probes, require held-out generalization. |

## Reproducibility and licensing

Record source revisions, full hashes, runtime and compiler versions, hardware, dtype, dataset/evaluation details, seeds, errors, actual memory and time, cost authorization and run artifacts under the existing Mero Compute contracts. No large checkpoints or generated outputs in Git. No remote allocations without explicit budgets, teardown and reconciliation. No commercial deployment of the official CC BY-NC 4.0 implementation or the 8B checkpoint absent separate permission; base licenses also apply. The 0.6B card declares Apache 2.0; review trainer/runtime and derivation licenses separately rather than generalizing that declaration to upstream code. Inspect third-party code and avoid granting tool privileges; only public/synthetic fixtures.

Sources: [LittleBit original, NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a917c1d57088897beba47f96b4fd7f3c-Abstract-Conference.html), [LittleBit-2 ICML 2026](https://proceedings.mlr.press/v306/lee26y.html), [reference code](https://github.com/SamsungLabs/LittleBit), model cards, runtime discussions and bug reports linked above. No benchmarks have been reproduced by Mero Compute yet.
