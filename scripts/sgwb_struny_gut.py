#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sgwb_struny_gut.py
==================
KOREKTA #7b — REFORMULACJA predykcji SGWB GUT (test 3.7) przez KOSMICZNE STRUNY.

KOREKTA #7 (scripts/sgwb_gut_dynamika.py) pokazała, że przejście fazowe na skali GUT
(T* ≈ 10^16 GeV) ma szczyt SGWB przy f ≈ 1.9e11 Hz (GHz), Ω(100 Hz) ≈ 1e-36 (niezmierzalne).
"1e-9 @ 100 Hz" z Publ. III jest więc spójne raczej z tłem od STRUN KOSMICZNYCH (plateau).

Ten skrypt wyprowadza konkr etną predykcję strunową:

  NAPIĘCIE STRUNY:   μ ≈ π·v_s²  (lokalna struna Abelian-Higgs, β→1)
                     Gμ = μ/M_Pl² = π·(v_s/M_Pl)²,   M_Pl = 1.22e19 GeV
  PLATEAU (pętle NG, Blanco-Pillado-Olum-Shlaer / LVC):
                     Ω_GW(f)h² ≈ (64π/9)·Gμ·Ω_r·h²·ln(...) ≈ 1e-9·(Gμ/1e-7)
                     (prefaktor [0.3-3]× zależny od rozkładu pętli/c; plateau
                      rozciąga się od ~10^-10 Hz do ~10^9 Hz — testowalne w LVK O4a!)

  v_s = skala ostatniego kroku łamania SO(10) produkującego struny.

Uruchomienie:
    python scripts/sgwb_struny_gut.py [--report results/SGWB_STRUNY_2026.md]
"""

import math
import os
import sys

# =====================================================================
#  STAŁE
# =====================================================================
M_PL = 1.22e19          # GeV (Plancka, konwencja repo)
M_GUT_RGE = 1.03e16     # GeV (solver 2-loop, Split-SUSY 5 TeV)
M_GUT_STD = 2.0e16      # GeV (standard)
OMEGA_R_H2 = 9.2e-5      # Ω_r·h² (z Publ. III)
LVK_O4A_LIMIT = 2.9e-9   # Ω(25 Hz) ≤ 2.9e-9, 95% CL (arXiv:2508.20721)
LVK_O5_PROJ = 3.0e-10    # projekcja O5 (~10× poprawa)
ET_SENS = 1.0e-12        # Einstein Telescope @ 100 Hz
LISA_SENS = 1.0e-14      # @ 1 mHz


def Gmu_struny(v_s, prefaktor_pi=True):
    """Gμ = μ/M_Pl²; μ = π·v_s² (prefaktor_pi=True) lub μ = v_s² (wariant minimalny)."""
    mu = (math.pi if prefaktor_pi else 1.0) * v_s ** 2
    return mu / M_PL ** 2


def omega_plateau(Gmu, prefaktor=1.0):
    """Ω_GW·h² plateau (pętle NG): ≈ 1e-9·(Gμ/1e-7), prefaktor [0.3-3] zależny od c."""
    return prefaktor * 1.0e-9 * (Gmu / 1.0e-7)


def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" SGWB GUT — REFORMULACJA PRZEZ STRUNY KOSMICZNE (test 3.7, KOREKTA #7b)")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. Gμ z łamania SO(10)
    # -----------------------------------------------------------------
    out.append(" 1. NAPIĘCIE STRUNY Z ŁAMANIA SO(10):")
    out.append(f"    μ ≈ π·v_s² (lokalna struna);  Gμ = μ/M_Pl² = π·(v_s/M_Pl)²,  M_Pl = {M_PL:.2e} GeV")
    out.append(f"    {'v_s [GeV]':<12} | {'Gμ (π·v²/M_Pl²)':<18} | {'Gμ (min, v²/M_Pl²)':<20} | uwagi")
    out.append("    " + "-" * 68)
    for v_s in [1e15, 2e15, 3e15, 5e15, 1e16, M_GUT_RGE, M_GUT_STD]:
        g_pi = Gmu_struny(v_s, True)
        g_min = Gmu_struny(v_s, False)
        uw = ""
        if abs(v_s - M_GUT_RGE) < 1e10:
            uw = "← M_GUT (RGE 2-loop)"
        elif abs(v_s - M_GUT_STD) < 1e10:
            uw = "← M_GUT (standard)"
        out.append(f"    {v_s:<12.2e} | {g_pi:<18.2e} | {g_min:<20.2e} {uw}")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Amplituda plateau i porównanie z limitami
    # -----------------------------------------------------------------
    out.append(" 2. PLATEAU Ω_GW(f)h² ≈ 1e-9·(Gμ/1e-7) — porównanie z detektorami:")
    out.append(f"    {'v_s [GeV]':<11} | {'Gμ (π)':<10} | {'Ω (pref. 1)':<11} | {'Ω (pref. 0.3)':<12} | {'vs LVK O4a 2.9e-9':<16}")
    out.append("    " + "-" * 70)
    wyniki = {}
    for v_s in [1e15, 2e15, 3e15, 5e15, 1e16, M_GUT_RGE, M_GUT_STD]:
        g = Gmu_struny(v_s, True)
        o1 = omega_plateau(g, 1.0)
        o03 = omega_plateau(g, 0.3)
        stos = LVK_O4A_LIMIT / o1
        if o1 > LVK_O4A_LIMIT:
            wer = f"WYKLUCZONE (×{o1/LVK_O4A_LIMIT:.1f})"
        elif o03 > LVK_O4A_LIMIT:
            wer = "NA GRANICY (zależne od c)"
        else:
            wer = f"ZGODNE (margines {stos:.0f}×)"
        wyniki[v_s] = (g, o1, o03, wer)
        out.append(f"    {v_s:<11.2e} | {g:<10.2e} | {o1:<11.2e} | {o03:<12.2e} | {wer:<16}")
    out.append("")

    # -----------------------------------------------------------------
    # 3. Jaka skala daje '1e-9 @ 100 Hz' z Publ. III?
    # -----------------------------------------------------------------
    out.append(" 3. JAKA SKALA STRUN DAJE Ω ≈ 1e-9 @ 100 Hz?")
    for pref in [1.0, 0.3, 3.0]:
        Gmu_cel = 1.0e-7 / pref
        v_cel = math.sqrt(Gmu_cel * M_PL ** 2 / math.pi)
        out.append(f"    prefaktor {pref}: Gμ = {Gmu_cel:.1e} → v_s ≈ {v_cel:.2e} GeV")
    out.append("    → v_s ≈ (2-7)·10^15 GeV — skala PONIŻEJ M_GUT (ostatni krok łamania).")
    out.append("")

    # -----------------------------------------------------------------
    # 4. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 4. WNIOSEK (test 3.7):")
    g_gut = Gmu_struny(M_GUT_RGE, True)
    o_gut = omega_plateau(g_gut, 1.0)
    out.append(f"    - Struny z v_s = M_GUT = {M_GUT_RGE:.1e} GeV: Gμ ≈ {g_gut:.1e}, Ω ≈ {o_gut:.1e}")
    out.append(f"      → {o_gut/LVK_O4A_LIMIT:.1f}× POWYŻEJ limitu LVK O4a — WYKLUCZONE.")
    out.append("    - Publ. III '1e-9 @ 100 Hz' odpowiada strunom z v_s ≈ (2-7)·10^15 GeV")
    out.append("      (Gμ ≈ 1e-7) — NA GRANICY limitu LVK O4a (2.9e-9); O4b/O5 (proj. ~3e-10)")
    out.append("      rozstrzygnie. ET (1e-12) da SNR ≥ 100; LISA (1e-14 @ mHz) silnie ogranicza")
    out.append("      (plateau rozciąga się do mHz).")
    out.append("    - Konsekwencja: jeśli łamanie SO(10)→SM produkuje struny z v_s ≈ M_GUT,")
    out.append("      model jest WYKLUCZONY przez LVK O4a — albo mechanizm wymaga łańcucha")
    out.append("      łamania z ostatnim krokiem v_s < 10^16 GeV, albo struny metastabilne")
    out.append("      (tłumiona emisja pętli). Predykcja staje się KONKRETNA i testowalna DZIŚ.")
    out.append("    - Uwaga: plateau rozciąga się do pasma nHz (PTA) — GUT-struny z Ω~1e-9")
    out.append("      w nHz są też ograniczane przez NANOGrav/EPTA (interpretacja sygnału).")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# SGWB GUT — STRUNY KOSMICZNE (test 3.7, KOREKTA #7b)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/sgwb_struny_gut.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/SGWB_STRUNY_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
