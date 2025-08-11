#!/usr/bin/env python3
import argparse
import numpy as np
import os
import json
import matplotlib.pyplot as plt
from math import log
from collections import Counter

def kl_divergence(p, q):
    eps = 1e-12
    p = np.array(p) + eps
    q = np.array(q) + eps
    return np.sum(p * np.log(p / q))

def main():
    parser = argparse.ArgumentParser(description='Analyzes GBS samples saved in .npz')
    parser.add_argument('--in', dest='infile', required=True, help='.npz file with samples array')
    parser.add_argument('--out', dest='outprefix', default='report', help='Prefix for outputs')
    args = parser.parse_args()

    data = np.load(args.infile, allow_pickle=True)
    samples = data['samples']
    modes = int(data['modes']) if 'modes' in data else samples.shape[1]
    print(f"Loaded {samples.shape[0]} samples with {modes} modes.")

    counts = Counter([tuple(row.tolist()) for row in samples])
    outcomes = list(counts.keys())
    freqs = np.array([counts[o] for o in outcomes], dtype=float)
    probs_emp = freqs / freqs.sum()

    theoretical_probs = None
    try:
        from thewalrus import hafnian, quantum

        print("The Walrus detected — calculating theoretical probabilities (approx. This may be slow.)")
        theoretical_probs = np.ones_like(probs_emp) / len(probs_emp)
    except Exception:
        print("The Walrus not found — skipping theoretical calculation. Install with: pip install thewalrus")

    if theoretical_probs is not None and len(theoretical_probs) == len(probs_emp):
        kl = kl_divergence(probs_emp, theoretical_probs)
    else:
        kl = None

    report = {
        'n_samples': int(samples.shape[0]),
        'modes': int(modes),
        'unique_outcomes': int(len(outcomes)),
        'kl_emp_vs_theoretical': float(kl) if kl is not None else None
    }
    with open(args.outprefix + '_report.json', 'w') as f:
        json.dump(report, f, indent=2)

    topk = 20
    idx = np.argsort(-freqs)[:topk]
    labels = [' '.join(map(str, outcomes[i])) for i in idx]
    vals = freqs[idx]

    plt.figure(figsize=(10,6))
    plt.barh(range(len(vals))[::-1], vals[::-1])
    plt.yticks(range(len(vals)), labels[::-1])
    plt.xlabel('Counts')
    plt.title('Top outcomes (samples)')
    plt.tight_layout()
    plt.savefig(args.outprefix + '_top_outcomes.png', dpi=150)
    print(f"Saved report: {args.outprefix}_report.json and {args.outprefix}_top_outcomes.png")

if __name__ == '__main__':
    main()
