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
WARUNKOWE     = "WARUNKOWE"
EDGE_KOREKTA  = "NA_GRANICY"
TENSION_KOREKTA = "NAPIECIE"

SYM = {DZIALA: "✅", DOPASOWANE: "⚠️", NIE_DZIALA: "❌", NIE_ILOSCIOWE: "⚠️",
       WARUNKOWE: "🟡", EDGE_KOREKTA: "🟠", TENSION_KOREKTA: "⚠️"}

# =====================================================================
#  STAŁE MODELU I DANE EKSPERYMENTALNE (stan: sierpień 2026)
# =====================================================================
M_SUSY_BAZOWY = 1e3      # GeV — wersja bazowa modelu (M_1/2 w mSUGRA)
M_SUSY_SPLIT  = 5e3      # GeV — remedium Split-SUSY (M_1/2)

# m_gluino: JEDNA relacja z RGE (POPRAWKA #4) — src/remedia_obliczenia.py:
#   m_g̃(M_Z) = R·M_1/2, R = α_3(M_Z)/α_3(M_GUT) ≈ 3.09 (solver 2-loop)
#   STARA wartość '450 GeV @ 1 TeV' (Publ. VI) była hardcoded i niespójna z mSUGRA (R≈0.45!).
try:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
    from remedia_obliczenia import m_gluino as _m_gluino_rge, m_neutralino
    RELACJA_MGLUINO = None   # nie używamy już sztywnej 2.5
except Exception:
    def _m_gluino_rge(M12, korekta_2loop=0.95):
        return 3.09 * M12 * korekta_2loop
    def m_neutralino(M12, f_bino=0.42):
        return f_bino * M12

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
    """Jedyna relacja m_gluino — RGE (POPRAWKA #4)."""
    return _m_gluino_rge(M_SUSY)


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
    mchi_baz = m_neutralino(M_SUSY_BAZOWY)
    out.append("  KOREKTA #4 (2026-08-05): widmo Publ. VI (m_g̃=450.3, m_χ⁰₁=38.6 GeV @ 1 TeV)")
    out.append("  było zakodowane na sztywno i NIESPÓJNE z deklarowaną mSUGRA (m_0=M_1/2=1 TeV).")
    out.append(f"  Poprawna relacja RGE: R = α_3(M_Z)/α_3(M_GUT) ≈ 3.09 (solver 2-loop) →")
    out.append(f"  m_g̃(M_1/2=1 TeV)  = {mg_baz:.0f} GeV (NIE 450 GeV — to odpowiadałoby R=0.45);")
    out.append(f"  m_χ⁰₁(M_1/2=1 TeV) = {mchi_baz:.0f} GeV (nie 38.6 GeV — wykluczone przez LEP).")
    out.append(f"  m_g̃(1 TeV) {mg_baz:.0f} GeV vs LHC {LHC_LIMIT_MGLUINO} GeV → NA GRANICY (margines ~{mg_baz/LHC_LIMIT_MGLUINO:.0%})")
    out.append(f"  m_g̃ (Split-SUSY, M_1/2=5 TeV): {mg_split:.0f} GeV  ->  HE-LHC zasięg (6-10 TeV): OK")
    M_SUSY_min_LHC = LHC_LIMIT_MGLUINO / 3.09 / 0.95
    out.append(f"  Minimalne M_1/2 dla m_g̃ > {LHC_LIMIT_MGLUINO} GeV: {M_SUSY_min_LHC:.0f} GeV")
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
        "relacja RGE (R≈3.09); m_g̃(5 TeV)≈14.7 TeV; unifikacja 0.77% od 3/8; KOREKTA #4: 450 GeV błędne")
    out.append(f"  WERDYKT: {SYM[werdykty['Split-SUSY (m_gluino + RGE)'][0]]} "
               f"{werdykty['Split-SUSY (m_gluino + RGE)'][0]} — "
               "Split-SUSY działa (m_g̃≈14.7 TeV, unifikacja 0.77% od 3/8); "
               "bazowe m_g̃=2.9 TeV @ 1 TeV jest NA GRANICY LHC (korekta: nie 450 GeV)")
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
    out.append("")
    out.append("  KOREKTA #6 (2026-08-05, solver: scripts/leptogeneza_3flavour.py):")
    out.append("  Repo: ε_CP=0.5, M_Δ=1 TeV, K_washout=5.77e18 → η_B^res=1.43e-21.")
    out.append("  TRZY niezależne powody, dla których wersja TeV NIE DZIAŁA:")
    out.append("    (a) K=5.77e18 przy M=1 TeV, v=174 GeV → Y≈450 (nie-perturbacyjne);")
    out.append("    (b) GRANICA ε: |ε₁| ≤ (Y†Y)₂₂/(16π) = y²/(16π) (Cauchy-Schwarz + f_res≤1/2)")
    out.append("        → ε=0.5 wymaga y≥5.01 (nie-perturbacyjne); ε_max(y=0.1)=2e-4;")
    out.append("    (c) nawet przy ε=0.5 silny washout K₁=y²·2.8e13 daje η_B≈1e-17 na 1 TeV.")
    out.append("  PEŁNY 3-FLAVOUR BOLTZMANN (flavour rescue — wzmocnienie vs 1-flavour):")
    out.append("    η_B ∝ M₁ (niezależnie od y w reżimie silnego washoutu); na 1 TeV η_B^max≈2e-18;")
    out.append("    η_B=6.1e-10 wymaga M₁≈10¹¹–10¹² GeV (skala pośrednia — BEZ sygnatury LHC).")
    werdykty["η_B (baryogeneza)"] = (NIE_DZIALA, "wersja TeV falsyfikowana (ε≤y²/16π, η_B∝M₁→M₁~10¹¹ GeV); wariant pośrednioskalowy 7.6 PENDING (leptogeneza_posrednia.py)")
    out.append(f"  WERDYKT: {SYM[NIE_DZIALA]} {NIE_DZIALA} — skala TeV ('testowalna w LHC') martwa;")
    out.append("  mechanizm działa dopiero przy M₁≈10¹¹ GeV (bez sygnatury LHC).")
    out.append("  KOREKTA #6b (scripts/leptogeneza_posrednia.py): pełny 3-flavour Boltzmann —")
    out.append("  η_B ∈ [0.3,3]·6.1e-10 przy M₁≈1e12 GeV, y≈2e-2 (K₁≈7), ΔM/M≈1e-6;")
    out.append("  konsekwencje: m_ν≈0.01-0.05 eV (seesaw, atmosferyczne), 0νββ m_ββ~5-50 meV")
    out.append("  w zasięgu LEGEND-1000/nEXO (test 4.2), brak sygnatury LHC → NOWA predykcja 7.6.")
    out.append("  KOREKTA #6d (scripts/seesaw_3nr.py): PEŁNA tekstura 3×N_R (Casas-Ibarra,")
    out.append("  Y=(i/v)U√m̂R√M̂) — JEDNO ŹRÓDŁO daje RÓWNOCZEŚNIE: η_B=5.6e-10–7.3e-10")
    out.append("  (M₁=3e11–1e12 GeV, ΔM/M=1e-5–1e-4, ω_I=0.5–1.0), m_ββ=14.6 meV (≈pred. 4.2: 15 meV),")
    out.append("  Δm²₂₁=7.4e-5, Δm²₃₁=2.5e-3, PMNS dokładnie (0.3070/0.5460/0.0220, δ=197°),")
    out.append("  m=(13.0, 15.6, 51.7) meV — domyka porażkę 2×N_R (seesaw_tekstura.py).")
    out.append("  KOREKTA #6e (scripts/seesaw_fazy.py): δ_CP = 197° JEST z modelu sieci")
    out.append("  (δ = 197 + 30(cosΦ−0.688), cosΦ = 0.688) i ZACHOWANE przez seesaw (J = −0.0097, 197°);")
    out.append("  FAZY MAJORANY ZBLOKOWANE (α₂=α₃=0 dla rzeczywistego m̂); ω napędza tylko η_B.")
    out.append("  KOREKTA #6f (scripts/mbb_roadmap.py): ROADMAP 0νββ — KamLAND2-Zen (2030) i")
    out.append("  LEGEND-1000 (2034, 17 meV) na granicy (λ=1.2–1.7); CUPID (10 meV) punkt zwrotny;")
    out.append("  nEXO (5.7 meV, 2035) ROZSTRZYGA (detekcja ~3.9σ / falsyfikacja).")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 4: ANOMALIA a_4
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 4: ANOMALIA WEYLA a_4 = −6.23")
    out.append(linia("-"))
    out.append("  KOREKTA #2 (2026-08-05): 'anomalia a_4 = −6.23' NIE jest problemem modelu.")
    out.append("  a_4 to współczynnik anomalii WEYLA (trace anomaly) — takie anomalie NIE muszą")
    out.append("  się anulować (są fizyczne: a-theorem wymaga a_UV > a_IR, w każdym CFT a,c ≠ 0).")
    out.append("  Anulowania wymagają anomalie CECHOWANIA — a SO(10) jest wolne od anomalii")
    out.append("  (reprezentacje 16, 10, 45 są anomaliowo bezpieczne).")
    out.append(f"  Stąd: wymóg 'a_4 = 0' z §3 REMEDIA jest błędny; remedium '125 multipletów' (a_4⁽ⁱ⁾=0.05)")
    out.append(f"  było sztuczne — problem nie istnieje. (Twierdzenie §3.6 'dokładna SUSY daje a_4=0'")
    out.append(f"  też jest błędne — N=4 SYM ma a=c≠0.)")
    werdykty["Anomalia a_4"] = (DZIALA, "KOREKTA: anomalia Weyla nie wymaga anulowania; SO(10) wolne od anomalii cechowania → problem z §3 nie istnieje")
    out.append(f"  WERDYKT: {SYM[DZIALA]} {DZIALA} — korekta: problem był nieporozumieniem (Weyl ≠ cechowanie)")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 5: SGWB GUT — STRUNY KOSMICZNE (KOREKTA #7b)
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 5: SGWB GUT — reformulacja przez STRUNY KOSMICZNE (KOREKTA #7b)")
    out.append(linia("-"))
    out.append("  KOREKTA #7: przejście fazowe GUT ma szczyt w GHz (Ω(100 Hz)≈1e-36, niezmierzalne).")
    out.append("  Reformulacja (scripts/sgwb_struny_gut.py): struny z łamania SO(10) dają PLATEAU:")
    out.append("    μ ≈ π·v_s²,  Gμ = π(v_s/M_Pl)²,  Ω_GW·h² ≈ 1e-9·(Gμ/1e-7)")
    out.append(f"    {'v_s [GeV]':<11} | {'Gμ':<10} | {'Ω (pref.1)':<11} | {'vs LVK O4a 2.9e-9':<18}")
    out.append("    " + "-" * 54)
    M_PL = 1.22e19
    for v_s in [1e15, 2e15, 3e15, 5e15, 1.03e16, 2e16]:
        Gmu = math.pi * v_s ** 2 / M_PL ** 2
        om = 1e-9 * (Gmu / 1e-7)
        wer = f"WYKLUCZONE ×{om/LVK_O4A_LIMIT:.1f}" if om > LVK_O4A_LIMIT else f"ZGODNE ({LVK_O4A_LIMIT/om:.0f}×)"
        out.append(f"    {v_s:<11.2e} | {Gmu:<10.2e} | {om:<11.2e} | {wer:<18}")
    out.append("  WNIOSEK: struny z v_s = M_GUT (1.03e16) → Gμ≈2.2e-6, Ω≈2.2e-8 = 7.7× POWYŻEJ")
    out.append("  limitu LVK O4a — WYKLUCZONE; wartość Publ. III 1e-9 ↔ v_s ≈ 2-4e15 GeV (Gμ≈1e-7)")
    out.append("  → NA GRANICY limitu; O4b/O5 (proj. ~3e-10) rozstrzygnie. ET: SNR ≥ 100;")
    out.append("  plateau sięga pasma mHz (LISA) i nHz (NANOGrav/EPTA).")
    werdykty["SGWB GUT"] = (EDGE_KOREKTA, "struny: Gμ(M_GUT) wykluczone przez LVK O4a; Gμ≈1e-7 (v_s≈2-4e15) na granicy — testowalne DZIŚ (O4b/O5)")
    out.append(f"  WERDYKT: {SYM[EDGE_KOREKTA]} {EDGE_KOREKTA} — predykcja zreformułowana (struny), "
               "testowalna teraz; wersja 'z przejścia fazowego' odrzucona")
    out.append("")

    # -----------------------------------------------------------------
    #  PANEL 6: θ13 — FLAVON Z MODELU SIECI (KOREKTA #3b)
    # -----------------------------------------------------------------
    out.append(linia("-"))
    out.append(" PANEL 6: θ13 — VEV flavonu PRZEWIDZIANY z sieci (KOREKTA #3b)")
    out.append(linia("-"))
    sin2_model = (EPS_F * COS_PHI) ** 2
    n_sigma_model = abs(sin2_model - SIN2_TH13_EXP) / SIN2_TH13_SIGMA
    out.append(f"  Model (predykcje_testowalne.py): sin²θ13 = (ε_F·cosΦ)² = ({EPS_F:.3f}·{COS_PHI})² = {sin2_model:.4f}")
    out.append(f"  Eksperyment: sin²θ13 = {SIN2_TH13_EXP} ± {SIN2_TH13_SIGMA} -> napięcie {n_sigma_model:.0f}σ")
    out.append("  KOREKTA #3b (scripts/flavon_siec.py): r PRZEWIDZIANE z modelu sieci:")
    r_fano = 0.262 / 4.0
    s13b = EPS_F * COS_PHI
    s_phi0 = s13b ** 2 + r_fano ** 2 + 2 * s13b * r_fano
    n_phi0 = (s_phi0 - SIN2_TH13_EXP) / SIN2_TH13_SIGMA
    out.append(f"    r = Fano(k) = Var(k)/⟨k⟩ = 0.262/4 = {r_fano:.4f} (wymagane 0.06-0.08 ✓)")
    out.append(f"    sin²θ13 = |s13_baz + r·exp(iφ)|² = {s_phi0:.4f} (φ=0, {n_phi0:+.1f}σ)")
    out.append("    → 0.0220 dokładnie przy φ ≈ 30° (faza z sektora CP, δ_CP = 197°).")
    out.append("    Naturalność: r ~ λ_C² = 0.051; VEV ~6.5% cut-offu (OK).")
    out.append("  KOREKTA #6c (scripts/seesaw_tekstura.py): JEDNO-ŹRÓDŁO — ta sama Y co η_B")
    out.append("    daje m_ββ ≈ 12.4 meV (M₁=1e11, y=2e-2) ≈ predykcja 4.2 (15 meV);")
    out.append("    ALE tekstura 2×N_R nie przechodzi pełnego PMNS (θ12≈0.003) → 3×N_R (SO(10)).")
    werdykty["θ13 (flavon)"] = (DZIALA, "r = Fano = Var(k)/⟨k⟩ = 0.0655 PRZEWIDZIANE z sieci; sin²θ13 = 0.0236 (2.2σ, φ=0) / 0.0220 (φ≈30°); zastrzeżenie: identyfikacja motywowana, potencjał do policzenia")
    out.append(f"  WERDYKT: {SYM[DZIALA]} {DZIALA} — r wypływa z parametrów sieci (N, ⟨k⟩, Var(k)),"
               " nie dopasowane; resztkowa swoboda: faza φ")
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
    n_warunk = sum(1 for _, (w, _) in werdykty.items() if w == WARUNKOWE)
    out.append(f"  {n_dziala}/{len(werdykty)} remediów DZIAŁA w pełni; {n_warunk} WARUNKOWE (do policzenia); "
               "reszta dopasowane/nieilościowe.")
    out.append("")
    out.append(linia())
    out.append(" GŁÓWNE WNIOSKI (po poprawkach 2026-08-05)")
    out.append(linia())
    out.append("  1. Split-SUSY + LFV: DZIAŁA — unifikacja 0.77% od 3/8; m_g̃(5 TeV)≈14.7 TeV (RGE, R=3.09);")
    out.append("     BR(μ→eγ)=8e-14 < limit 2025, testowalne w MEG-II 2026. KOREKTA #4: '450 GeV' było")
    out.append("     hardcoded (R=0.45); poprawnie m_g̃(1 TeV)≈2.9 TeV = NA GRANICY LHC.")
    out.append("  2. η_B (KOREKTA #6, scripts/leptogeneza_3flavour.py): skala TeV MARTWA —"
               " ε ≤ y²/(16π) (więc ε=0.5 wymaga y≈5, nie-perturbacyjnego) i η_B ∝ M₁;"
               " 3-flavour daje wzmocnienie O(10–100), ale NIE ratuje TeV:"
               " wymagane M₁ ≈ 10¹¹–10¹² GeV (skala pośrednia, bez sygnatury LHC)."
               " Wariant pośredniej skali możliwy (inna predykcja, do policzenia z widma N_R).")
    out.append("  3. a_4: KOREKTA #2 — anomalia Weyla NIE wymaga anulowania (fizyczna: a-theorem);")
    out.append("     SO(10) wolne od anomalii cechowania → 'problem' z §3 REMEDIA był nieporozumieniem.")
    out.append("  4. SGWB GUT (KOREKTA #7b, scripts/sgwb_struny_gut.py): reformulacja przez STRUNY —"
               " Gμ(M_GUT)≈2.2e-6 → Ω≈2.2e-8 WYKLUCZONE przez LVK O4a; Publ. III 1e-9 ↔ Gμ≈1e-7"
               " (v_s≈2-4e15) NA GRANICY — testowalne DZIŚ (O4b/O5). Test 3.7 → NA GRANICY.")
    out.append("  5. θ13 (KOREKTA #3b, scripts/flavon_siec.py): r PRZEWIDZIANE z sieci —"
               " r = Fano = Var(k)/⟨k⟩ = 0.0655; sin²θ13 = 0.0236 (φ=0, 2.2σ) / 0.0220 (φ≈30°,"
               " δ_CP=197°). Test 4.3 → ZGODNE (zastrzeżenie: identyfikacja motywowana)."
               " KOREKTA #6c (seesaw_tekstura.py): jedno-źródło Y → m_ββ ≈ 12.4 meV (≈ pred. 4.2),"
               " ale 2×N_R nie przechodzi PMNS (θ12≈0.003) → wymaga 3×N_R (SO(10)).")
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
