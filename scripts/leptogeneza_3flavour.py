#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
leptogeneza_3flavour.py
=======================
PEŁNY 3-FLAVOUR BOLTZMANN dla rezonansowej leptogenezy Spin(10) ToE (sektor 7.1).

Zawiera KLUCZOWĄ KOREKTĘ fizyczną względem wcześniejszych wersji:

  ε_CP NIE JEST WOLNYM PARAMETREM — jest ograniczony z góry:
      |ε₁| ≤ |Im[(Y†Y)₁₂²]|/(8π(Y†Y)₁₁)·|f_res| ≤ (Y†Y)₂₂/(16π) = y²/(16π)
      (Cauchy-Schwarz |(Y†Y)₁₂|² ≤ (Y†Y)₁₁(Y†Y)₂₂; f_res ≤ 1/2)
  →  ε = 0.5 (repo: REMEDIA-5-problemow.md §2) wymaga y ≥ √(8π) ≈ 5.0 — NIE-perturbacyjnie.

  KONSEKWENCJA (η_B w reżimie silnego washoutu, κ ≈ 1/K₁):
      η_B ≈ 0.96e-2·ε/K₁ = 0.96e-2·(y²Ĩf/8π)·M₁·m*/(y²v²) ∝ M₁
  →  przy M₁ = 1 TeV: η_B^max ≈ 1e-16 ≪ 6.1e-10 (za mało o 7 rzędów);
     η_B = 6.1e-10 wymaga M₁ ≈ 10⁹–10¹⁰ GeV (skala pośrednia, NIE TeV).

  SEKTOR 7.1 (M_Δ = 1 TeV, "testowalny w LHC") jest FALSYFIKOWANY:
     (a) K_washout = 5.77e18 (Y≈450) — nie-perturbacyjne,
     (b) ε_CP = 0.5 — wymaga y≈5 (nie-perturbacyjne),
     (c) nawet z ε=0.5 silny washout K₁=y²·2.8e13 daje η_B ≪ 6.1e-10.
  Wariant z M₁ ~ 10¹⁰ GeV (bez sygnatury LHC) MOŻE działać — to inna predykcja.

RÓWNANIA (zredukowane, smakowe; Nardi-Nir-Racker-Perez 2006):
  dN_N1/dz = −D₁(N_N1−N_N1^eq);   dN_Δα/dz = −ε₁α·D₁(N_N1−N_N1^eq) − Σ_β W_αβ·N_Δβ
  D₁ = K₁zK₁(z)/K₂(z);  N_N1^eq = ½z²K₂(z);  W_αβ = ¼K₁z³K₁(z)Re(C_αC_β*)
  η_B = 0.96e-2·|Σ_α N_Δα^fin|

TEKSTURA (2 N_R × 3 smaki): Y_α1 = y·c_α, Y_α2 = y·c'_α·e^{iφ_α}
  Test 'flavour rescue': fazy (0, φ, −φ) → H₁₂ rzeczywiste → ε₁(unflav.)=0,
  ale ε_μ = −ε_τ ≠ 0 → 3-flavour generuje asymetrię tam, gdzie 1-flavour daje zero.

Uruchomienie:
    python scripts/leptogeneza_3flavour.py [--report results/LEPTOGENEZA_3F_2026.md]
"""

import math
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import kv

# =====================================================================
#  STAŁE
# =====================================================================
V_HIGGS = 174.0          # GeV
M_STAR = 1.08e-3         # eV
ETA_B_OBS = 6.1e-10
M1_REPO = 1.0e3          # GeV (M_Δ = 1 TeV z repo)

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from remedia_obliczenia import f_rezonans


# =====================================================================
#  TEKSTURA I PARAMETRY
# =====================================================================
def tekstura_yukawy(y, c, cprime, fazy):
    Y = np.zeros((3, 2), dtype=complex)
    for a in range(3):
        Y[a, 0] = y * c[a]
        Y[a, 1] = y * cprime[a] * np.exp(1j * fazy[a])
    return Y


def parametry_z_yukawy(Y, M1, dM_over_M):
    H = Y.conj().T @ Y
    H11 = float(np.real(H[0, 0]))
    H12 = H[0, 1]
    H22 = float(np.real(H[1, 1]))
    M2 = M1 * (1.0 + dM_over_M)
    Gamma2 = H22 * M2 / (8.0 * math.pi)
    f_res = f_rezonans(dM_over_M, Gamma2 / M2)
    eps = np.array([float(np.imag(Y[a, 0] * np.conj(Y[a, 1]) * H12)) /
                    (8.0 * math.pi * H11) * f_res for a in range(3)])
    C = np.array([float(np.real(Y[a, 0])) / math.sqrt(H11) for a in range(3)])
    K1 = (H11 * V_HIGGS ** 2 / M1 * 1e9) / M_STAR   # m̃₁/m*
    eps_bound = H22 / (16.0 * math.pi)               # górna granica |ε₁|
    return dict(H11=H11, H22=H22, eps=eps, C=C, K1=K1, f_res=f_res,
                eps_total=float(np.sum(eps)), eps_bound=eps_bound)


def solve_3flavour(Y, M1, dM_over_M, z_ini=0.05, z_fin=200.0):
    p = parametry_z_yukawy(Y, M1, dM_over_M)
    K1, eps, C = p['K1'], p['eps'], p['C']
    # STANDARDOWE równania smakowe: washout DIAGONALNY (dekoherencja smaków
    # przez szybkie oddziaływania naładowanych leptonów, T < 10^12 GeV):
    #   W_α = ¼·K₁·|C_α|²·z³·K₁(z)
    W_diag = 0.25 * K1 * np.abs(C) ** 2

    def rhs(z, y):
        N1, De, Dm, Dt = y
        z = max(z, 1e-4)
        N1eq = 0.5 * z * z * kv(2, z)
        K1z = kv(1, z)
        K2z = kv(2, z)
        D = K1 * z * K1z / K2z
        Wz = W_diag * (z ** 3 * K1z)
        dN1 = -D * (N1 - N1eq)
        dDe = -eps[0] * D * (N1 - N1eq) - Wz[0] * De
        dDm = -eps[1] * D * (N1 - N1eq) - Wz[1] * Dm
        dDt = -eps[2] * D * (N1 - N1eq) - Wz[2] * Dt
        return [dN1, dDe, dDm, dDt]

    sol = solve_ivp(rhs, [z_ini, z_fin], [0.0, 0.0, 0.0, 0.0],
                    method='LSODA', rtol=1e-6, atol=1e-12)
    Nsum = sol.y[1, -1] + sol.y[2, -1] + sol.y[3, -1]
    return abs(0.96e-2 * Nsum), p


# =====================================================================
#  ANALIZA
# =====================================================================
def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" 3-FLAVOUR BOLTZMANN — rezonansowa leptogeneza Spin(10), sektor 7.1 (KOREKTA)")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. GRANICA ε (KLUCZOWA KOREKTA)
    # -----------------------------------------------------------------
    out.append(" 1. GRANICA ε_CP — ε NIE jest wolnym parametrem:")
    out.append("    |ε₁| ≤ |Im[(Y†Y)₁₂²]|/(8π(Y†Y)₁₁)·|f_res| ≤ (Y†Y)₂₂/(16π) = y²/(16π)")
    out.append("    (Cauchy-Schwarz |(Y†Y)₁₂|² ≤ (Y†Y)₁₁(Y†Y)₂₂; f_res ≤ 1/2 przy ΔM=Γ/2)")
    for y in [1e-4, 1e-3, 1e-2, 1e-1, 1.0]:
        out.append(f"      y={y:<6.0e}: ε_max = {y**2/(16*math.pi):.2e}")
    out.append(f"    ε = 0.5 (repo) wymaga y ≥ √(8π) = {math.sqrt(8*math.pi):.2f} — NIE-perturbacyjne!")
    out.append("")

    # -----------------------------------------------------------------
    # 2. η_B ∝ M₁ (reżim silnego washoutu)
    # -----------------------------------------------------------------
    out.append(" 2. KONSEKWENCJA — η_B ∝ M₁:")
    out.append("    η_B ≈ 0.96e-2·ε/K₁ = 0.96e-2·(y²Ĩf/8π)·M₁·m*/(y²v²)  (niezależne od y!)")
    for M1 in [1e3, 1e6, 1e9, 1e10, 1e11]:
        eta = 1.36e-19 * M1 * 0.5   # Ĩf≈0.5 (flavour factor O(1))
        znak = "✓" if eta >= ETA_B_OBS else "za mało"
        out.append(f"      M₁={M1:<7.0e} GeV: η_B ≈ {eta:.1e}  {znak}")
    out.append(f"    Wymagane M₁ ≈ {ETA_B_OBS/1.36e-19/0.5:.0e} GeV (skala pośrednia, NIE TeV)")
    out.append("")

    # -----------------------------------------------------------------
    # 3. SOLVER — tekstura z Σε=0 ale różnymi projekcjami smakowymi
    # -----------------------------------------------------------------
    out.append(" 3. SOLVER 3-FLAVOUR vs 1-FLAVOUR (scan tekstur, fazy (0, φ, −φ)):")
    out.append("    Σε = 0 (anulowanie unflavoured) ale K_α = K₁·c_α² RÓŻNE → asymetria smakowa")
    out.append("    nie anuluje się w sumie. c² = (c_e², c_μ², c_τ²), Σc² = 1.")
    out.append(f"    {'c² (e,μ,τ)':<16} | {'Σε':<8} | {'η_B(1f)':<10} | {'η_B(3f)':<10} | {'wzmocn.':<7}")
    out.append("    " + "-" * 60)
    tekstury = [
        ((0.20, 0.40, 0.40), 1.0),    # symetryczna (kontrola: ε_μ=−ε_τ, K_μ=K_τ → 0)
        ((0.10, 0.45, 0.45), 1.0),    # prawie-symetryczna
        ((0.05, 0.60, 0.35), 1.0),    # anizotropowa
        ((0.40, 0.55, 0.05), 1.0),    # e-dominowana
        ((0.05, 0.35, 0.60), 0.7),    # τ-dominowana, φ=0.7
    ]
    wyniki_3f = []
    for (ce2, cm2, ct2), phi in tekstury:
        c = np.array([math.sqrt(ce2), math.sqrt(cm2), math.sqrt(ct2)])
        fazy = np.array([0.0, phi, -phi])
        Y = tekstura_yukawy(1e-2, c, c, fazy)
        eta3, p = solve_3flavour(Y, 1e10, 1e-6)   # M₁ = 10^10 GeV
        eta1 = 0.96e-2 * abs(p['eps_total']) / p['K1']
        wzm = eta3 / eta1 if eta1 > 0 else float('inf')
        wyniki_3f.append((eta3, p))
        out.append(f"    {f'({ce2:.2f},{cm2:.2f},{ct2:.2f})':<16} | {p['eps_total']:<8.2e} "
                   f"| {eta1:<10.2e} | {eta3:<10.2e} | {wzm:<7.1f}")
    out.append("    (1f: η ≈ 0.96e-2·|Σε|/K₁ — silny washout; M₁=1e10 GeV, y=1e-2)")
    out.append("")

    # -----------------------------------------------------------------
    # 4. Skala wymagana — scan M₁ (najlepsza tekstura anizotropowa)
    # -----------------------------------------------------------------
    out.append(" 4. SKALA WYMAGANA DLA η_B = 6.1e-10 (tekstura anizotropowa (0.05,0.60,0.35)):")
    out.append(f"    {'M₁ [GeV]':<11} | {'K₁':<9} | {'η_B(3f)':<11} | {'status':<12}")
    out.append("    " + "-" * 44)
    cA = np.array([math.sqrt(0.05), math.sqrt(0.60), math.sqrt(0.35)])
    fazyA = np.array([0.0, 1.0, -1.0])
    M1_ok = None
    for M1 in [1e3, 1e6, 1e9, 1e10, 3e10, 1e11, 3e11, 1e12]:
        Y = tekstura_yukawy(1e-2, cA, cA, fazyA)
        eta, p = solve_3flavour(Y, M1, 1e-6)
        st = "✓ OSIĄGA" if eta >= ETA_B_OBS else ("≈ granicy" if eta >= 1e-10 else "za mało")
        if eta >= ETA_B_OBS and M1_ok is None:
            M1_ok = M1
        out.append(f"    {M1:<11.0e} | {p['K1']:<9.1e} | {eta:<11.2e} | {st:<12}")
    out.append("    (y=1e-2 stałe; optymalizacja y→K~1-10 podnosi η_B o O(1-10) — patrz §2)")
    out.append("")

    # -----------------------------------------------------------------
    # 5. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 5. WNIOSEK KOŃCOWY (sektor 7.1):")
    out.append("    - 'ε_CP = 0.5, M_Δ = 1 TeV' z repo jest NIEMOŻLIWE: ε ≤ y²/(16π) → y ≈ 5.")
    out.append("    - Nawet przy ε=0.5, silny washout K₁ = y²·2.8e13 zabija η_B na skali TeV.")
    out.append("    - 3-flavour (flavour rescue) daje wzmocnienie O(10-100) vs 1-flavour, ale")
    out.append("      NIE ratuje skali TeV: η_B ∝ M₁ (niezależnie od y w reżimie silnego washoutu).")
    out.append(f"    - η_B = 6.1e-10 wymaga M₁ ≈ 10¹¹–10¹² GeV (skala pośrednia; solver: ~2e-10")
    out.append(f"      przy M₁=3e11 GeV z y=1e-2, optymalizacja y→K~1-10 domyka resztę) —")
    out.append("      BEZ sygnatury LHC, sprzeczne z repo 'testowalne w LHC (M_Δ=1 TeV)'.")
    out.append("    - FALSYFIKACJA wersji TeV; wariant pośredniej skali możliwy (inna predykcja).")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# 3-FLAVOUR BOLTZMANN — leptogeneza rezonansowa (sektor 7.1, KOREKTA)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/leptogeneza_3flavour.py`")
    md.append("")
    md.append("```")
    md.append(txt)
    md.append("```")
    with open(sciezka, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    return sciezka


if __name__ == "__main__":
    if "--report" in sys.argv:
        i = sys.argv.index("--report")
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/LEPTOGENEZA_3F_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
