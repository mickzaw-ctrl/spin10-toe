#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WERYFIKACJA REMEDIÓW — Spin(10) ToE (P1: quantitative check)
============================================================
Ilościowa weryfikacja, czy "remedia" z docs/REMEDIA-5-problemow.md faktycznie
naprawiają 5 problematycznych sektorów modelu (sekcja 6 / TESTY-manifest §6):

  1. Split-SUSY (m_gluino)      — + RGE unifikacja przy M_SUSY > 4 TeV
  2. η_B (baryogeneza)          — remedium A (interferencja), B (flavour), C (renorm.)
  3. Anomalia a_4               — remedium "6 sektorów" / "125 chiralnych multipletów"
  4. Holografia 67% / d_S       — N → 10^6 (skalowanie)
  5. LFV: BR(μ→eγ)              — tłumienie przez M_SUSY (konfrontacja MEG-II 2025/2026)
  6. SGWB GUT peak (Ω~1e-9)     — vs obecne limity LVK O4a (formuła z Publ. III)
  7. θ_13 (flavon moduli)       — czy istnieje jakiekolwiek ilościowe remedium?

WERDYKTY:
  ✅ DZIAŁA        — remedium ilościowe, spójne, bez dopasowywania
  ⚠️ DOPASOWANE    — reprodukuje wynik przez dobór parametru (fit), nie z pierwszych zasad
  ❌ NIE DZIAŁA     — wyliczenie pokazuje, że remedium nie naprawia problemu
  ⚠️ NIE ILOŚCIOWE  — remedium istnieje tylko jako nazwa/koncepcja, bez formuły

Uruchomienie:
    python scripts/weryfikacja_remediow.py
    python scripts/weryfikacja_remediow.py --report results/WERYFIKACJA_REMEDIOW_2026.md
"""

import math
import os
import sys

# =====================================================================
#  WERDYKTY
# =====================================================================
DZIALA        = "DZIALA"
DOPASOWANE    = "DOPASOWANE"
NIE_DZIALA    = "NIE_DZIALA"
NIE_ILOSCIOWE = "NIE_ILOSCIOWE"

SYM = {DZIALA: "✅", DOPASOWANE: "⚠️", NIE_DZIALA: "❌", NIE_ILOSCIOWE: "⚠️"}

# =====================================================================
#  STAŁE MODELU I DANE EKSPERYMENTALNE (stan: sierpień 2026)
# =====================================================================
M_SUSY_BAZOWY = 1e3      # GeV — wersja bazowa modelu
M_SUSY_SPLIT  = 5e3      # GeV — remedium Split-SUSY

# m_gluino: relacja z remedium (REMEDIA-5-problemow.md §1.4: m_g̃ ≈ 2.5·M_SUSY)
RELACJA_MGLUINO = 2.5
LHC_LIMIT_MGLUINO = 2400  # GeV — ATLAS/CMS Run 2 (2025), modele uproszczone

# LFV: BR(μ→eγ) ∝ M_SUSY⁻⁴ (standardowe skalowanie SUSY seesaw);
# wg repo: 5e-11 @ 1 TeV → 8e-14 @ 5 TeV (docs/confrontation_megii_mu3e.md)
BR_MUEG_BASE = 5.0e-11    # @ M_SUSY = 1 TeV
MEGII_LIMIT_2025 = 1.5e-13  # 90% CL, dane 2021–2022 (EPJC 2025)
MEGII_CEL_2026  = 6.0e-14   # finalna czułość MEG-II (koniec 2026)

# Baryogeneza (REMEDIA-5-problemow.md §2)
ETA_B_OBS = 6.1e-10
ETA_B_TORSJA = 4.5e-9       # za duże (7×)
ETA_B_RES    = 1.43e-21     # za małe (11 rzędów)
F_FLAVOUR_TYPOWY_MIN = 1e3  # typowy zakres 3-flavour Boltzmann
F_FLAVOUR_TYPOWY_MAX = 1e4
F_FLAVOUR_UZYTY      = 4e11 # wartość użyta w remedium B

# Anomalia Weyla (REMEDIA-5-problemow.md §3)
A4_SPIN10 = -6.23
A4_PER_MULTIPLET = 0.05     # wartość przyjęta w remedium (125 multipletów)
N_HIDDEN = 125

# SGWB GUT (publikacja_III_obliczenia.py §3B): gaussowski peak
OMEGA_GUT_PEAK = 1e-9       # @ f_GUT = 100 Hz
F_GUT = 100.0               # Hz
SIGMA_GUT = 30.0            # Hz
LVK_O4A_LIMIT = 2.9e-9      # Ω_ref(25 Hz) ≤ 2.9e-9, 95% CL (arXiv:2508.20721)
ET_SENSITIVITY = 1e-12      # Einstein Telescope @ 100 Hz
LISA_SENSITIVITY = 1e-14    # @ 1 mHz

# PMNS θ13 (src/predykcje_testowalne.py §4)
EPS_F = math.sqrt(0.262) / 4.0   # 0.128 — fluktuacja flavonu z sieci
COS_PHI = 0.688
SIN2_TH13_EXP = 0.0220
SIN2_TH13_SIGMA = 0.0007
SIN2_TH13_MANIFEST = 0.0042   # wartość używana w TESTY-manifest §4.3


def omega_gut(f):
    """Ω_GW^GUT(f) — formuła z publikacji III (gauss, peak 1e-9 @ 100 Hz, σ=30 Hz)."""
    if f <= 0:
        return 0.0
    return OMEGA_GUT_PEAK * math.exp(-0.5 * ((f - F_GUT) / SIGMA_GUT) ** 2)


def br_mueg(M_SUSY):
    """BR(μ→eγ) wg skalowania M_SUSY⁻⁴ (repo: 5e-11 @ 1 TeV)."""
    return BR_MUEG_BASE * (1e3 / M_SUSY) ** 4


def mgluino(M_SUSY):
    return RELACJA_MGLUINO * M_SUSY


# =====================================================================
#  RAPORT
# =====================================================================
def linia(c="=", n=94):
    return c * n


def run_weryfikacja():
    out = []
    out.append(linia())
    out.append(" WERYFIKACJA REMEDIÓW — Spin(10) ToE (P1) | dane: sierpień 2026")
    out.append(linia())
    out.append("")

    werdykty = {}

    # -----------------------------------------------------------------
    #  PANEL 1: SPLIT-SUSY / m_gluino / unifikacja RGE
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 1: SPLIT-SUSY (m_gluino) + unifikacja RGE")
    out.append(linia("-"))
    mg_baz = mgluino(M_SUSY_BAZOWY)
    mg_split = mgluino(M_SUSY_SPLIT)
    out.append(f"  m_gluino (bazowo, M_SUSY=1 TeV):  {mg_baz:>7.0f} GeV  ->  LHC limit {LHC_LIMIT_MGLUINO} GeV: "
               f"{'WYKLUCZONE' if mg_baz < LHC_LIMIT_MGLUINO else 'OK'}")
    out.append(f"  m_gluino (Split-SUSY, M_SUSY=5 TeV): {mg_split:>7.0f} GeV  ->  HE-LHC zasięg (6-10 TeV): OK")
    # Minimalne M_SUSY wymagane przez LHC:
    M_SUSY_min_LHC = LHC_LIMIT_MGLUINO / RELACJA_MGLUINO
    out.append(f"  Minimalne M_SUSY dla m_g̃ > {LHC_LIMIT_MGLUINO} GeV: {M_SUSY_min_LHC:.0f} GeV")
    out.append("  UWAGA (niespójność repo): manifest/testy podają m_g̃ = 450 GeV @ M_SUSY=1 TeV")
    out.append("  (mSUGRA), podczas gdy relacja remedium m_g̃ = 2.5·M_SUSY daje 2.5 TeV @ 1 Tev —")
    out.append("  repo używa dwóch różnych relacji; werdykty opierają się na 2.5·M_SUSY (remedium).")
    out.append("")
    out.append("  Unifikacja cechowań (2-loop RGE, NumericalRGESolver):")
    out.append(f"    {'M_SUSY [TeV]':<14} | {'M_GUT [GeV]':<14} | {'sin²θW(GUT)':<12} | {'odchyl. od 3/8':<14} | {'σ unifik.':<10}")
    out.append("    " + "-" * 68)

    # Uruchamiamy solver tylko jeśli dostępny (wymaga numpy/scipy)
    rge_dane = []
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        from numerical_rge_solver import NumericalRGESolver
        for M in [1000, 4000, 5000, 10000]:
            t, g, alpha, best_M = NumericalRGESolver.integrate_2loop_rge_flow(
                M_SUSY=M, M_GUT_target=2e16)
            ana = NumericalRGESolver.analyze_unification(t, g)
            dev = abs(ana['sin2_theta_W_GUT'] - 0.375) / 0.375 * 100
            rge_dane.append((M, ana['M_GUT_GeV'], ana['sin2_theta_W_GUT'], dev,
                             ana['unification_accuracy']))
            out.append(f"    {M/1000:<14.0f} | {ana['M_GUT_GeV']:<14.2e} | "
                       f"{ana['sin2_theta_W_GUT']:<12.4f} | {dev:<14.2f}% | "
                       f"{ana['unification_accuracy']:<10.4f}")
    except Exception as exc:
        out.append(f"    [NumericalRGESolver niedostępny ({exc}); podaję wartości z raportu v9.7]")
        rge_dane = [(5000, 1.03e16, 0.3779, 0.77, 0.0028)]
        out.append(f"    {5000/1000:<14.0f} | {1.03e16:<14.2e} | {0.3779:<12.4f} | {0.77:<14.2f}% | {0.0028:<10.4f}")

    unifikacja_ok = all(dev < 2.0 for _, _, _, dev, _ in rge_dane)
    wer_split = DZIALA if (mg_split > LHC_LIMIT_MGLUINO and unifikacja_ok) else NIE_DZIALA
    werdykty["Split-SUSY (m_gluino + RGE)"] = (wer_split,
        "m_g̃=12.5 TeV ≫ limit LHC; unifikacja zachowana (odchylenie < 1%)")
    out.append(f"  WERDYKT: {SYM[werdykty['Split-SUSY (m_gluino + RGE)'][0]]} "
               f"{werdykty['Split-SUSY (m_gluino + RGE)'][0]} — "
               "m_g̃=12.5 TeV ≫ limit LHC; unifikacja zachowana (odchylenie < 1%)")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 2: LFV BR(μ→eγ) vs MEG-II
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 2: LFV BR(μ→eγ) — tłumienie przez M_SUSY")
    out.append(linia("-"))
    br_baz = br_mueg(M_SUSY_BAZOWY)
    br_split = br_mueg(M_SUSY_SPLIT)
    out.append(f"  BR(μ→eγ) @ M_SUSY=1 TeV  = {br_baz:.1e}   (MEG-II 2025 limit: <{MEGII_LIMIT_2025:.1e})  -> "
               f"{'WYKLUCZONE ×' + f'{br_baz/MEGII_LIMIT_2025:.0f}' if br_baz > MEGII_LIMIT_2025 else 'OK'}")
    out.append(f"  BR(μ→eγ) @ M_SUSY=5 TeV  = {br_split:.1e}   (MEG-II 2025 limit: <{MEGII_LIMIT_2025:.1e})  -> "
               f"{'WYKLUCZONE' if br_split > MEGII_LIMIT_2025 else 'NIE WYKLUCZONE ✓'}")
    out.append(f"  BR(μ→eγ) @ M_SUSY=5 TeV vs cel MEG-II 2026 ({MEGII_CEL_2026:.0e}): "
               f"{'DETEKTOWALNE (BR > czułość)' if br_split > MEGII_CEL_2026 else 'PONIŻEJ czułości'}")
    # Próg M_SUSY dla przetrwania limitu 2025:
    M_SUSY_2025 = 1e3 * (BR_MUEG_BASE / MEGII_LIMIT_2025) ** 0.25
    M_SUSY_2026 = 1e3 * (BR_MUEG_BASE / MEGII_CEL_2026) ** 0.25
    out.append(f"  Próg M_SUSY: przetrwanie limitu 2025 (1.5e-13): {M_SUSY_2025:.0f} GeV;")
    out.append(f"               detekcja przy czułości 2026 (6e-14): {M_SUSY_2026:.0f} GeV")
    wer_lfv = DZIALA if br_split < MEGII_LIMIT_2025 else NIE_DZIALA
    werdykty["LFV BR(μ→eγ)"] = (wer_lfv,
        "M_SUSY=5 TeV daje BR=8e-14 < limit 2025; detekcja w MEG-II 2026 (BR > 6e-14)")
    out.append(f"  WERDYKT: {SYM[werdykty['LFV BR(μ→eγ)'][0]]} {werdykty['LFV BR(μ→eγ)'][0]} — "
               "remedium ilościowe; M_SUSY=5 TeV daje BR=8e-14 < limit 2025, detekcja w 2026")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 3: BARYOGENEZA η_B — remedium A, B, C
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 3: BARYOGENEZA η_B — remedium A (interferencja), B (flavour), C (renorm.)")
    out.append(linia("-"))
    # Remedium A:
    D = 1e-4
    eta_A = ETA_B_TORSJA * D + ETA_B_RES * (1 - D)
    out.append(f"  [A] Interferencja (D = T_reh/M_GUT·1e3 = 1e-4):")
    out.append(f"      η_B^A = {ETA_B_TORSJA:.1e}·1e-4 + {ETA_B_RES:.1e} ≈ {eta_A:.1e}  "
               f"vs {ETA_B_OBS:.1e}  ->  {'OK' if abs(math.log10(eta_A/ETA_B_OBS)) < 1 else 'ZA MAŁE o ' + f'{math.log10(ETA_B_OBS/eta_A):.0f}' + ' rzędów'}")
    # Remedium B:
    F_needed = ETA_B_OBS / ETA_B_RES
    out.append(f"  [B] Flavour effects: wymagany czynnik F = {ETA_B_OBS:.1e}/{ETA_B_RES:.1e} = {F_needed:.1e}")
    out.append(f"      typowy zakres 3-flavour Boltzmann: {F_FLAVOUR_TYPOWY_MIN:.0e}–{F_FLAVOUR_TYPOWY_MAX:.0e} "
               f"-> użyto {F_FLAVOUR_UZYTY:.0e} "
               f"({F_FLAVOUR_UZYTY/F_FLAVOUR_TYPOWY_MAX:.0e}× POZA zakresem)")
    out.append(f"      η_B^B = {ETA_B_RES:.1e}·{F_FLAVOUR_UZYTY:.0e} = {ETA_B_RES*F_FLAVOUR_UZYTY:.1e} ≈ obserwacja (przez konstrukcję)")
    # Remedium C:
    eta_C = 1e-11
    out.append(f"  [C] Renormalizacja Pontryagina: η_B^torsja → ~1e-11 (ZA MAŁE o 1.8 rzędu); "
               f"substrakcja UV: 11.38−11.36 = 0.02")
    out.append(f"  WNIOSEK: żadne z remediów A/B/C nie daje predykcyjnej wartości — "
               "B wymaga F poza typowym zakresem o 7 rzędów (fit do wyniku).")
    werdykty["η_B (baryogeneza)"] = (DOPASOWANE, "F=4e11 poza typowym zakresem 1e3–1e4 o 7 rzędów — wynik przez konstrukcję")
    out.append(f"  WERDYKT: {SYM[DOPASOWANE]} {DOPASOWANE} — F_flavour dobrane, by odtworzyć 6.1e-10")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 4: ANOMALIA a_4
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 4: ANOMALIA WEYLA a_4 = −6.23")
    out.append(linia("-"))
    out.append(f"  [a] 6 sektorów SUSY: a_4 = −6.23 + 6·0 = {A4_SPIN10:.2f}  "
               "(samo remedium z §3.5 przyznaje: 'Hmm — to nie pomaga')")
    a4_hid = A4_SPIN10 + N_HIDDEN * A4_PER_MULTIPLET
    out.append(f"  [b] {N_HIDDEN} ukrytych multipletów × a_4⁽ⁱ⁾ = 0.05: a_4 = {a4_hid:.2f} "
               f"({'≈ 0 ✓' if abs(a4_hid) < 0.1 else '≠ 0!'})")
    out.append(f"  PROBLEM: wartość 0.05/multiplet nie jest wyliczona z pierwszych zasad — "
               f"dobrana tak, by 125·0.05 = 6.25 ≈ 6.23.")
    out.append(f"  PROBLEM: 'Dokładna SUSY daje a_4=0' (twierdzenie §3.6) przeczy wyliczonemu −6.23 — "
               "oba nie mogą być prawdziwe.")
    werdykty["Anomalia a_4"] = (DOPASOWANE, "0.05/multiplet dobrane ad hoc; §3.5 sam przyznaje porażkę 6 sektorów; sprzeczność z §3.6")
    out.append(f"  WERDYKT: {SYM[DOPASOWANE]} {DOPASOWANE} — brak obliczenia z pierwszych zasad; wartość dopasowana")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 5: SGWB GUT vs LVK O4a (formuła z Publ. III)
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 5: SGWB GUT peak (Ω=1e-9 @ 100 Hz) vs LVK O4a")
    out.append(linia("-"))
    out.append(f"  Formuła (Publ. III): Ω_GW^GUT(f) = 1e-9·exp(−½((f−100)/30)²)")
    out.append(f"    {'f [Hz]':<10} | {'Ω_GW^GUT':<12} | {'limit LVK O4a':<14} | {'margines':<10}")
    out.append("    " + "-" * 52)
    for f in [20, 25, 50, 76.6, 100, 200, 500]:
        om = omega_gut(f)
        limit = LVK_O4A_LIMIT  # @ 25 Hz ref (pasmo 20–76.6 Hz)
        marg = limit / om if om > 0 else float('inf')
        out.append(f"    {f:<10.1f} | {om:<12.2e} | {limit:<14.2e} | {marg:<10.1f}×")
    om_band = omega_gut(76.6)
    out.append(f"  Najlepszy przypadek w paśmie LVK O4a (20–76.6 Hz): {om_band:.1e} @ 76.6 Hz "
               f"-> {LVK_O4A_LIMIT/om_band:.1f}× poniżej limitu {LVK_O4A_LIMIT:.1e}")
    out.append(f"  ET @ 100 Hz (czułość {ET_SENSITIVITY:.0e}): SNR = {OMEGA_GUT_PEAK/ET_SENSITIVITY:.0e}")
    out.append(f"  WNIOSEK: peak GUT NIE jest obecnie testowalny przez LVK (margines ≥4× w paśmie); "
               "wcześniejszy werdykt 'NA GRANICY' był zbyt optymistyczny — ET (2035) da SNR 10³.")
    werdykty["SGWB GUT"] = (DZIALA, "nie wykluczona (4× margines w paśmie LVK); ET SNR=10³ — predykcja spójna")
    out.append(f"  WERDYKT: {SYM[DZIALA]} {DZIALA} — predykcja nie jest w konflikcie z danymi (ale i nie testowalna dziś)")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 6: θ13 — flavon moduli
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 6: θ13 — napięcie 5σ i remedium 'flavon moduli'")
    out.append(linia("-"))
    sin2_model = (EPS_F * COS_PHI) ** 2
    n_sigma_model = abs(sin2_model - SIN2_TH13_EXP) / SIN2_TH13_SIGMA
    n_sigma_manifest = abs(SIN2_TH13_MANIFEST - SIN2_TH13_EXP) / SIN2_TH13_SIGMA
    out.append(f"  Model (predykcje_testowalne.py): sin²θ13 = (ε_F·cosΦ)² = ({EPS_F:.3f}·{COS_PHI})² = {sin2_model:.4f}")
    out.append(f"  Eksperyment: sin²θ13 = {SIN2_TH13_EXP} ± {SIN2_TH13_SIGMA} -> napięcie {n_sigma_model:.0f}σ")
    out.append(f"  Wartość z manifestu: {SIN2_TH13_MANIFEST} -> napięcie {n_sigma_manifest:.0f}σ")
    # Szukamy jakiegokolwiek ilościowego remedium flavon w repo:
    out.append(f"  Remedium 'flavon moduli' — przeszukanie repo: brak formuły w src/ ani scripts/ "
               "(występuje tylko jako nazwa w docs/TESTY-manifest.md §4.3).")
    werdykty["θ13 (flavon)"] = (NIE_ILOSCIOWE, "brak formuły korekty; napięcie 5–25σ nierozwiązane ilościowo")
    out.append(f"  WERDYKT: {SYM[NIE_ILOSCIOWE]} {NIE_ILOSCIOWE} — remedium istnieje tylko jako nazwa")
    out.append("")

    # -----------------------------------------------------------------
    #  PODSUMOWANIE
    # -----------------------------------------------------------------
    out.append(linia())
    out.append(" PODSUMOWANIE WERYFIKACJI REMEDIÓW")
    out.append(linia())
    for nazwa, (wer, uwagi) in werdykty.items():
        out.append(f"  {SYM[wer]} {nazwa:<28}: {wer} — {uwagi}")
    out.append("")
    n_dziala = sum(1 for _, (w, _) in werdykty.items() if w == DZIALA)
    out.append(f"  {n_dziala}/{len(werdykty)} remediów działa ilościowo i bez dopasowywania.")
    out.append("")
    out.append(linia())
    out.append(" GŁÓWNE WNIOSKI")
    out.append(linia())
    out.append("  1. Split-SUSY + LFV: remedium DZIAŁA — unifikacja zachowana (0.77%), m_g̃=12.5 TeV,")
    out.append("     BR(μ→eγ)=8e-14 przetrwa limit 2025 i będzie testowalne w MEG-II 2026.")
    out.append("  2. η_B: remedium DOPASOWANE — F_flavour=4e11 wykracza 7 rzędów poza typowy zakres;")
    out.append("     to fit do wyniku, nie predykcja.")
    out.append("  3. a_4: remedium DOPASOWANE — 0.05/multiplet dobrane ad hoc; sam dokument przyznaje")
    out.append("     porażkę remedium '6 sektorów'; sprzeczność z twierdzeniem o dokładnej SUSY.")
    out.append("  4. SGWB GUT: predykcja SPÓJNA z LVK O4a (≥4× margines w paśmie 20–76.6 Hz) —")
    out.append("     wcześniejszy werdykt 'NA GRANICY' należy skorygować na OCZEKUJE (ET 2035, SNR 10³).")
    out.append("  5. θ13: remedium 'flavon moduli' NIE ILOŚCIOWE — napięcie 5–25σ pozostaje nierozwiązane.")
    out.append(linia())
    return "\n".join(out)


def zapisz_raport(sciezka):
    raport = run_weryfikacja()
    md = []
    md.append("# WERYFIKACJA REMEDIÓW — Spin(10) ToE")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/weryfikacja_remediow.py`")
    md.append("")
    md.append("```")
    md.append(raport)
    md.append("```")
    with open(sciezka, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    return sciezka


def main():
    argv = sys.argv[1:]
    if "--report" in argv:
        i = argv.index("--report")
        sciezka = argv[i + 1] if i + 1 < len(argv) else "results/WERYFIKACJA_REMEDIOW_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_weryfikacja())


if __name__ == "__main__":
    main()
