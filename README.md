# GBS Mini — Gaussian BosonSampling

**TL;DR:** I implemented a minimal scaffold — 3 files, to run **GBS in a photonic simulator** and analyze the samples. Start small (4–6 modes). These files don't execute anything here; they're the template. You need to install `strawberryfields`, `thewalrus`, `numpy`, `matplotlib` and run locally or in a container.

## Results (demo)
This release includes synthetic demo results for a 4-mode GBS pipeline (not hardware):
- **Modes:** 4
- **Squeezing r:** 0.8
- **Shots:** 2000
- **Unique outcomes:** see `gbs_results/report_mode4.json`
- **KL (empirical vs approx product-Poisson model):** see `gbs_results/report_mode4.json`

![Top outcomes](./gbs_results/top_outcomes_mode4.png)

## What's here
- `run_gbs.py` — generates GBS samples with Strawberry Fields (Fock simulator) and saves them in `.npz`.
- `analyze.py` — analyzes the samples: attempts to calculate theoretical probabilities with The Walrus (hafnian) and generates metrics/plots.
- `README.md` — this file.

## Requirements
```bash
pip install strawberryfields thewalrus numpy matplotlib
```
Recommended: Use a virtual environment or Docker.

## Usage Example
1. Generate samples (4 modes, 2000 samples):
```bash
python run_gbs.py --modes 4 --squeezing 0.8 --shots 2000 --out samples_mode4.npz
```
2. Analyze:
```bash
python analyze.py --in samples_mode4.npz --out report_mode4
```

## License
MIT — use as you wish.
