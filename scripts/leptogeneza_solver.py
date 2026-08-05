#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
leptogeneza_solver.py
=====================
Numeryczny solver REZONANSOWEJ LEPTOGENEZY dla Spin(10) ToE (sektor 7.1).

!!! KOREKTA (2026-08-05): wersja 1-FLAVOUR z ε jako WOLNYM parametrem —
    jej konkluzja ('sektor żyje przy Y*≈1.65e-4') jest NIEAKTUALNA.
    Pełna wersja z granicą ε ≤ y²/(16π) i 3-flavour Boltzmannem:
    scripts/leptogeneza_3flavour.py (KOREKTA #6). Ten plik: historyczny.

Cel: rozstrzygnąć, czy rezonansowa leptogeneza przy M_Δ ~ 1 TeV może dać
obserwowaną asymetrię barionową η_B = 6.1e-10, czy repo błędnie ją skazało.

FIZYKA:
  * ε_CP rezonansowe (Pilaftsis–Unterdorfer 2004):
      ε₁ = Im[(Y†Y)₁₂²] / (8π (Y†Y)₁₁) · (M₂²−M₁²)M₁Γ₂ / ((M₂²−M₁²)² + M₁²Γ₂²)
      czynnik spektralny f = 2ΔM·Γ/(4ΔM²+Γ²),  maks. 1/2 przy ΔM = Γ/2.
  * Zredukowane równania Boltzmanna (z = M₁/T; Buchmuller–DiBari–Plumacher):
      dN₁/dz      = −D(z)(N₁ − N₁^eq),      D = K·z·K₁(z)/K₂(z)
      dN_{B−L}/dz = −ε₁·D(z)(N₁ − N₁^eq) − W(z)·N_{B−L},   W = ¼·K·z³·K₁(z)
      N₁^eq = ½·z²·K₂(z);   η_B = |0.96e-2 · N_{B−L}^fin|
  * Parametr washout: K = m̃₁/m*,  m̃₁ = (Y†Y)₁₁·v²/M₁,  v=174 GeV,  m* = 1.08e-3 eV.

DIAGNOZA (2026-08-05):
  Repo (REMEDIA-5-problemow.md §2): ε_CP = 0.5, M_Δ = 1 TeV, K_washout = 5.77e18
  → η_B^res = 1.43e-21 (za mało o 11 rzędów).
  ALE K = 5.77e18 przy M = 1 TeV, v = 174 GeV oznacza Y ≈ 450 — Yukawa NIE-PERTURBACYJNA.
  Fizyczny zakres K (M=1 TeV): Y=1e-4 → K~3e5; Y=1 → K~3e13.
  Ten skrypt sprawdza, czy przy FIZYCZNYCH (Y, ΔM) η_B = 6.1e-10 jest osiągalne.

Uruchomienie:
    pip install -r requirements.txt   (numpy, scipy)
    python scripts/leptogeneza_solver.py
    python scripts/leptogeneza_solver.py --report results/LEPTOGENEZA_2026.md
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
V_HIGGS = 174.0         # GeV (vev elektrosłabe)
M_STAR = 1.08e-3        # eV (masa równoważna m*)
ETA_B_OBS = 6.1e-10

# Parametry deklarowane w repo (REMEDIA-5-problemow.md §2)
M_DELTA_REPO = 1.0e3    # GeV
EPS_CP_REPO = 0.5
K_REPO = 5.77e18        # ← podejrzany parametr (Y ≈ 450, nie-fizyczny)


# =====================================================================
#  PARAMETRY (jedno źródło prawdy — remedia_obliczenia)
# =====================================================================
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from remedia_obliczenia import f_rezonans  # czynnik spektralny ε (max 1/2)


def m_tilde(Y, M1):
    """m̃₁ = Y²·v²/M₁ [eV]."""
    return Y ** 2 * V_HIGGS ** 2 / M1 * 1e9


def K_washout(Y, M1):
    """K = m̃₁/m* — parametr washout."""
    return m_tilde(Y, M1) / M_STAR


# =====================================================================
#  SOLVER BOLTZMANNA (zredukowany, jedno-flavour)
# =====================================================================
def solve_leptogeneza(Y, M1, eps, z_ini=0.05, z_fin=200.0):
    """Rozwiązuje zredukowane równania Boltzmanna; zwraca (η_B, K, status)."""
    K = K_washout(Y, M1)

    def rhs(z, y):
        N1, NBL = y
        z = max(z, 1e-4)
        N1eq = 0.5 * z ** 2 * kv(2, z)
        K1z = kv(1, z)
        K2z = kv(2, z)
        D = K * z * K1z / K2z
        W = 0.25 * K * z ** 3 * K1z
        dN1 = -D * (N1 - N1eq)
        dNBL = -eps * D * (N1 - N1eq) - W * NBL
        return [dN1, dNBL]

    sol = solve_ivp(rhs, [z_ini, z_fin], [0.0, 0.0],
                    method='LSODA', rtol=1e-6, atol=1e-12)
    eta = abs(0.96e-2 * sol.y[1, -1])
    return eta, K, sol.status


# =====================================================================
#  ANALIZA
# =====================================================================
def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" SOLVER LEPTOGENEZY REZONANSOWEJ — Spin(10) ToE, sektor 7.1")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. Diagnoza K z repo
    # -----------------------------------------------------------------
    Y_repo = math.sqrt(K_REPO * M_STAR * M_DELTA_REPO / (V_HIGGS ** 2 * 1e9))
    out.append(" 1. DIAGNOZA: K_washout = 5.77e18 (REMEDIA-5-problemow.md §2)")
    out.append(f"    m̃₁ = K·m* = {K_REPO*M_STAR:.2e} eV;  Y = sqrt(K·m*·M₁/v²) = {Y_repo:.0f}")
    out.append(f"    → Yukawa Y ≈ {Y_repo:.0f} — NIE-PERTURBACYJNA (Y >> 1).")
    out.append("    K=5.77e18 jest fizycznie NIEMOŻLIWE przy M=1 TeV (v=174 GeV).")
    out.append("    Wniosek: 'η_B^res = 1.43e-21 (za mało o 11 rzędów)' jest artefaktem")
    out.append("    nie-fizycznego parametru, NIE niezawodną falsyfikacją.")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Wymagany parametr (formuła silnego washoutu: η_B ≈ 0.96e-2·ε/K)
    # -----------------------------------------------------------------
    out.append(" 2. WYMAGANY PARAMETR (przybliżenie silnego washoutu η_B ≈ 0.96e-2·ε/K):")
    for eps in [0.5, 0.1]:
        K_req = 0.96e-2 * eps / ETA_B_OBS
        Y_req = math.sqrt(K_req * M_STAR * M_DELTA_REPO / (V_HIGGS ** 2 * 1e9))
        out.append(f"    ε={eps:.1f}, M₁=1 TeV: K_req ≈ {K_req:.1e} → Y ≈ {Y_req:.2e}")
    out.append("")

    # -----------------------------------------------------------------
    # 3. Pełny solver Boltzmanna — scan Y (M₁ = 1 TeV)
    # -----------------------------------------------------------------
    out.append(" 3. PEŁNY SOLVER BOLTZMANNA (jedno-flavour) — η_B(Y, ε) przy M₁ = 1 TeV:")
    out.append(f"    {'Y':<9} | {'K':<9} | {'ε=0.5':<11} | {'ε=0.1':<11} | {'ε=0.02':<11} | analityka(ε=.5)")
    out.append("    " + "-" * 76)
    scan = {}
    for Y in [1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1]:
        K = K_washout(Y, M_DELTA_REPO)
        row = [f"{Y:<9.0e}", f"{K:<9.1e}"]
        eta05 = None
        for eps in [0.5, 0.1, 0.02]:
            eta, _, st = solve_leptogeneza(Y, M_DELTA_REPO, eps)
            row.append(f"{eta:<11.1e}")
            if eps == 0.5:
                eta05 = eta
        ana = 0.96e-2 * 0.5 / K
        row.append(f"{ana:<14.1e}")
        scan[Y] = (K, eta05)
        out.append("    " + " | ".join(row))
    out.append("    (analityka: η ≈ 0.96e-2·ε/K — orientacyjna kontrola rzędu wielkości;")
    out.append("     wartości numeryczne z solvera są wiążące; obserwacja: 6.1e-10)")
    out.append("")

    # -----------------------------------------------------------------
    # 4. Interpolacja Y* dla η_B = 6.1e-10 (ε=0.5)
    # -----------------------------------------------------------------
    out.append(" 4. ROZWIĄZANIE DLA η_B = 6.1e-10 (ε = 0.5):")
    Ys = sorted(scan)
    Y_star = None
    for i in range(len(Ys) - 1):
        e1 = scan[Ys[i]][1]
        e2 = scan[Ys[i + 1]][1]
        if (e1 - ETA_B_OBS) * (e2 - ETA_B_OBS) <= 0:
            y1, y2 = Ys[i], Ys[i + 1]
            lY = math.log10(y1) + (math.log10(ETA_B_OBS) - math.log10(e1)) * \
                 (math.log10(y2) - math.log10(y1)) / (math.log10(e2) - math.log10(e1))
            Y_star = 10 ** lY
            break
    if Y_star:
        K_star = K_washout(Y_star, M_DELTA_REPO)
        Gamma_star = Y_star ** 2 * M_DELTA_REPO / (8.0 * math.pi)
        dMM = Gamma_star / (2.0 * M_DELTA_REPO)
        out.append(f"    Y* ≈ {Y_star:.2e}  (K* ≈ {K_star:.1e})  — Yukawa FIZYCZNA (Y << 1 ✓)")
        out.append(f"    Wymagana degeneracja dla ε=0.5: ΔM/M = Γ/(2M) ≈ {dMM:.1e}")
        out.append(f"    (ΔM ≈ {Gamma_star:.1e} GeV ≈ {Gamma_star*1e6:.1f} keV przy M₁=1 TeV — typowe")
        out.append(f"     dla rezonansowej leptogenezy; osiągalne w teksturze seesaw z lekką degeneracją)")
        werdykt = ("SEKTOR 7.1: mechanizm MOŻE działać przy fizycznych parametrach — repo skazało go "
                   "przez nie-fizyczne K=5.77e18 (Y≈450). Warunek: degeneracja ΔM≈Γ (rezonans), "
                   "co deklaruje sama nazwa 'rezonansowa leptogeneza'.")
    else:
        werdykt = "SEKTOR 7.1: brak rozwiązania przy fizycznych Yukawach — mechanizm martwy."
    out.append(f"    WERDYKT: {werdykt}")
    out.append("")

    # -----------------------------------------------------------------
    # 5. Uwagi
    # -----------------------------------------------------------------
    out.append(" 5. UWAGI:")
    out.append("    - Pełny 3-flavour Boltzmann może zmienić K_eff o czynnik O(1–100);")
    out.append("      wniosek jakościowy (błąd K w repo) jest odporny.")
    out.append(f"    - Naiwne m_ν = Y*²·v²/M₁ = {Y_star**2*V_HIGGS**2/M_DELTA_REPO*1e9:.0e} eV — za duże,")
    out.append("      ALE w wariancie REZONANSOWYM (ΔM≈Γ) masa neutrina wynika z RÓŻNICY Yukaw")
    out.append("      (Y₁−Y₂): m_ν ≈ v²(Y₁−Y₂)²/M, którą degeneracja może anulować (pseudo-Dirac).")
    out.append("      To nie sprzeczność, tylko wymóg konkretnej tekstury seesaw (3-flavour) —")
    out.append("      dokładnie to, co trzeba policzyć w szkielet #1.")
    out.append("    - Wniosek końcowy: 'η_B^res za mało o 11 rzędów' (7.1) NIE jest niezawodną")
    out.append("      falsyfikacją — bazuje na nie-fizycznym K=5.77e18 (Y≈450). Mechanizm żyje")
    out.append("      przy fizycznych parametrach; do potwierdzenia pełnym 3-flavour Boltzmannem.")
    out.append("=" * 78)
    return "\n".join(out), (Y_star, werdykt)


def zapisz_raport(sciezka):
    txt, _ = run_analiza()
    md = []
    md.append("# LEPTOGENEZA REZONANSOWA — solver (sektor 7.1)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/leptogeneza_solver.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/LEPTOGENEZA_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    txt, _ = run_analiza()
    print(txt)
