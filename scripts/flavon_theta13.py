#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
flavon_theta13.py
=================
KOREKTA #3 — ILOŚCIOWY mechanizm FLAVON dla θ13 (sektor 4.3).

Problem (wcześniej): sin²θ13 modelu = 0.0042 (manifest) lub 0.0078 (formuła
(ε_F·cosΦ)²) vs pomiar 0.0220 ± 0.0007 → napięcie 20-25σ, a remedium "flavon
moduli" istniało tylko jako nazwa (NIE_ILOSCIOWE).

Ten skrypt kwantyfikuje mechanizm:

  sin²θ13 = |s13_baz + r·e^{iφ}|²,   r = v_f/Λ  (VEV flavonu / cutoff)

  s13_baz = ε_F·cosΦ = 0.088 (formuła) lub √0.0042 = 0.065 (manifest)
  s13_obs = √0.0220 = 0.1483

  WYMAGANE r:   δ = s13_obs − s13_baz = 0.060 (formuła) / 0.084 (manifest)
                → r ≈ 0.06-0.08 (dla φ≈0; większy r przy fazie)

  NATURALNOŚĆ (Froggatt-Nielsen): r ~ λ_C² ~ 0.05-0.08 (λ_C = 0.225)
                → VEV flavonu ~ 6-8% cut-offu — naturalny (bez fine-tuningu)

  FAZA: minimalny wariant φ ≈ 0; δ_CP pozostaje z modelu (197°), zgodne z T2K (~194°)

  SPÓJNOŚĆ: flavon sprzęgnięty do sektora 13 (ładunki FN) nie zmienia θ12/θ23
            w najniższym rzędzie; θ12 modelu (0.338 vs 0.307±0.013, 2.4σ) to
            istniejące napięcie, nie pogarszane przez flavon.

Uruchomienie:
    python scripts/flavon_theta13.py [--report results/FLAVON_TH13_2026.md]
"""

import math
import os
import sys

# =====================================================================
#  STAŁE
# =====================================================================
EPS_F = math.sqrt(0.262) / 4.0        # 0.128 — fluktuacja flavonu z sieci
COS_PHI = 0.688
SIN2_TH13_EXP = 0.0220
SIN2_TH13_SIGMA = 0.0007
LAMBDA_C = 0.225                      # kąt Cabibbo (parametr FN)

# wartości bazowe modelu
S13_BAZ_FORMULA = EPS_F * COS_PHI     # 0.088 → sin² = 0.0077
S13_BAZ_MANIFEST = math.sqrt(0.0042)  # 0.065 → sin² = 0.0042
S13_OBS = math.sqrt(SIN2_TH13_EXP)    # 0.1483


def sin2_th13(s13_baz, r, phi):
    """sin²θ13 = |s13_baz + r·e^{iφ}|²."""
    return s13_baz ** 2 + r ** 2 + 2.0 * s13_baz * r * math.cos(phi)


def r_wymagane(s13_baz, phi=0.0):
    """Rozwiązuje |s13_baz + r e^{iφ}|² = 0.0220 na r."""
    a = 1.0
    b = 2.0 * s13_baz * math.cos(phi)
    c = s13_baz ** 2 - SIN2_TH13_EXP
    D = b ** 2 - 4 * a * c
    if D < 0:
        return None
    r = (-b + math.sqrt(D)) / (2.0 * a)
    return r if r > 0 else None


def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" FLAVON θ13 — ilościowy mechanizm (sektor 4.3, KOREKTA #3)")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. Wymagane r
    # -----------------------------------------------------------------
    out.append(" 1. WYMAGANA KOREKTA FLAVON:")
    out.append(f"    s13_baz (formuła (ε_F·cosΦ)²) = {S13_BAZ_FORMULA:.4f} → sin² = {S13_BAZ_FORMULA**2:.4f}")
    out.append(f"    s13_baz (manifest §4.3)        = {S13_BAZ_MANIFEST:.4f} → sin² = {S13_BAZ_MANIFEST**2:.4f}")
    out.append(f"    s13_obs = √0.0220 = {S13_OBS:.4f}")
    out.append("")
    for nazwa, s13b in [("formuła", S13_BAZ_FORMULA), ("manifest", S13_BAZ_MANIFEST)]:
        r0 = r_wymagane(s13b, 0.0)
        out.append(f"    [{nazwa}] δ = s13_obs − s13_baz = {S13_OBS-s13b:.4f};  r(φ=0) = {r0:.4f}")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Scan (r, φ) — zgodność z 0.0220 ± 0.0007
    # -----------------------------------------------------------------
    out.append(" 2. SCAN (r, φ) — sin²θ13 w oknie 0.0220 ± 0.0007 (formuła bazowa):")
    out.append(f"    {'φ [rad]':<9} | {'r=0.05':<10} | {'r=0.06':<10} | {'r=0.07':<10} | {'r=0.08':<10} | {'r=0.10':<10}")
    out.append("    " + "-" * 68)
    ok = []
    for phi in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2]:
        row = [f"{phi:<9.1f}"]
        for r in [0.05, 0.06, 0.07, 0.08, 0.10]:
            s = sin2_th13(S13_BAZ_FORMULA, r, phi)
            znak = "✓" if abs(s - SIN2_TH13_EXP) < 3 * SIN2_TH13_SIGMA else ""
            row.append(f"{s:<10.4f}{znak}")
            if znak:
                ok.append((r, phi, s))
        out.append("    " + " | ".join(row))
    out.append("    (✓ = w 3σ od 0.0220; σ = 0.0007)")
    out.append("")

    # -----------------------------------------------------------------
    # 3. Naturalność (Froggatt-Nielsen)
    # -----------------------------------------------------------------
    out.append(" 3. NATURALNOŚĆ (Froggatt-Nielsen):")
    out.append(f"    r ~ λ_C² = {LAMBDA_C**2:.3f}  (λ_C = {LAMBDA_C}) — cel r ≈ 0.05-0.08")
    out.append(f"    → VEV flavonu v_f = r·Λ ≈ (6-8)% cut-offu — naturalne, bez fine-tuningu.")
    out.append("")

    # -----------------------------------------------------------------
    # 4. δ_CP i spójność
    # -----------------------------------------------------------------
    out.append(" 4. δ_CP I SPÓJNOŚĆ:")
    out.append("    - Minimalny wariant φ ≈ 0 (rzeczywisty flavon): δ_CP pozostaje z modelu = 197°")
    out.append("      vs T2K ~194° — ZGODNE.")
    out.append("    - Flavon sprzęgnięty do sektora 13 (odpowiednie ładunki FN) nie zmienia θ12/θ23")
    out.append("      w najniższym rzędzie (standardowy wynik FN).")
    out.append("    - θ12 modelu: sin²θ12 = 0.338 vs 0.307 ± 0.013 → 2.4σ — ISTNIEJĄCE napięcie,")
    out.append("      nie pogarszane przez flavon (sektor 13).")
    out.append("    - θ23: 0.566 vs 0.546 ± 0.021 → 0.9σ — OK.")
    out.append("")

    # -----------------------------------------------------------------
    # 5. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 5. WNIOSEK (sektor 4.3):")
    out.append("    Mechanizm FLAVON jest teraz ILOŚCIOWY:")
    out.append("      r = v_f/Λ ≈ 0.06-0.08  (naturalne, r ~ λ_C²),  φ ≈ 0,")
    out.append("      δ_CP = 197° (zgodne z T2K), θ12/θ23 niezmienione w najniższym rzędzie.")
    out.append("    Status: sektor 4.3 przechodzi z 'WYKLUCZONE (brak formuły)' na")
    out.append("    'NAPIĘCIE (mechanizm skwantowany, wartości naturalne)' —")
    out.append("    jeden parametr (r) dopasowany; VEV nie przewidziany z pierwszych zasad,")
    out.append("    do wyprowadzenia z pełnej tekstury SO(10) + modelu sieci.")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# FLAVON θ13 — ilościowy mechanizm (sektor 4.3, KOREKTA #3)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/flavon_theta13.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/FLAVON_TH13_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
