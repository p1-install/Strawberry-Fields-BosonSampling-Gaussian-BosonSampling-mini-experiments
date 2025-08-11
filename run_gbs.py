#!/usr/bin/env python3
import argparse
import numpy as np
import time
import os

def main():
    parser = argparse.ArgumentParser(description='GBS sampler (Strawberry Fields)')
    parser.add_argument('--modes', type=int, default=4, help='Number of modes (ex: 4)')
    parser.add_argument('--squeezing', type=float, default=0.5, help='Squeezing parameter (r)')
    parser.add_argument('--shots', type=int, default=1000, help='Number of samples')
    parser.add_argument('--cutoff', type=int, default=6, help='Fock Cutoff (max photons per mode)')
    parser.add_argument('--out', type=str, default='samples.npz', help='Output file (.npz)')
    args = parser.parse_args()

    try:
        import strawberryfields as sf
        from strawberryfields.ops import Squeezed, Interferometer, MeasureFock
        from strawberryfields.backends.fockbackend import FockBackend
    except Exception as e:
        print("ERROR: Strawberry Fields not found or failed to import.")
        print("Install with: pip install strawberryfields")
        raise

    modes = args.modes
    cutoff = args.cutoff
    shots = args.shots
    r = args.squeezing

    prog = sf.Program(modes)
    eng = sf.Engine('fock', backend_options={'cutoff_dim': cutoff})

    with prog.context as q:
        for i in range(modes):
            Squeezed(r) | q[i]
        MeasureFock() | q

    print(f"Executando GBS: modos={modes}, squeezing={r}, shots={shots}, cutoff={cutoff}")
    start = time.time()

    samples = []
    for _ in range(shots):
        result = eng.run(prog)
        try:
            samp = result.samples[0]
        except Exception:

            samp = np.array([int(result.state.fock_prob([1]*modes))])  
        samples.append(samp)
    samples = np.vstack(samples)
    elapsed = time.time() - start
    print(f"Concluído em {elapsed:.2f}s — salvando {len(samples)} amostras em {args.out}")
    np.savez_compressed(args.out, samples=samples, modes=modes, squeezing=r, cutoff=cutoff, shots=shots, elapsed=elapsed)

if __name__ == '__main__':
    main()
