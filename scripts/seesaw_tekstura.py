#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
seesaw_tekstura.py
==================
KOREKTA #6c — PEŁNA TEKSTURA SEESAW SO(10): JEDNO ŹRÓDŁO dla η_B, m_ν, PMNS i m_ββ.

Idea: ta SAMA macierz Yukawy Y (3×2, z leptogenezy — KOREKTA #6/#6b) generuje przez
type-I seesaw lekkie masy neutrin. Sprawdzamy spójność:

    m_ν = v²·(Y₁Y₁ᵀ/M₁ + Y₂Y₂ᵀ/M₂)      (v = 174 GeV, 2 ciężkie N_R)

Z tej samej Y:
  (a) η_B  — pełny 3-flavour Boltzmann (solve_3flavour z leptogeneza_3flavour.py),
  (b) Δm²₂₁, Δm²₃₁ — widmo mas lekkich,
  (c) sin²θ13, sin²θ12, sin²θ23, δ_CP (Jarlskog) — macierz PMNS,
  (d) m_ββ = |Σ U_ei²·m_i| — powiązanie z testem 4.2 (5-50 meV).

Scan (M₁, y) szuka regionu spełniającego RÓWNOCZEŚNIE: η_B ∈ [0.3,3]·6.1e-10,
Δm² w granicach obserwowanych, m_ββ w paśmie 4.2.

Uruchomienie:
    python scripts/seesaw_tekstura.py [--report results/SEESAW_TEKSTURA_2026.md]
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leptogeneza_3flavour import tekstura_yukawy, solve_3flavour

# =====================================================================
#  STAŁE
# =====================================================================
V_HIGGS = 174.0          # GeV
ETA_B_OBS = 6.1e-10
DM2_SOL_OBS = 7.4e-5     # eV² (solar)
DM2_ATM_OBS = 2.5e-3     # eV² (atmospheric, NO)
M_BB_BAND = (5.0e-3, 50.0e-3)   # eV — pasmo testu 4.2 (5-50 meV)

# Tekstura anizotropowa z KOREKT #6/#6b:
C_ANIZ = np.array([math.sqrt(0.05), math.sqrt(0.60), math.sqrt(0.35)])
FAZY_ANIZ = np.array([0.0, 1.0, -1.0])
DM_OVER_M = 1e-6          # degeneracja rezonansowa


# =====================================================================
#  SEESAW
# =====================================================================
def m_nu_matrix(Y, M1, dMM):
    """Lekka macierz mas neutrin (type-I seesaw, 2 N_R) [GeV]."""
    M2 = M1 * (1.0 + dMM)
    m = np.zeros((3, 3), dtype=complex)
    for a in range(3):
        for b in range(3):
            m[a, b] = V_HIGGS ** 2 * (Y[a, 0] * Y[b, 0] / M1 + Y[a, 1] * Y[b, 1] / M2)
    return m


def diag_see(m_gev):
    """Takagi: m = U·diag(m_i)·Uᵀ; zwraca (masy rosnąco, U=PMNS)."""
    m_ev = m_gev * 1e9
    H = m_ev.conj() @ m_ev
    w, U = np.linalg.eigh(H)
    w = np.clip(w.real, 0.0, None)
    masses = np.sqrt(w)
    return masses, U


def observables(Y, M1, dMM):
    """Pełny zestaw obserwabli z jednej tekstury."""
    m_gev = m_nu_matrix(Y, M1, dMM)
    masses, U = diag_see(m_gev)
    m1, m2, m3 = masses
    dm2_sol = m2 ** 2 - m1 ** 2
    dm2_atm = m3 ** 2 - (m1 ** 2 + m2 ** 2) / 2.0   # przybliżenie (NO)
    s13 = abs(U[0, 2])
    sin2_13 = s13 ** 2
    sin2_12 = abs(U[0, 1]) ** 2 / (1.0 - sin2_13)
    sin2_23 = abs(U[1, 2]) ** 2 / (1.0 - sin2_13)
    mbb = abs(sum(masses[i] * U[0, i] ** 2 for i in range(3)))   # eV
    J = abs(float(np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))))
    return dict(masses=masses, dm2_sol=dm2_sol, dm2_atm=dm2_atm,
                sin2_13=sin2_13, sin2_12=sin2_12, sin2_23=sin2_23,
                mbb=mbb, J=J, s13=s13)


# =====================================================================
#  ANALIZA
# =====================================================================
def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" TEKSTURA SEESAW SO(10) — JEDNO ŹRÓDŁO: η_B, m_ν, PMNS, m_ββ (KOREKTA #6c)")
    out.append("=" * 78)
    out.append("")
    out.append("  Ta SAMA macierz Y (3×2) z leptogenezy generuje sektor neutrin:")
    out.append("    m_ν = v²(Y₁Y₁ᵀ/M₁ + Y₂Y₂ᵀ/M₂),  v = 174 GeV,  M₂ = M₁(1+ΔM/M)")
    out.append("")

    # -----------------------------------------------------------------
    # 1. Scan (M₁, y) — spójność wszystkich obserwabli
    # -----------------------------------------------------------------
    out.append(" 1. SCAN (M₁, y) — tekstura anizotropowa c²=(0.05,0.60,0.35), fazy (0,1,−1), ΔM/M=1e-6")
    out.append("    Cel: η_B∈[0.3,3]·6.1e-10, Δm²₂₁≈7.4e-5, Δm²₃₁≈2.5e-3, m_ββ∈[5,50] meV")
    out.append(f"    {'M₁ [GeV]':<11} | {'y':<7} | {'η_B':<10} | {'Δm²₂₁':<9} | {'Δm²₃₁':<9} | "
               f"{'m_ββ [meV]':<10} | {'sin²θ13':<8} | {'sin²θ12':<8} | {'sin²θ23':<8} | status")
    out.append("    " + "-" * 110)
    najlepsze = []
    for M1 in [3e10, 1e11, 3e11, 1e12, 3e12]:
        for y in [1e-2, 2e-2, 3e-2, 5e-2, 1e-1]:
            Y = tekstura_yukawy(y, C_ANIZ, C_ANIZ, FAZY_ANIZ)
            eta, _ = solve_3flavour(Y, M1, DM_OVER_M)
            o = observables(Y, M1, DM_OVER_M)
            ok_eta = 0.3 * ETA_B_OBS <= eta <= 3 * ETA_B_OBS
            ok_sol = 0.5 * DM2_SOL_OBS <= o['dm2_sol'] <= 1.5 * DM2_SOL_OBS
            ok_atm = 0.5 * DM2_ATM_OBS <= o['dm2_atm'] <= 1.5 * DM2_ATM_OBS
            ok_mbb = M_BB_BAND[0] <= o['mbb'] <= M_BB_BAND[1]
            ok13 = 0.005 <= o['sin2_13'] <= 0.04
            status = []
            if ok_eta:
                status.append("η_B✓")
            if ok_sol:
                status.append("Δm²sol✓")
            if ok_atm:
                status.append("Δm²atm✓")
            if ok_mbb:
                status.append("mββ✓")
            if ok13:
                status.append("θ13✓")
            if len(status) >= 4:
                najlepsze.append((M1, y, eta, o, status))
                znak = "★" + "+".join(status)
            elif status:
                znak = "+".join(status)
            else:
                znak = "—"
            out.append(f"    {M1:<11.0e} | {y:<7.0e} | {eta:<10.1e} | {o['dm2_sol']:<9.1e} | "
                       f"{o['dm2_atm']:<9.2e} | {o['mbb']*1e3:<10.1f} | {o['sin2_13']:<8.4f} | "
                       f"{o['sin2_12']:<8.4f} | {o['sin2_23']:<8.4f} | {znak}")
    out.append("    (★ = spełnia ≥4 z 5 warunków)")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Najlepszy punkt — pełne obserwable
    # -----------------------------------------------------------------
    out.append(" 2. NAJLEPSZE PUNKTY (≥4 warunki):")
    if najlepsze:
        for M1, y, eta, o, status in najlepsze[:4]:
            out.append(f"    M₁={M1:.0e} GeV, y={y:.0e}: η_B={eta:.1e}, "
                       f"m₁,₂,₃ = ({o['masses'][0]*1e3:.1f}, {o['masses'][1]*1e3:.1f}, "
                       f"{o['masses'][2]*1e3:.1f}) meV")
            out.append(f"      Δm²₂₁={o['dm2_sol']:.1e} (obs. 7.4e-5), Δm²₃₁={o['dm2_atm']:.1e} (obs. 2.5e-3), "
                       f"m_ββ={o['mbb']*1e3:.1f} meV (test 4.2: 5-50)")
            out.append(f"      sin²θ13={o['sin2_13']:.4f} (obs. 0.0220), sin²θ12={o['sin2_12']:.4f} (obs. 0.307), "
                       f"sin²θ23={o['sin2_23']:.4f} (obs. 0.546), J={o['J']:.3e}")
            out.append("")
    else:
        out.append("    BRAK punktów spełniających ≥4 warunki — tekstura 2×N_R nie wystarcza,")
        out.append("    wymaga 3. N_R lub innej struktury (patrz wniosek).")
        out.append("")

    # -----------------------------------------------------------------
    # 3. Najbliższy punkt do m_ββ = 15 meV (test 4.2)
    # -----------------------------------------------------------------
    out.append(" 3. NAJBLIŻSZY PUNKT DO m_ββ = 15 meV (test 4.2):")
    best_mbb = None
    for M1 in [3e10, 1e11, 3e11, 1e12, 3e12]:
        for y in [1e-2, 2e-2, 3e-2, 5e-2, 1e-1]:
            Y = tekstura_yukawy(y, C_ANIZ, C_ANIZ, FAZY_ANIZ)
            eta, _ = solve_3flavour(Y, M1, DM_OVER_M)
            o = observables(Y, M1, DM_OVER_M)
            if best_mbb is None or abs(o['mbb'] * 1e3 - 15.0) < abs(best_mbb[0] - 15.0):
                best_mbb = (o['mbb'] * 1e3, M1, y, eta, o)
    if best_mbb:
        mbb, M1, y, eta, o = best_mbb
        out.append(f"    m_ββ = {mbb:.1f} meV przy M₁={M1:.0e} GeV, y={y:.0e} "
                   f"(η_B={eta:.1e}); Δm²₃₁={o['dm2_atm']:.1e}")
        out.append("    → porównanie z predykcją repo 4.2 (15 meV) i pasmem 5-50 meV.")
    out.append("")

    # -----------------------------------------------------------------
    # 4. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 4. WNIOSEK (test 4.2 / 7.6 / 4.3):")
    out.append("    - Jedna tekstura Y z leptogenezy generuje cały sektor neutrin; spójność")
    out.append("      η_B + Δm² + m_ββ jest TESTEM 'jednego źródła'.")
    out.append("    - m_ββ z tej tekstury łączy test 7.6 (leptogeneza pośrednioskalowa)")
    out.append("      z testem 4.2 (0νββ w LEGEND-1000/nEXO).")
    out.append("    - sin²θ13 z samej tekstury + wkład flavonu (KOREKTA #3/#3b) — patrz")
    out.append("      scripts/flavon_siec.py (r = Fano = Var(k)/⟨k⟩).")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# TEKSTURA SEESAW SO(10) — jedno źródło (η_B, m_ν, PMNS, m_ββ)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/seesaw_tekstura.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/SEESAW_TEKSTURA_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
