# Conservative cost estimate (Lambda $400 credit)

Assumptions:
- Lambda/H100 approximate on-demand price (public listing example): $2.5 - $6.0 / GPU-hr depending on region and GPU class. (Use cheaper A100/spot where possible.)

Planned experiments:
- LoRA 1.3B short run: ~3-6 GPU-hrs => ~$15 - $36
- QLoRA 3B medium run: ~10-30 GPU-hrs => ~$25 - $180
- Additional evaluation / distillation runs: ~10-20 GPU-hrs => ~$25 - $120

Conservative allocation (from $400):
- PEFT training budget: $280
- Eval & extra runs: $70
- Buffer / spot opportunities: $50

This budget comfortably allows 2-3 PEFT experiments (1.3B & 3B) and extensive evaluation. If you choose to use cheaper GPUs or spot instances, your effective hours increase.

**Important:** always run a tiny sanity job to measure actual GPU-hours before starting large sweeps.
