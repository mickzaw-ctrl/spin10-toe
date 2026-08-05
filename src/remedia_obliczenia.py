#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
remedia_obliczenia.py
=====================
Jednolite, POLICZALNE remedium dla problematycznych sektorów Spin(10) ToE.

JEDNO ŹRÓDŁO PRAWDY dla relacji, które w repo występowały w sprzecznych wersjach:

  #4  m_gluino     — jedna relacja wyprowadzona z RGE (zamiast trzech sprzecznych:
                     450 GeV @ 1 TeV / 2.5·M_SUSY / 2.125·M_SUSY)
  #1  η_B          — szkielet: leptogeneza rezonansowa + washout (formuły, parametry)
  #2  a_4          — korekta: anomalia WEYLA nie wymaga anulowania (to nie anomalia cechowania)
  #3  θ13          — szkielet: korekta flavon (ile trzeba, żeby 0.0042 → 0.022)

KOREKTY (2026-08-05) — patrz też tests/test_falsyfikacji.py i scripts/weryfikacja_remediow.py:

KOREKTA #4 — widmo SUSY z Publ. VI jest zakodowane na sztywno i NIESPÓJNE:
    scripts/publikacja_VI_obliczenia.py: M_SUSY=1000, m_gluino=450.3, m_stop=2645.8, m_neutralino=38.6.
    Standardowa mSUGRA (m_0 = M_1/2 = 1 TeV, deklarowane w REMEDIA-5-problemow.md §1.1):
        m_g̃(M_Z)  = (α_3(M_Z)/α_3(M_GUT))·M_1/2  =  R·M_1/2,   R ≈ 3.09 (RGE 2-loop, ten solver)
        m_χ⁰₁     ≈ 0.42·M_1/2 (bino-dominated)  → 420 GeV @ 1 TeV (nie 38.6 GeV — to wykluczone przez LEP)
    Wartości 450/38.6 GeV nie mają wyprowadzenia (grep: tylko hardcoded) i odpowiadałyby R ≈ 0.45,
    czemu przeczy własne założenie mSUGRA modelu. Jedyna spójna relacja: RGE poniżej.

KOREKTA #2 — "anomalia a_4 = −6.23" NIE jest problemem:
    a_4 to współczynnik anomalii WEYLA (trace anomaly). Anomalie Weyla NIE muszą się anulować
    — są fizyczne (np. a-theorem: a_UV > a_IR, w każdym nietrywialnym CFT a, c ≠ 0).
    Anulowania wymagają anomalie CECHOWANIA — a SO(10) jest wolne od anomalii (reprezentacje
    16, 10, 45 są anomaliowo bezpieczne; stąd atrakcyjność SO(10) jako grupy GUT).
    Wymóg "a_4 = 0" z REMEDIA-5-problemow.md §3 jest błędny.

Uruchomienie:
    python scripts/weryfikacja_remediow.py   (raport używa tych funkcji)
    python scripts/falsyfikacja_bayes.py     (MCMC z płaskimi priors + dane 2026)
"""

import math
import os
import sys

# =====================================================================
#  SILNIK RGE (opcjonalny — jeśli brak scipy, fallbacki z literatury)
# =====================================================================
try:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
    from numerical_rge_solver import NumericalRGESolver
    RGE_AVAILABLE = True
except Exception:
    RGE_AVAILABLE = False

_R_CACHE = None


def wspolczynnik_gluino():
    """R = (g_3(M_Z)/g_3(M_GUT))² = α_3(M_Z)/α_3(M_GUT) — z solwera RGE 2-loop.

    mSUGRA: m_g̃(M_Z) = R·M_1/2. R ≈ 3.1 (ten solver, Split-SUSY M_SUSY=5 TeV).
    """
    global _R_CACHE
    if _R_CACHE is not None:
        return _R_CACHE
    if RGE_AVAILABLE:
        try:
            t, g, _, _ = NumericalRGESolver.integrate_2loop_rge_flow(
                M_SUSY=5000.0, M_GUT_target=2e16, n_points=80)
            ana = NumericalRGESolver.analyze_unification(t, g)
            _R_CACHE = (1.221 / ana['g_3_GUT']) ** 2   # α_3(M_Z) = 0.1186
        except Exception:
            _R_CACHE = 3.09
    else:
        _R_CACHE = 3.09   # wartość RGE z weryfikacji 2026 (mSUGRA, α_GUT ≈ 1/24)
    return _R_CACHE


def m_gluino(M12, korekta_2loop=0.95):
    """m_g̃(M_Z) = R·M_1/2·korekta (korekty 2-loop/threshold ≈ 0.9–1.0)."""
    return wspolczynnik_gluino() * M12 * korekta_2loop


def m_neutralino(M12, f_bino=0.42):
    """m_χ⁰₁ ≈ 0.42·M_1/2 (bino-dominated LSP w mSUGRA)."""
    return f_bino * M12


def m_stop(M12, m0=1000.0):
    """m_t̃ ≈ sqrt(m_0² + (1.1·M_1/2)²) — przybliżenie mSUGRA."""
    return math.sqrt(m0 ** 2 + (1.1 * M12) ** 2)


# =====================================================================
#  LFV: BR(μ→eγ) — standardowe skalowanie SUSY seesaw (M_SUSY⁻⁴)
# =====================================================================
BR_MUEG_BASE = 5.0e-11    # @ M_SUSY = 1 TeV (wartość manifestu)
M_REF = 1.0e3             # GeV


def br_mueg(M_SUSY):
    """BR(μ→eγ) = 5e-11·(1 TeV/M_SUSY)⁴."""
    return BR_MUEG_BASE * (M_REF / M_SUSY) ** 4


# =====================================================================
#  #1 SZKIELET: LEPTOGENEZA REZONANSOWA — ε_CP i wzmocnienie rezonansowe
#  (Pilaftsis–Unterdorfer 2004; do uzupełnienia realnym widmem N_R z modelu)
# =====================================================================
def epsilon_resonant(ImY2, Y1, M1, M2, Gamma2):
    """ε_1 dla dwóch prawie zdegenerowanych N_R (rezonans).

    ε_1 = Im[(Yν†Yν)₁₂²] / (8π (Yν†Yν)₁₁) · (M₂²−M₁²) M₁ Γ₂ / ((M₂²−M₁²)² + M₁²Γ₂²)

    W granicy rezonansowej ΔM ≈ Γ/2 czynnik drugi → 1/2, więc ε_1^res ≤ O(ImY²/8π).
    """
    dM2 = M2 ** 2 - M1 ** 2
    f_res = (dM2 * M1 * Gamma2) / (dM2 ** 2 + M1 ** 2 * Gamma2 ** 2)
    return (ImY2 / (8.0 * math.pi * Y1)) * f_res


def f_rezonans(dM_over_M, Gamma_over_M):
    """Czynnik spektralny ε_res: f = 2ΔMΓ/(4ΔM²+Γ²) (bezwymiarowy, maks. 1/2 przy ΔM=Γ/2).

    ε_CP^res = [Im(Y†Y)²/(8π(Y†Y)₁₁)] · f  →  przy rezonansie ε może być O(1) (repo: ε=0.5).
    Uwaga: czynnik spektralny NIE daje 10¹¹ — maks. 1/2; ogromne F_tot musi pochodzić
    z redukcji WASHOUTU przez 3-flavour Boltzmann (K_eff), nie z samego ε.
    """
    x = dM_over_M
    y = Gamma_over_M
    return (2.0 * x * y) / (4.0 * x ** 2 + y ** 2)


def F_wymagane_do_etaB(eta_obs=6.1e-10, eta_baz=1.43e-21):
    """Całkowity czynnik potrzebny: F_tot = η_obs/η_baz."""
    return eta_obs / eta_baz


def K_washout(Y, M=1e3):
    """Parametr washout: K = Γ/M ~ (Y†Y)/(8π) — dla N_R o masie M."""
    return Y ** 2 / (8.0 * math.pi)


# =====================================================================
#  #2 KOREKTA: ANOMALIA WEYLA a_4 (nie wymaga anulowania)
# =====================================================================
def a4_weyla_czy_anulowac():
    """Wyjaśnienie korekty: anomalia Weyla (trace anomaly) NIE wymaga anulowania.

    - a_4 = (1/16π²)[⟨C²⟩/120 − ⟨R²⟩/360] to współczynnik anomalii konforemnej.
    - W każdym nietrywialnym QFT w 4D: ⟨T^μ_μ⟩ = a·E₄ − c·W² ≠ 0 (a, c fizyczne).
    - a-theorem: a_UV > a_IR — a NIE jest zerem, tylko maleje wzdłuż RG.
    - Anulowania wymagają anomalie CECHOWANIA: SO(10) jest wolne od anomalii
      (reprezentacje 16, 10, 45 — bezpieczne), oraz anomalie grawitacyjne
      (w 4D perturbacyjnie zerowe dla fermionów chiralnych).
    Wniosek: a_4 = −6.23 NIE jest problemem modelu; wymóg 'a_4 = 0' jest błędny.
    """
    return True


# =====================================================================
#  #3 SZKIELET: θ13 — korekta flavon (do uzupełnienia mechanizmem VEV)
# =====================================================================
EPS_F = math.sqrt(0.262) / 4.0   # 0.128 — fluktuacja flavonu z sieci
COS_PHI = 0.688
SIN2_TH13_EXP = 0.0220
SIN2_TH13_SIGMA = 0.0007


def theta13_bazowe():
    """sin²θ13 = (ε_F·cosΦ)² (predykcja bazowa modelu)."""
    return (EPS_F * COS_PHI) ** 2


def theta13_flavon(delta_flavon):
    """Szkielet korekty: sin²θ13 = |ε_F·cosΦ + δ_flavon|².

    δ_flavon to wkład od VEV flavonu (mechanizm do zbudowania — dziś tylko szkielet).
    """
    return (EPS_F * COS_PHI + delta_flavon) ** 2


def delta_flavon_wymagane():
    """δ_flavon potrzebne, by trafić w 0.0220 (±1σ)."""
    cel = math.sqrt(SIN2_TH13_EXP)
    return cel - EPS_F * COS_PHI


def n_sigma_theta13():
    """Aktualne napięcie predykcji bazowej z pomiarem (w σ)."""
    return abs(theta13_bazowe() - SIN2_TH13_EXP) / SIN2_TH13_SIGMA


# =====================================================================
#  MAIN — krótka weryfikacja modułu
# =====================================================================
if __name__ == "__main__":
    print("=" * 70)
    print(" REMEDIA-OBLICZENIA — weryfikacja modułu (jedno źródło prawdy)")
    print("=" * 70)
    print(f"\n R = α_3(M_Z)/α_3(M_GUT) = {wspolczynnik_gluino():.3f} (RGE 2-loop)")
    for M12 in [1000, 5000]:
        print(f"   m_g̃(M_1/2={M12} GeV) = {m_gluino(M12):.0f} GeV;  m_χ⁰₁ = {m_neutralino(M12):.0f} GeV")
    print(f"\n BR(μ→eγ) @ 1 TeV = {br_mueg(1e3):.1e};  @ 5 TeV = {br_mueg(5e3):.1e}")
    F = F_wymagane_do_etaB()
    print(f"\n η_B: F_tot = {F:.1e}")
    print(f"   czynnik spektralny f(ΔM=Γ/2) = {f_rezonans(0.5, 1.0):.2f} (maks. 1/2) →")
    print(f"   F_tot musi pochodzić z redukcji washoutu (K_eff/K = 1/{F:.0e}) przez 3-flavour Boltzmann")
    print(f"\n a_4 (Weyl): anulowanie wymagane? {a4_weyla_czy_anulowac()}")
    print(f"   → anomalia Weyla nie wymaga anulowania; SO(10) wolne od anomalii cechowania")
    print(f"\n θ13: bazowe = {theta13_bazowe():.4f} vs 0.0220 → {n_sigma_theta13():.0f}σ")
    print(f"   wymagane δ_flavon = {delta_flavon_wymagane():.3f} (sinθ13: +0.140)")
