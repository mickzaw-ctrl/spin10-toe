#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
torsja_iupui.py
===============
KOREKTA #9 — TORSJA JAKO 5. SIŁA: α₅ vs REALNE granice ISL (test 4.9, IUPUI).

KOREKTA (2026-08-05): manifest/engine podawały "IUPUI czułość α₅ < 10^-6, W ZASIĘGU, NA GRANICY".
FAKT: eksperyment IUPUI to MIKROELEKTROMECHANICZNY OSCYLATOR TORSYJNY (MEMS) mierzący
w zakresie λ = 30 nm – 8 μm (Chen et al., PRL 2016 — "Stronger Limits on Hypothetical
Yukawa Interactions in the 30-8000 nm Range"). W tym zakresie granice α są SŁABE:
  λ = 10 μm  → |α| < 1.4×10^4 (microcantilever, Colorado/IUPUI-class)
  λ = 1 μm   → |α| ~ 10^4-10^6 (IUPUI MEMS — najsłabsze w całym zakresie)
Predykcja α₅ = 1e-6 jest tam ~10-11 rzędów PONIŻEJ granic — NIEtestowalna przez IUPUI.

RELEWANTNE granice (Yukawa α, 95% CL — torsion balance, nie IUPUI):
  Eöt-Wash (UW, 2020): |α| ~ 1 wykluczone do λ < 38.6 μm
  HUST (2020, PRL 124.051301): |α| ≤ 1 do λ = 48 μm; najsilniejsze granice 70-300 μm
  HUST (propozycja 2022): poprawa ~10× przy λ ≈ 300 μm (α ~ 1e-5)
  ~1 mm: α < ~10^-4 (HUST-class)

WNIOSEK: predykcja α₅ = 1e-6 jest BEZPIECZNA wobec WSZYSTKICH obecnych granic
(margines ≥ 100× przy λ₅ = 1 mm; ogromny przy μm). IUPUI jej NIE testuje.
Testowalność wymaga ~10-100× poprawy czułości torsion balance w 100 μm - 1 mm.

Uruchomienie:
    python scripts/torsja_iupui.py [--report results/TORSJA_IUPUI_2026.md]
"""

import math
import os
import sys

# =====================================================================
#  GRANICE α_max(λ) — punkty zaczepienia (95% CL, publikowane)
#  (λ, α_max): interpolacja log-log między punktami
# =====================================================================
ANCHORY = [
    (1.0e-6,  1.0e6),    # 1 μm — IUPUI MEMS (rzęd wielkości, ekstrapolacja z 10 μm)
    (1.0e-5,  1.4e4),    # 10 μm — microcantilever (Colorado/IUPUI-class)
    (3.86e-5, 1.0),      # 38.6 μm — Eöt-Wash (UW 2020)
    (4.8e-5,  1.0),      # 48 μm — HUST 2020 (PRL 124.051301)
    (1.6e-4,  1.0e-4),   # 160 μm — HUST (najsilniejsze, ~1e-4)
    (3.0e-4,  5.0e-5),   # 300 μm — HUST (propozycja 2022: poprawa ~10× → 1e-5)
    (1.0e-3,  1.0e-4),   # 1 mm — HUST-class
    (1.0e-2,  1.0e-4),   # 1 cm — HUST-class
]

# Predykcja modelu (repo):
ALPHA5_REPO = 1.0e-6
LAMBDA5_MM = 1.0e-3     # module: λ₅ = 1 mm (spin10_engine_v9.py default)
LAMBDA5_UM = 1.0e-6     # manifest: "α₅ ~ 1e-6 na skali μm" (niespójność!)

# Parametry sieci (do dyskusji wyprowadzenia α₅):
T2_RMS = 0.1959         # RMS torsji (Publ. III)
EPS_F = math.sqrt(0.262) / 4.0   # 0.128 — fluktuacja flavonu


def alpha_max(lam):
    """Interpolacja log-log granicy α_max(λ) [95% CL]."""
    if lam <= ANCHORY[0][0]:
        return ANCHORY[0][1]
    if lam >= ANCHORY[-1][0]:
        return ANCHORY[-1][1]
    for i in range(len(ANCHORY) - 1):
        l1, a1 = ANCHORY[i]
        l2, a2 = ANCHORY[i + 1]
        if l1 <= lam <= l2:
            t = (math.log10(lam) - math.log10(l1)) / (math.log10(l2) - math.log10(l1))
            return 10 ** (math.log10(a1) + t * (math.log10(a2) - math.log10(a1)))
    return 1.0


def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" TORSJA JAKO 5. SIŁA — α₅ vs REALNE granice ISL (test 4.9, KOREKTA #9)")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. KOREKTA: czym JEST IUPUI
    # -----------------------------------------------------------------
    out.append(" 1. KOREKTA #9 — CZYM JEST IUPUI:")
    out.append("    IUPUI = MIKROELEKTROMECHANICZNY OSCYLATOR TORSYJNY (MEMS)")
    out.append("    → zakres λ = 30 nm – 8 μm (Chen et al., PRL 2016).")
    out.append("    W tym zakresie granice α są SŁABE (Yukawa ~G w μm: |α| < 1.4e4 @ 10 μm).")
    out.append("    Repo ('IUPUI czułość α₅ < 10^-6, W ZASIĘGU') było BŁĘDNE: α₅ = 1e-6")
    out.append("    jest 10-11 rzędów poniżej granic IUPUI — IUPUI NIE MOŻE jej testować.")
    out.append("    Relewantne: torsion balance HUST/Eöt-Wash w 100 μm - 1 mm.")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Krzywa graniczna α_max(λ)
    # -----------------------------------------------------------------
    out.append(" 2. KRZYWA GRANICZNA α_max(λ) [95% CL, punkty publikowane]:" )
    out.append(f"    {'λ':<10} | {'α_max':<10} | {'źródło'}")
    out.append("    " + "-" * 44)
    for lam, amax in ANCHORY:
        src = {1e-6: "IUPUI MEMS (rząd wielkości)", 1e-5: "microcantilever",
               3.86e-5: "Eöt-Wash 2020", 4.8e-5: "HUST 2020",
               1.6e-4: "HUST (najsilniejsze)", 3e-4: "HUST (proj. 2022)",
               1e-3: "HUST-class", 1e-2: "HUST-class"}.get(lam, "")
        out.append(f"    {lam:<10.0e} | {amax:<10.1e} | {src}")
    out.append("")

    # -----------------------------------------------------------------
    # 3. Predykcja modelu vs granice — marginesy
    # -----------------------------------------------------------------
    out.append(" 3. PREDYKCJA MODELU (α₅ = 1e-6) vs GRANICE:")
    out.append(f"    {'λ₅':<10} | {'α_max(λ₅)':<11} | {'margines':<9} | {'status'}")
    out.append("    " + "-" * 48)
    for lam, nazwa in [(1e-6, "1 μm (manifest)"), (1e-5, "10 μm"),
                       (1e-4, "100 μm"), (LAMBDA5_MM, "1 mm (module)")]:
        amax = alpha_max(lam)
        marg = amax / ALPHA5_REPO
        st = "BEZPIECZNA (nietestowalna)" if marg > 1e3 else (
            "BEZPIECZNA (margines)" if marg > 10 else "NA GRANICY (wymaga poprawy)")
        out.append(f"    {lam:<10.0e} | {amax:<11.1e} | {marg:<9.1e} | {st}  ({nazwa})")
    out.append("")

    # -----------------------------------------------------------------
    # 4. Niespójność repo: λ₅ = 1 mm vs "na skali μm"
    # -----------------------------------------------------------------
    out.append(" 4. NIESPÓJNOŚĆ REPO:")
    out.append("    - spin10_engine_v9.py (TorsionFifthForceModule): λ₅ = 1 mm (default).")
    out.append("    - docs/MANIFEST-konfrontacji.md: 'α₅ ~ 10^-6 na skali μm'.")
    out.append("    - tests/test_falsyfikacji.py (4.9): 'α₅ ~ 1e-6 na skali μm'.")
    out.append("    → wymaga ujednolicenia: predykcja centralna λ₅ = 1 mm, α₅ = 1e-6;")
    out.append("      'μm' w opisach to zakres oddziaływania (Yukawa tłumiona e^{-r/λ₅}),")
    out.append("      nie λ₅. (Yukawa przy r = 1 μm: e^{-1e-6/1e-3} ≈ 0.999 — bez tłumienia.)")
    out.append("")

    # -----------------------------------------------------------------
    # 5. Wyprowadzenie α₅ z torsji — status
    # -----------------------------------------------------------------
    out.append(" 5. WYPROWADZENIE α₅ Z TORSJI (status):")
    out.append(f"    Repo: α₅ = {ALPHA5_REPO:.0e} — ZAŁOŻONE (TorsionFifthForceModule default),")
    out.append("    nie wyprowadzone. Parametry sieci: T²_rms = " + f"{T2_RMS}" + ", ε_F = " + f"{EPS_F:.3f}")
    # kilka możliwych zależności:
    a1 = (T2_RMS * EPS_F) ** 2
    a2 = T2_RMS ** 2 * EPS_F ** 2 / (4 * math.pi)
    a3 = (T2_RMS ** 2) / (4 * math.pi) * (1e-3 / 1e-3) ** 2   # znormalizowane λ₅
    out.append(f"    Kandydaci: (T²·ε)² = {a1:.1e}; (T²·ε)²/4π = {a2:.1e}; T⁴/4π = {a3:.1e}")
    out.append("    → żaden nie daje 1e-6 wprost; potrzebny mechanizm (masa torsji m₅ = 1/λ₅,")
    out.append("    sprzężenie do fermionów) z lagranżjanu modelu — poza zakresem repo.")
    out.append("    Analiza fenomenologiczna (α₅, λ₅ wolne) — standardowe traktowanie.")
    out.append("")

    # -----------------------------------------------------------------
    # 6. Punkty decyzyjne / ścieżka testowalności
    # -----------------------------------------------------------------
    out.append(" 6. ŚCIEŻKA TESTOWALNOŚCI α₅ = 1e-6 @ λ₅ = 1 mm:")
    out.append("    - Obecnie: BEZPIECZNA (margines ~100× przy 1 mm, HUST-class α_max ≈ 1e-4).")
    out.append("    - HUST propozycja 2022 (32-symetryczny attractor): poprawa ~10× przy 300 μm")
    out.append("      (α_max ~ 5e-6) — nadal 5× za słaba na 1e-6.")
    out.append("    - Wymagane: ~10-100× poprawa torsion balance w 100 μm - 1 mm")
    out.append("      (kriogeniczne / lewitowane propozycje) → test ~2030+.")
    out.append("    - IUPUI/MEMS (30 nm - 8 μm): NIE testuje (α_max ~ 10^4-10^6 w tym zakresie).")
    out.append("")

    # -----------------------------------------------------------------
    # 7. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 7. WNIOSEK (test 4.9):")
    out.append("    - KOREKTA: 'IUPUI NA GRANICY / wynik lada dzień' było błędne — IUPUI mierzy")
    out.append("      30 nm - 8 μm z α_max ~ 10^4-10^6; α₅ = 1e-6 tam NIETESTOWALNA.")
    out.append("    - Predykcja α₅ = 1e-6 @ 1 mm jest ZGODNA ze wszystkimi granicami ISL")
    out.append("      (margines ≥ 100×) — status: OCZEKUJE (nie NA GRANICY).")
    out.append("    - Testowalność: HUST-class upgrade ~10-100× (propozycja 2022: 10× przy 300 μm)")
    out.append("      → możliwa ~2030+. IUPUI nie jest właściwym eksperymentem.")
    out.append("    - Niespójność λ₅ (1 mm module vs μm manifest) do naprawy w repo.")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# TORSJA JAKO 5. SIŁA — α₅ vs granice ISL (test 4.9, KOREKTA #9)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/torsja_iupui.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/TORSJA_IUPUI_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
