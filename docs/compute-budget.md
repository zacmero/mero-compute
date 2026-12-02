# Compute budget and capacity expansion

Planning snapshot: 2026-12-02. Rates and quotas vary; verify in each account and record actual usage. Do not represent these estimates as guarantees or additive entitlements without account validation.

## Google AI Pro / Colab

The planning allowance is 200 compute units (CU) per month for an eligible paid Google AI Pro plan. Check the live balance and recurrence date. The [Colab FAQ](https://research.google.com/colaboratory/faq.html) explains eligibility, shared balance for stacked native Colab subscriptions, and resource limits. [Official CLI](https://github.com/googlecolab/google-colab-cli) supports T4, L4, G4, A100, H100 and TPU requests, subject to capacity.

| Accelerator | Memory | Reported planning CU/hour | Hours from 200 CU |
|---|---:|---:|---:|
| T4 | 16 GB | 1.07–1.19 | 168–187 |
| L4 | 24 GB | 1.54–1.94 | 103–130 |
| A100 | 40 GB | 5.3–7 | 29–38 |
| A100 | 80 GB | 6.77–8.88 | 23–30 |
| RTX PRO 6000 Blackwell / G4 | 96 GB | 10.05 | 19.9 |
| H100 | 80 GB | 18.05 | 11.1 |
| TPU v5e-1 | 16 GB HBM | 2.92 | 68.5 |
| TPU v6e-1 | 32 GB HBM | 4.08 | 49.0 |

These are previously reported observations, not official fixed tariffs. G4/H100 numbers are from the [community experiment](https://github.com/alesha-pro/tools/tree/main/colab-g4-glm53); other figures are provisional estimates pending direct measurement. A100 memory variant may not be selectable. Record real hardware and actual balance deltas including setup. Use free-tier policies after paid units are exhausted; resource availability and access may be reduced. Native Colab subscriptions and additional units are optional; do not purchase before testing existing allowance.

Example allocation at conservative planning rates: 6 G4 hours (60.3 CU), 50 L4 hours (97 CU), 20 T4 hours (23.8 CU), total 181.1 CU, leaving 18.9 CU. Choose workload-appropriate hardware and batch setup-intensive jobs. Do not keep sessions idle.

## Google Cloud developer benefit

Investigate the separate USD 10 monthly Google Cloud developer credit offered to eligible Google AI Pro subscribers via the [Google Developer Program benefits](https://developers.google.com/profile/benefits). Activate and verify the actual grant, expiration (reported one year after issuance), billing account and eligible SKUs before using it. Do not assume it is automatically activated or covers all charges.

[Published Spot VM pricing examples](https://cloud.google.com/spot-vms/pricing):

| Machine / accelerator | Example USD/hour | Hours from USD 10 |
|---|---:|---:|
| g2-standard-4 / L4 24 GB | 0.403 | 24.8 |
| a2-highgpu-1g / A100 40 GB | 2.12 | 4.7 |
| g4-standard-48 / RTX PRO 6000 96 GB | 1.72 | 5.8 |

Region, quota, capacity, disk, IP, network egress, taxes and other costs vary. Spot VMs can be interrupted; ordinary on-demand VMs are better suited to persistent services but may cost substantially more. Use explicit opt-in, project billing controls, checkpointing, resource cleanup and reconciliation. Budget alerts alone are not hard caps.

## Kaggle

[Kaggle GPU guidance](https://www.kaggle.com/page/GPU-tips-and-tricks) describes up to 30 GPU hours/week (roughly 120 over four weeks), with P100 among the available hardware. [Floating quota announcement](https://www.kaggle.com/discussions/product-feedback/173129) explains variation with demand. Check the notebook/account quota; T4 and TPU availability can vary. Use batch training, data processing and reproducible experiments, not public inference API hosting.

Additional opportunity: [Kaggle notebook documentation](https://www.kaggle.com/docs/notebooks) describes an experimental promotion for linked eligible native Colab Pro/Pro+ accounts: 15/30 extra GPU hours per week respectively, without consuming Colab CU. Verify whether an AI Pro entitlement qualifies; do not assume it does, and do not subscribe solely for an unverified promotion. This is temporary and subject to change.

## RunPod and future providers

[RunPod docs](https://docs.runpod.io/) cover Pods and serverless compute. Add separate adapters if lifecycle semantics differ. Compare effective cost per completed experiment including cold starts, storage, transfer, interruption and idle time, not just hourly pricing. Require explicit paid authorization.

## Measurement

Track each provider independently; never add CU to USD or treat all GPU hours as equivalent. Combined capacity above 200 GPU hours/month is a scenario, not a promised entitlement. First measure baseline and use existing grants; then evaluate whether paid expansion is worthwhile.
