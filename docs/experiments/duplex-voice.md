# Experiment 001 — Suzy full-duplex voice

## Research question

Can a small duplex speech model listen while speaking, handle barge-in naturally and deliver low-latency speech while preserving Suzy's existing reasoning, memory and intentionality?

Candidate: [Haru-4B](https://huggingface.co/higurashi-ai/Haru-4B). This is a candidate, not yet a verified implementation. Review model card, license, sample rate, streaming APIs, codec, dependencies, precision and GPU requirements before allocation. L4 24 GB is the first candidate; T4 16 GB is conditional on VRAM and supported kernels (older Turing lacks native BF16). Larger GPUs only if evidence requires it.

## Architecture hypothesis

Microphone / VAD / echo cancellation -> streaming duplex voice adapter <-> session coordinator <-> Suzy's existing Mero Protocol pipeline -> audio output.

The duplex model may handle rapid acoustic timing, turn signals and speech rendering; Suzy remains the source of semantic intent, memory, tool calls and decisions. A speech model that generates its own replies cannot simply be assumed to accept external semantic control. Test controllability explicitly; if unavailable, investigate separate streaming ASR/TTS or another duplex architecture. Do not let the voice component invent commitments or actions. Barge-in cancels stale audio and signals Suzy through existing interaction semantics; it does not silently erase cognitive state.

## Staged test

1. Local microphone loop and synthetic overlapping audio; measure capture/playback baseline and echo.
2. On L4, run model-native demonstration with pinned revision and environment. Record setup, real GPU, memory and throughput; test simultaneous inbound and outbound audio using non-private samples.
3. Test interruption, short pauses, backchannels, noise and overlapping speech; capture timestamps for input, speech start, interruption and output stop. Assess whether model actually processes input while emitting output, not just rapid turn switching.
4. Test external semantic conditioning with a deterministic mock reasoning service, then a sanitized Suzy context if the model supports it. Do not transmit private memories/voice recordings by default.
5. If provider terms permit, test a temporary authenticated streaming session; otherwise use prerecorded batch replay in Colab and move interactive testing to local hardware or a properly authorized VM. Never expose unauthenticated audio or model endpoints.
6. Compare local GTX 1060 6 GB feasibility with measured peak memory and kernel compatibility; consider quantization, CPU/offload or a smaller model. No expectation that a 4B model automatically fits.
7. Retrieve logs and metrics, release GPU, confirm termination and record compute-unit delta. Iterate only after reviewing results.

## Metrics and proposed acceptance targets

| Metric | Initial hypothesis / target |
|---|---|
| Speech onset latency | p50/p95; target p50 under 500 ms for simple acoustic responses, separate reasoning latency |
| Barge-in to playback stop | target p95 under 250 ms |
| True overlapping listening/speaking | Demonstrate with time-aligned input and output |
| Real-time factor | below 1 for sustained audio processing |
| Semantic control | No fabricated commitments; demonstrate faithful external intent in scripted tests |
| Resource use | peak VRAM, RAM, setup time, CU, throughput |
| Robustness | no stuck playback, stale response or lost cancellation on network failure |

Targets are provisional, not measured guarantees. Measure end-to-end network latency separately and report sample sizes. Compare with sequential ASR -> LLM -> TTS baseline. Store only consented/synthetic audio and anonymized results; record revision, seeds, hardware and environment. If a model cannot expose suitable control hooks, document that failure rather than replacing Suzy's reasoning core.
