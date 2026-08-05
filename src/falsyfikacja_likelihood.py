#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
falsyfikacja_likelihood.py
==========================
POPRAWKA #5 — podpięcie testu falsyfikacji pod wnioskowanie bayesowskie
z PŁASKIMI priors fizycznymi i danymi 2025/2026.

Różnice względem src/bayesian_mcmc_analysis.py (stare podejście):
  * STARE priors były GAUSSOWSKIE wyśrodkowane na wartościach modelu
    (alpha_att ~ 3.75±0.3, CF ~ 0.738±0.05, log10 M_SUSY ~ 3.7±0.5) → próbka
    "bayesowska" była kołowa (sampler znajdował szczyt we własnym priorze).
  * NOWE priors: PŁASKIE fizyczne (log-uniform M_SUSY, uniform α_att, CF).
  * NOWA likelihood: dane 2025/2026 z tests/test_falsyfikacji.py:
      n_s = 0.9648 ± 0.0040 (Planck PR4 + DESI DR1 2026)
      r < 0.032 (95% CL, PR4+BK+BAO)
      sin²θ_W(GUT) = 0.375 ± 0.005 (cel GUT)
      τ_p > 2.4e34 lat (Super-K 2025)
      m_g̃ > 2.4 TeV (LHC Run 2)  — z POPRAWIONĄ relacją RGE (remedia_obliczenia)
      BR(μ→eγ) < 1.5e-13 (MEG-II 2025) — twardy warunek, KLUCZOWY
      sin²θ13 = 0.0220 ± 0.0007 (stała predykcja modelu — ujawnia deficyt modelu)
  * η_B: WYŁĄCZONE z likelihood (predykcja bazowa 1.4e-21 jest wykluczona;
    remedium rezonansowe — szkielet w remedia_obliczenia.epsilon_resonant,
    do policzenia z widmem N_R). Notatka w raporcie.

Uruchomienie (wymaga emcee):
    python scripts/falsyfikacja_bayes.py
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

try:
    import emcee
    EMCEE_AVAILABLE = True
except ImportError:
    EMCEE_AVAILABLE = False

try:
    from numerical_rge_solver import NumericalRGESolver
    from mukhanov_sasaki_solver import MukhanovSasakiSolver
    NUMERICAL = True
except Exception:
    NUMERICAL = False

from remedia_obliczenia import m_gluino, br_mueg, theta13_bazowe, SIN2_TH13_SIGMA

# =====================================================================
#  DANE 2025/2026 (stan: sierpień 2026)
# =====================================================================
DANE_2026 = {
    'n_s': (0.9648, 0.0040),        # Planck PR4 + DESI DR1 (arXiv:2512.17865)
    'r_limit': 0.032,               # 95% CL (Tristram 2022)
    'sin2_theta_W': (0.3750, 0.0050),  # cel GUT 3/8 (solver daje 0.3779)
    'tau_p_limit': 2.4e34,          # Super-K 2025 (lat)
    'm_gluino_limit': 2400.0,       # LHC Run 2 (GeV)
    'br_mueg_limit': 1.5e-13,       # MEG-II 2025 (90% CL)
    'sin2_th13': (0.0220, 0.0007),  # NuFIT
}

# Zakresy priors (płaskie, fizyczne)
PRIORS = {
    'M_SUSY': (1e3, 3e4),   # log-uniform [GeV]
    'alpha_att': (1.0, 8.0),  # uniform
    'CF': (0.5, 0.95),      # uniform
}

TH13_MODEL = theta13_bazowe()   # stała predykcja modelu (0.0078)


class Falsyfikacja2026Likelihood:
    """Likelihood z płaskimi priors + dane 2026. Parametry: [M_SUSY, alpha_att, CF]."""

    def __init__(self, use_exact=False):
        self.use_exact = use_exact and NUMERICAL

    # -----------------------------------------------------------------
    #  MODEL
    # -----------------------------------------------------------------
    def _model(self, M_SUSY, alpha_att, CF):
        N_eff = 60.0 * (CF / 0.738)
        n_s = 1.0 - 2.0 / N_eff - 0.0036 * (alpha_att / 3.75)
        r = 12.0 * alpha_att / (N_eff ** 2)
        sin2 = 0.3779 - 0.0012 * math.log(M_SUSY / 5000.0)
        M_GUT = 1.03e16 * ((M_SUSY / 5000.0) ** 0.015)
        tau_p = 4.0e36 * ((CF / 0.738) ** 2) * ((M_GUT / 2.0e16) ** 4)
        m_g = m_gluino(M_SUSY)                  # POPRAWKA #4: relacja RGE
        br = br_mueg(M_SUSY)                    # LFV (skalowanie M_SUSY⁻⁴)
        return dict(n_s=n_s, r=r, sin2=sin2, tau_p=tau_p,
                    m_gluino=m_g, br_mueg=br, theta13=TH13_MODEL)

    # -----------------------------------------------------------------
    #  PRIORS (płaskie)
    # -----------------------------------------------------------------
    def log_prior(self, params):
        M_SUSY, alpha_att, CF = params
        lo_M, hi_M = PRIORS['M_SUSY']
        if not (lo_M < M_SUSY < hi_M):
            return -np.inf
        if not (PRIORS['alpha_att'][0] < alpha_att < PRIORS['alpha_att'][1]):
            return -np.inf
        if not (PRIORS['CF'][0] < CF < PRIORS['CF'][1]):
            return -np.inf
        return -math.log(M_SUSY)   # log-uniform (Jeffreys) na skalę

    # -----------------------------------------------------------------
    #  LIKELIHOOD
    # -----------------------------------------------------------------
    def log_likelihood(self, params):
        M_SUSY, alpha_att, CF = params
        m = self._model(M_SUSY, alpha_att, CF)
        ll = 0.0

        # n_s (gauss)
        o, e = DANE_2026['n_s']
        ll += -0.5 * ((o - m['n_s']) / e) ** 2

        # sin²θ_W(GUT) (gauss, cel 3/8)
        o, e = DANE_2026['sin2_theta_W']
        ll += -0.5 * ((o - m['sin2']) / e) ** 2

        # r — limit (kara miękka)
        if m['r'] > DANE_2026['r_limit']:
            ll += -50.0 * ((m['r'] - DANE_2026['r_limit']) / 0.001) ** 2

        # τ_p — limit (kara twarda)
        if m['tau_p'] < DANE_2026['tau_p_limit']:
            return -np.inf

        # m_g̃ — limit (kara twarda, z poprawną relacją RGE)
        if m['m_gluino'] < DANE_2026['m_gluino_limit']:
            return -np.inf

        # BR(μ→eγ) — twardy limit MEG-II 2025 (KLUCZOWY warunek z testu 4.1)
        if m['br_mueg'] > DANE_2026['br_mueg_limit']:
            return -np.inf

        # sin²θ13 — stała predykcja modelu; kara gaussowska (deficyt modelu, stały)
        o, e = DANE_2026['sin2_th13']
        ll += -0.5 * ((o - m['theta13']) / e) ** 2

        return ll

    def log_probability(self, params):
        lp = self.log_prior(params)
        if not np.isfinite(lp):
            return -np.inf
        return lp + self.log_likelihood(params)

    # -----------------------------------------------------------------
    #  MCMC
    # -----------------------------------------------------------------
    def run_mcmc(self, n_walkers=48, n_steps=1200, burnin=300, seed=42):
        if not EMCEE_AVAILABLE:
            raise ImportError("emcee wymagane: pip install emcee")

        np.random.seed(seed)
        # start: rozproszone losowo w obrębie priors
        lo_M, hi_M = PRIORS['M_SUSY']
        pos = np.array([
            np.exp(np.random.uniform(math.log(lo_M), math.log(hi_M), n_walkers)),
            np.random.uniform(PRIORS['alpha_att'][0], PRIORS['alpha_att'][1], n_walkers),
            np.random.uniform(PRIORS['CF'][0], PRIORS['CF'][1], n_walkers),
        ]).T

        sampler = emcee.EnsembleSampler(n_walkers, 3, self.log_probability)
        sampler.run_mcmc(pos, n_steps, progress=False)

        flat = sampler.get_chain(discard=burnin, flat=True)
        lnprob = sampler.get_log_prob(discard=burnin, flat=True)
        live = np.isfinite(lnprob)

        wyn = {}
        names = ['M_SUSY_GeV', 'alpha_attractor', 'Causal_Fraction_CF']
        for i, name in enumerate(names):
            x = flat[:, i]
            wyn[name] = {
                'median': float(np.median(x)),
                'p16': float(np.percentile(x, 16)),
                'p84': float(np.percentile(x, 84)),
            }
        wyn['n_total'] = len(flat)
        wyn['n_zywych'] = int(live.sum())
        wyn['frakcja_zycia'] = float(live.mean())
        if live.any():
            best = flat[np.argmax(lnprob)]
            wyn['best_fit'] = {n: float(best[i]) for i, n in enumerate(names)}
            wyn['best_obs'] = self._model(*best)
        else:
            wyn['best_fit'] = None
            wyn['best_obs'] = None
        wyn['theta13_model'] = TH13_MODEL
        return sampler, wyn


def werdykt(wyn):
    """Tekstowy werdykt na podstawie wyników MCMC."""
    w = []
    if wyn['n_zywych'] == 0:
        w.append("❌ ŻADEN punkt przestrzeni parametrów nie przeżywa wszystkich warunków 2026 "
                 "(twarde limity: BR(μ→eγ), m_g̃, τ_p). Model w tej formie ODRZUCONY.")
        return "\n".join(w)
    w.append(f"✅ {wyn['n_zywych']}/{wyn['n_total']} próbek przeżywa wszystkie warunki 2026 "
             f"({wyn['frakcja_zycia']:.1%}).")
    w.append(f"   M_SUSY: {wyn['M_SUSY_GeV']['median']:.0f} GeV "
             f"[{wyn['M_SUSY_GeV']['p16']:.0f}, {wyn['M_SUSY_GeV']['p84']:.0f}]")
    if wyn['best_obs']:
        o = wyn['best_obs']
        w.append(f"   Best-fit: M_SUSY={wyn['best_fit']['M_SUSY_GeV']:.0f} GeV, "
                 f"α={wyn['best_fit']['alpha_attractor']:.2f}, CF={wyn['best_fit']['Causal_Fraction_CF']:.3f}")
        w.append(f"   Obserwable best-fit: n_s={o['n_s']:.4f}, r={o['r']:.4f}, "
                 f"sin²θW={o['sin2']:.4f}, m_g̃={o['m_gluino']:.0f} GeV, "
                 f"BR(μ→eγ)={o['br_mueg']:.1e}")
    w.append(f"   ⚠️ θ13: model daje {wyn['theta13_model']:.4f} vs 0.0220 — stały deficyt "
             f"({abs(wyn['theta13_model'] - 0.0220)/0.0007:.0f}σ), niezależny od parametrów fitowanych.")
    w.append(f"   ⚠️ η_B: wyłączone z likelihood (predykcja bazowa wykluczona; "
             f"remedium rezonansowe — patrz remedia_obliczenia.epsilon_resonant).")
    return "\n".join(w)


if __name__ == "__main__":
    L = Falsyfikacja2026Likelihood(use_exact=False)
    print("=" * 72)
    print(" FALSYFIKACJA BAYESOWSKA 2026 — płaskie priors, dane 2025/2026")
    print("=" * 72)
    print(f"  Predykcja θ13 modelu: {TH13_MODEL:.4f} (stała)")
    print(f"  η_B: wyłączone (notatka w werdykcie)")
    print()
    if not EMCEE_AVAILABLE:
        print("  [brak emcee — zainstaluj: pip install emcee]")
    else:
        s, w = L.run_mcmc()
        print(werdykt(w))
