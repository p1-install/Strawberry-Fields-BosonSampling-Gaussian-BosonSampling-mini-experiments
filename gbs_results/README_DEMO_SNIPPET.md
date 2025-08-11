# GBS Mini — Demo Results (4 modes)

**Quick summary:** I generated **synthetic samples** for a demo — 4 modes, r = 0.8, mean photons per mode ≈ 0.7887, 2000 shots. These are **not** hardware results — they were produced by an approximate classical model (independent Poisson per mode) so you have a reproducible dataset and ready-made visuals for the repo.

## Files generated

* `samples_mode4.npz` — contains arrays: `samples` (N×4), `modes`, `squeezing`, `shots`, `cutoff`, `seed`.
* `report_mode4.json` — JSON report with metrics (KL between empirical and approximate model) and top outcomes.
* `top_outcomes_mode4.png` — plot of the top-10 outcomes from the samples.

## How to present this in the repo README

1. **TL;DR / Abstract (1–2 lines):** say the repo implements a GBS experimental/simulation pipeline and that the included results are **synthetic demo data** used to validate the pipeline.
   Example: “GBS pipeline (Strawberry Fields + analysis). This release includes synthetic 4-mode samples (2000 shots) and a demo analysis.”

2. **Method (short):** list parameters — modes, squeezing r, shots, cutoff, seed — and be explicit: “samples generated with an approximate classical model (independent Poisson per mode) — not hardware.”

3. **Results (numbers):** show the KL value and the top outcome counts (from the JSON). Display `top_outcomes_mode4.png` in the README.

4. **Reproducibility:** provide exact commands to reproduce:

```bash
python run_gbs.py --modes 4 --squeezing 0.8 --shots 2000 --out samples_mode4.npz
python analyze.py --in samples_mode4.npz --out report_mode4
```

5. **Next steps / TODOs:** list what’s needed to make this “real GBS”: integrate The Walrus for hafnian calculations, run on a photonic backend (Xanadu / Strawberry Fields cloud), model losses and detector inefficiencies, and apply GBS to a practical problem (e.g., dense-subgraph detection).

6. **Badge / CI (optional):** mention a lightweight CI job that runs a quick smoke test (e.g., 100 shots) to ensure `run_gbs.py` executes.

## Suggested README snippet (copy/paste)

```markdown
## Results (demo)
This release includes synthetic demo results for a 4-mode GBS pipeline (not hardware):
- **Modes:** 4
- **Squeezing r:** 0.8
- **Shots:** 2000
- **Unique outcomes:** 219
- **KL (empirical vs approx product-Poisson model):** 0.0597

![Top outcomes](./gbs_results/top_outcomes_mode4.png)
```

## Files created in `/mnt/data/gbs_results_demo`

* `samples_mode4.npz`
* `report_mode4.json`
* `top_outcomes_mode4.png`
