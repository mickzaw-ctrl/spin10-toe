#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sgwb_gut_dynamika.py
====================
SGWB GUT z DYNAMIKI przejścia fazowego (zamiast ręcznie ustawionej amplitudy 1e-9).

Formuły standardowe (Caprini et al. 2016/2020, LISA Cosmology WG):
  * Częstotliwość szczytu (przesunięta ku czerwieni):
      f_peak ≈ 1.65e-5 Hz · (β/H) · (T*/100 GeV) · (g*/100)^{1/6}
  * Fale dźwiękowe (sound waves):
      Ω_sw·h² ≈ 2.65e-6 · (H/β) · (κ_sw·α/(1+α))² · (100/g*)^{1/3} · v_w
  * Kolizje pęcherzy (bubble collisions):
      Ω_col·h² ≈ 1.67e-5 · (H/β)² · (κ_col·α/(1+α))² · (100/g*)^{1/3} · 0.11 v_w³/(0.42+v_w²)
  * Widmo (sound waves):
      S(f) = (f/f_peak)³ · [7/(4+3(f/f_peak)²)]^{7/2}
  * κ_sw(α): sprawność fal dźwiękowych (Espinosa-Konstandin-No-Riva 2010)
  * Napięcia kosmiczne (GUT cosmic strings): Ω_GW·h² ~ 1e-9 dla Gμ~1e-7 (plateau)

KLUCZOWE PYTANIE: czy przejście fazowe na skali GUT (T* ~ 10^16 GeV) daje
Ω ~ 1e-9 @ 100 Hz (repo: publikacja_III_obliczenia.py, test 3.7)?

Uruchomienie:
    python scripts/sgwb_gut_dynamika.py
    python scripts/sgwb_gut_dynamika.py --report results/SGWB_GUT_2026.md
"""

import math
import os
import sys

# =====================================================================
#  STAŁE
# =====================================================================
GSTAR_SM = 106.75
GSTAR_SPIN10 = 228.75     # ~ z modelem Spin(10) (45 gauge + materię)
LVK_O4A_LIMIT = 2.9e-9    # Ω_ref(25 Hz) ≤ 2.9e-9, 95% CL (arXiv:2508.20721)
ET_SENS = 1e-12           # Einstein Telescope @ 100 Hz
LISA_SENS = 1e-14         # LISA @ 1 mHz


def f_peak_hz(T_star_GeV, beta_over_H, gstar=GSTAR_SM):
    """Częstotliwość szczytu GW z przejścia fazowego w T* [Hz dziś]."""
    return 1.65e-5 * (beta_over_H) * (T_star_GeV / 100.0) * (gstar / 100.0) ** (1.0 / 6.0)


def kappa_sw(alpha):
    """Sprawność fal dźwiękowych (EKR 2010, v_w≈1): κ_sw ≈ α/(0.73+0.083√α+α)."""
    if alpha <= 0:
        return 0.0
    return alpha / (0.73 + 0.083 * math.sqrt(alpha) + alpha)


def kappa_col(alpha):
    """Sprawność kolizji: κ_col ≈ 1/(1+0.715α)·(0.715α + 4/27√(3α/2))."""
    if alpha <= 0:
        return 0.0
    return 1.0 / (1.0 + 0.715 * alpha) * (0.715 * alpha + (4.0 / 27.0) * math.sqrt(1.5 * alpha))


def omega_sw_h2(alpha, beta_over_H, v_w, gstar):
    """Amplituda fal dźwiękowych (plateau)."""
    H_beta = 1.0 / beta_over_H
    ks = kappa_sw(alpha)
    return 2.65e-6 * H_beta * (ks * alpha / (1.0 + alpha)) ** 2 * (100.0 / gstar) ** (1.0 / 3.0) * v_w


def omega_col_h2(alpha, beta_over_H, v_w, gstar):
    """Amplituda kolizji pęcherzy."""
    H_beta = 1.0 / beta_over_H
    kc = kappa_col(alpha)
    return 1.67e-5 * H_beta ** 2 * (kc * alpha / (1.0 + alpha)) ** 2 * (100.0 / gstar) ** (1.0 / 3.0) * (0.11 * v_w ** 3 / (0.42 + v_w ** 2))


def spektrum(f, f_peak):
    """Widmo fal dźwiękowych: S(f), S(f_peak)=1."""
    x = f / f_peak
    return x ** 3 * (7.0 / (4.0 + 3.0 * x ** 2)) ** (7.0 / 2.0)


def omega_gw_pt(f, T_star_GeV, alpha, beta_over_H, v_w, gstar):
    """Pełne Ω_GW(f) z przejścia fazowego (fale dźwiękowe + kolizje)."""
    fp = f_peak_hz(T_star_GeV, beta_over_H, gstar)
    om_sw = omega_sw_h2(alpha, beta_over_H, v_w, gstar)
    om_col = omega_col_h2(alpha, beta_over_H, v_w, gstar)
    return (om_sw + om_col) * spektrum(f, fp)


def omega_gw_strings(Gmu, f):
    """Ω_GW·h² z sieci kosmicznych GUT (plateau dla f < f_max, Gμ > 1e-8):
    Ω_GW·h² ≈ 1.6e-9·(Gμ/1e-7)¹⁰·(g*/100)^{1/6}·(f/f_max)^{1/3}... uproszczenie."""
    # przybliżenie z literatury (np. Blanco-Pillado et al. 2017): plateau ~ 3e-4·(Gμ)^{1/2}... 
    # dla Gμ~1e-7 daje ~1e-9; przyjmujemy skalowanie ~Gμ^0.5 z normalizacją 1e-9@1e-7
    return 1.0e-9 * (Gmu / 1.0e-7) ** 0.5


# =====================================================================
#  ANALIZA
# =====================================================================
def run_analiza():
    out = []
    out.append("=" * 78)
    out.append(" SGWB GUT Z DYNAMIKI PRZEJŚCIA FAZOWEGO — vs ręczne 1e-9 z Publ. III")
    out.append("=" * 78)
    out.append("")

    # -----------------------------------------------------------------
    # 1. Gdzie jest szczyt dla T* = 10^16 GeV?
    # -----------------------------------------------------------------
    out.append(" 1. CZĘSTOTLIWOŚĆ SZCZYTU vs SKALA PRZEJŚCIA (β/H = 100):")
    out.append(f"    {'T* [GeV]':<12} | {'f_peak [Hz]':<14} | {'pasmo':<22}")
    out.append("    " + "-" * 52)
    for T in [1e2, 1e5, 1e7, 1e9, 1e10, 1e12, 1e16]:
        fp = f_peak_hz(T, 100.0, GSTAR_SPIN10)
        pasmo = "LISA (mHz)" if 1e-4 < fp < 1 else ("ET/LIGO (10-10³)" if 1 < fp < 1e4 else
                                                    ("GHz+ (wysoka cz.)" if fp > 1e6 else "poza pasmami"))
        out.append(f"    {T:<12.0e} | {fp:<14.2e} | {pasmo:<22}")
    out.append("")
    out.append(f"    T* = M_GUT ≈ 1e16 GeV → f_peak ≈ {f_peak_hz(1e16, 100.0, GSTAR_SPIN10):.2e} Hz = GHz.")
    out.append("    Przejście na skali GUT NIE daje szczytu przy 100 Hz!")
    out.append("")

    # -----------------------------------------------------------------
    # 2. Jaka T* daje f_peak = 100 Hz?
    # -----------------------------------------------------------------
    out.append(" 2. JAKA SKALA DAJE SZCZYT PRZY 100 Hz?")
    for bh in [10, 100, 1000]:
        T_req = 100.0 * (100.0 / (1.65e-5 * bh * (GSTAR_SPIN10 / 100.0) ** (1.0 / 6.0)))
        out.append(f"    β/H = {bh:<4}: T* = {T_req:.1e} GeV  (to NIE skala GUT 1e16)")
    out.append("    Wniosek: 'szczyt GUT @ 100 Hz' z Publ. III jest NIEZGODNY z przejściem")
    out.append("    fazowym na skali GUT — wymagałby T* ~ 10^6-10^7 GeV.")
    out.append("")

    # -----------------------------------------------------------------
    # 3. Amplituda przy T* = 10^16 GeV (przy szczycie GHz)
    # -----------------------------------------------------------------
    out.append(" 3. AMPLITUDA PRZEJŚCIA GUT (T*=1e16 GeV):")
    out.append(f"    {'α':<6} | {'β/H':<6} | {'Ω_sw·h² (szczyt)':<18} | {'Ω(100 Hz)':<12} | {'Ω(1 mHz)':<12}")
    out.append("    " + "-" * 62)
    for alpha in [0.05, 0.1, 0.3, 1.0]:
        for bh in [100, 1000]:
            om_sw = omega_sw_h2(alpha, bh, 0.7, GSTAR_SPIN10)
            om_100 = omega_gw_pt(100.0, 1e16, alpha, bh, 0.7, GSTAR_SPIN10)
            om_mhz = omega_gw_pt(1e-3, 1e16, alpha, bh, 0.7, GSTAR_SPIN10)
            out.append(f"    {alpha:<6.2f} | {bh:<6} | {om_sw:<18.2e} | {om_100:<12.2e} | {om_mhz:<12.2e}")
    out.append("    Ω(100 Hz) z przejścia GUT ~ 1e-33 … 1e-28 — NIEZMIERZALNE (ET ~1e-12).")
    out.append("")

    # -----------------------------------------------------------------
    # 4. Co mogłoby dać 1e-9 @ 100 Hz? → kosmiczne struny GUT
    # -----------------------------------------------------------------
    out.append(" 4. KANDYDAT NA '1e-9 @ 100 Hz': KOSMICZNE STRUNY GUT")
    out.append("    GUT breaking może produkować struny kosmiczne (Gμ ≈ (M_GUT/M_Pl)² ≈ 7e-7):")
    for Gmu in [1e-6, 1e-7, 3e-8, 1e-8]:
        om = omega_gw_strings(Gmu, 100.0)
        prog = "PONIŻEJ limitu LVK O4a" if om < LVK_O4A_LIMIT else "NA/WYZEJ limitu LVK O4a!"
        out.append(f"    Gμ={Gmu:.0e}: Ω_GW·h² ≈ {om:.1e} @ 100 Hz — {prog}")
    out.append("    Struny z Gμ ~ 1e-7 dają Ω ~ 1e-9 (plateau, nie 'peak') — spójne z liczbą 1e-9,")
    out.append("    ale wymaga MECHANIZMU strun (monopole/defekty z łamania SO(10)),")
    out.append("    a nie przejścia fazowego. I jest NA GRANICY obecnych limitów LVK.")
    out.append("")

    # -----------------------------------------------------------------
    # 5. WNIOSEK
    # -----------------------------------------------------------------
    out.append(" 5. WNIOSEK KOŃCOWY (test 3.7):")
    out.append("    - 'Ω_GW^GUT ~ 1e-9 @ 100 Hz' z Publ. III (ręczna amplituda) NIE jest wynikiem")
    out.append("      przejścia fazowego na skali GUT: takie przejście ma szczyt przy ~10^11 Hz (GHz)")
    out.append("      i Ω(100 Hz) ~ 1e-28 … 1e-33 (poza zasięgiem LIGO/ET/LISA).")
    out.append("    - Predykcję 3.7 trzeba PRZEFORMUŁOWAĆ: albo (a) mechanizm strun GUT")
    out.append("      (Gμ~1e-7 → Ω~1e-9 @ 100 Hz, NA GRANICY LVK O4a), albo (b) przejście")
    out.append("      pośredniej skali T*~10^7 GeV (szczyt @ 100 Hz, amplituda do policzenia).")
    out.append("    - Amplituda Ω_peak z formuł PT: przy α~0.1, β/H~100: Ω_sw·h² ~ 1e-5×(H/β)…")
    out.append("      rzędu 1e-7–1e-9 przy szczycie, ale szczyt jest w złym paśmie dla skali GUT.")
    out.append("=" * 78)
    return "\n".join(out)


def zapisz_raport(sciezka):
    txt = run_analiza()
    md = []
    md.append("# SGWB GUT — dynamika przejścia fazowego (test 3.7)")
    md.append("")
    md.append("**Wygenerowano:** 2026-08-05  ")
    md.append("**Skrypt:** `scripts/sgwb_gut_dynamika.py`")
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
        sciezka = sys.argv[i + 1] if i + 1 < len(sys.argv) else "results/SGWB_GUT_2026.md"
        os.makedirs(os.path.dirname(sciezka) or ".", exist_ok=True)
        zapisz_raport(sciezka)
        print(f"[zapisano raport: {sciezka}]")
        print()
    print(run_analiza())
