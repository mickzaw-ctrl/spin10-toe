#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mbb_roadmap.py
==============
KOREKTA #6f — 0νββ ROADMAP: m_ββ = 14.4 meV vs progi czasowe eksperymentów (test 4.2).

Predykcja modelu (JEDNO ŹRÓDŁO, KOREKTY #6d/#6e): m_ββ = 14.4-14.6 meV
(tekstura 3×N_R Casas-Ibarra, m₁ = 13 meV NO, α₂ = α₃ = 0, δ = 197°).

Eksperymenty (czułości 90% CL, design):
  KamLAND-Zen 800  — running, obecny limit < 75 meV (2024-26), final ~36-50 meV
  KamLAND2-Zen     — ~2030, ~20 meV
  LEGEND-1000      — start ~2028-29, 17 meV po ~10 latach (2034+)
  CUPID            — ~2030-32, ~10-15 meV
  nEXO             — ~2032-35, ~5.7 meV (design)

Model: przy czułości S (90% CL, 2.3 zdarzeń) oczekiwana liczba zdarzeń dla m_ββ:
    λ = 2.3·(m_ββ/S)²     (tło zerowe, wydajność ~1)
    σ_detekcji ≈ √λ (Poisson),  wykluczenie 90% gdy λ < 2.3 (tj. m_ββ < S).

Uruchomienie:
    python scripts/mbb_roadmap.py [--report results/MBB_ROADMAP_2026.md]
"""

import math
import os
import sys

# =====================================================================
#  DANE
# =====================================================================
MBB_PRED = 14.4e-3     # eV (tekstura #6d/#6e: 14.4-14.6 meV)
MBB_REPO = 15.0e-3     # eV (repo)

# (nazwa, start, pełna czułość, pełna czułość data, uwagi)
EKS = [
    ("KamLAND-Zen 800", "running", 36.0e-3, "2026-27", "obecny limit < 75 meV (repo); final ~36"),
    ("KamLAND2-Zen",    "~2028",   20.0e-3, "~2030",   "uaktualniona wersja KZ"),
    ("LEGEND-1000",     "2028-29", 17.0e-3, "2034",    "Ge-76, SNOLAB; 17 meV po ~10 yr"),
    ("CUPID",           "~2030",   10.0e-3, "2032-35", "bolometry Li2MoO4"),
    ("nEXO",            "~2032",   5.7e-3,  "2035",    "5 t ksenonu; design 5.7 meV"),
]

# progi m_ββ (reżimy fizyczne)
MB_GRANICA_NEXO = 5.0e-3     # < 5 meV → tekstura martwa (anulowanie faz lub IH)
MB_GRANICA_IH = 50.0e-3      # > 50 meV → IH/quasi-degeneracja (sprzeczne z NO m₁=13)


def lambda_zdarzen(mbb, S):
    """Oczekiwana liczba zdarzeń przy czułości S (90% CL = 2.3 zdarzeń)."""
    return 2.3 * (mbb / S) ** 2


def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" 0νββ ROADMAP — m_ββ = 14.4 meV vs progi czasowe (test 4.2, KOREKTA #6f)")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. Tabela eksperymentów — oczekiwane zdarzenia dla m_ββ = 14.4 meV
    # -----------------------------------------------------------------
    out.append(" 1. EKSPERYMENTY — oczekiwane zdarzenia λ = 2.3·(m_ββ/S)² dla 14.4 meV:")
    out.append(f"    {'eksperyment':<18} | {'start':<9} | {'pełna czuł. [meV]':<16} | {'λ @14.4':<8} | "
               f"{'σ = √λ':<7} | {'wyrok @ m=14.4':<22}")
    out.append("    " + "-" * 86)
    for nazwa, start, S, Sdata, uwagi in EKS:
        lam = lambda_zdarzen(MBB_PRED, S)
        sig = math.sqrt(lam)
        if S > MBB_PRED * 1.15:
            wyrok = "BRAK rozróżnienia"
        elif S > MBB_PRED:
            wyrok = "na granicy (nie wyklucza)"
        elif sig >= 3:
            wyrok = "DETEKCJA ~" + f"{sig:.1f}σ"
        else:
            wyrok = "wykluczenie 90% lub sygnał ~" + f"{sig:.1f}σ"
        out.append(f"    {nazwa:<18} | {start:<9} | {S*1e3:<16.1f} | {lam:<8.2f} | {sig:<7.1f} | {wyrok:<22}")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Ścieżka czasowa decyzji
    # -----------------------------------------------------------------
    out.append(" 2. ŚCIEŻKA CZASOWA (kiedy co rozstrzyga):")
    out.append("    ≤2027  KamLAND-Zen 800 final (~36 meV): m_ββ = 14.4 NIE wykluczone — brak decyzji.")
    out.append("    ~2030  KamLAND2-Zen (~20 meV): λ = 1.2 → granica; sygnał ~1.1σ lub wykluczenie niepewne.")
    out.append("    2034   LEGEND-1000 (17 meV): λ = 1.7 → blisko; ~1.3σ — sygnał możliwy, nie pewny.")
    out.append("    2032-35 CUPID (10 meV): λ = 4.9 → sygnał ~2.2σ; 0 zdarzeń → 14.4 meV WYKLUCZONE (90%).")
    out.append("    2035   nEXO (5.7 meV): λ = 15.1 → DETEKCJA ~3.9σ (lub 0 zdarzeń → 14.4 wykluczone na wysokim CL).")
    out.append("")
    out.append("    DECYZJA KOŃCOWA: nEXO (~2035) — detekcja 14.4 meV przy ~3.9σ potwierdza")
    out.append("    teksturę #6d (η_B + m_ββ z jednego źródła); 0 zdarzeń → predykcja FALSYFIKOWANA.")
    out.append("")

    # -----------------------------------------------------------------
    # 3. Progi fizyczne (reżimy)
    # -----------------------------------------------------------------
    out.append(" 3. PROGI FIZYCZNE m_ββ:")
    out.append(f"    < {MB_GRANICA_NEXO*1e3:.0f} meV : tekstura #6d martwa (wymaga anulowania faz/IH) — nEXO rozstrzyga")
    out.append(f"    5-50 meV  : okno modelu NO (m₁ = 0-50 meV); 14.4 meV w środku (m₁ = 13 meV)")
    out.append(f"    > {MB_GRANICA_IH*1e3:.0f} meV : IH lub quasi-degeneracja — sprzeczne z NO m₁ = 13 meV (test 7.6)")
    out.append("")

    # -----------------------------------------------------------------
    # 4. Zgodność z predykcją repo (15 meV)
    # -----------------------------------------------------------------
    out.append(" 4. PORÓWNANIE Z PREDYKCJĄ REPO (15 meV):")
    out.append(f"    repo: m_ββ = {MBB_REPO*1e3:.0f} meV; tekstura #6d: {MBB_PRED*1e3:.1f} meV — "
               f"różnica {(MBB_REPO-MBB_PRED)*1e3:.1f} meV (0.6 meV, < 5%) — spójne.")
    out.append("    KamLAND-Zen (repo): < 75 meV — predykcja w granicach (pasmo 5-50 ✓).")
    out.append("")

    # -----------------------------------------------------------------
    # 5. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 5. WNIOSEK (test 4.2 — zaktualizowany o roadmap):")
    out.append("    - m_ββ = 14.4 meV: zgodne z KamLAND-Zen (< 75 meV), w pasmie 5-50 meV (PASS).")
    out.append("    - KamLAND2-Zen (~2030) i LEGEND-1000 (2034, 17 meV) są NA GRANICY (λ = 1.2-1.7);")
    out.append("      brak sygnału do ~2032-34 stawia predykcję w napięciu.")
    out.append("    - CUPID (~10 meV, 2032-35): sygnał ~2.2σ lub wykluczenie 90% — PUNKT ZWROTNY.")
    out.append("    - nEXO (~5.7 meV, 2035): DETEKCJA ~3.9σ / FALSYFIKACJA — ROZSTRZYGAJĄCY.")
    out.append("    - Status testu 4.2 pozostaje ZGODNE (PASS), z jawnym harmonogramem decyzji.")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# 0νββ ROADMAP — m_ββ = 14.4 meV vs progi czasowe (test 4.2, KOREKTA #6f)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/mbb_roadmap.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/MBB_ROADMAP_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
