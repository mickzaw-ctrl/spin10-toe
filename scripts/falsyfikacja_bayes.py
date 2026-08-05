#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
falsyfikacja_bayes.py
=====================
POPRAWKA #5 — bayesowska weryfikacja falsyfikacji Spin(10) ToE.

Uruchamia MCMC (emcee) z PŁASKIMI priors fizycznymi i danymi 2025/2026
(patrz src/falsyfikacja_likelihood.py), drukuje posteriors i werdykt:
czy jakikolwiek region przestrzeni parametrów przeżywa wszystkie twarde
limity (BR(μ→eγ) MEG-II 2025, m_g̃ LHC, τ_p Super-K, r BICEP/PR4).

Porównanie z starym podejściem (src/bayesian_mcmc_analysis.py):
  STARE: priors gaussowskie wyśrodkowane na wartościach modelu (kołowe),
         brak LFV i θ13 w likelihood, m_gluino = 2.125·M_SUSY.
  NOWE:  płaskie priors, pełne dane 2026, m_gluino z relacji RGE (#4).

Uruchomienie:
    pip install -r requirements.txt   (wymaga emcee)
    python scripts/falsyfikacja_bayes.py
    python scripts/falsyfikacja_bayes.py --n-walkers 64 --n-steps 2000
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


def main():
    ap = argparse.ArgumentParser(description="Bayesowska falsyfikacja Spin(10) ToE (dane 2026)")
    ap.add_argument("--n-walkers", type=int, default=48)
    ap.add_argument("--n-steps", type=int, default=1200)
    ap.add_argument("--burnin", type=int, default=300)
    ap.add_argument("--exact", action="store_true", help="użyj pełnych solverów numerycznych (wolne)")
    args = ap.parse_args()

    from falsyfikacja_likelihood import Falsyfikacja2026Likelihood, werdykt, DANE_2026

    print("=" * 72)
    print(" FALSYFIKACJA BAYESOWSKA 2026 — Spin(10) ToE vs dane 2025/2026")
    print("=" * 72)
    print("  Płaskie priors: M_SUSY log-uniform [1e3, 3e4] GeV, α_att uniform [1, 8], CF uniform [0.5, 0.95]")
    print("  Dane 2026:")
    for k, v in DANE_2026.items():
        print(f"    {k:<16}: {v}")
    print()

    L = Falsyfikacja2026Likelihood(use_exact=args.exact)
    try:
        s, wyn = L.run_mcmc(n_walkers=args.n_walkers, n_steps=args.n_steps, burnin=args.burnin)
    except ImportError as e:
        print(f"  ❌ {e}")
        sys.exit(1)

    print("=" * 72)
    print(" POSTERIORS (po burnin)")
    print("=" * 72)
    for name in ['M_SUSY_GeV', 'alpha_attractor', 'Causal_Fraction_CF']:
        v = wyn[name]
        print(f"  {name:<20}: median {v['median']:>12.3f}  [p16={v['p16']:.3f}, p84={v['p84']:.3f}]")

    print()
    print("=" * 72)
    print(" WERDYKT")
    print("=" * 72)
    print(werdykt(wyn))
    print("=" * 72)
    print("  Porównanie ze STARYM MCMC (bayesian_mcmc_analysis.py):")
    print("    - stare priors gaussowskie → wynik przesądzony przez prior (kołowość)")
    print("    - brak twardych warunków LFV/θ13 w starej likelihood")
    print("    - m_gluino = 2.125·M_SUSY zamiast relacji RGE (R≈3.09)")
    print("=" * 72)


if __name__ == "__main__":
    main()
