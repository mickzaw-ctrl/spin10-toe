# SGWB GUT — STRUNY KOSMICZNE (test 3.7, KOREKTA #7b)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/sgwb_struny_gut.py`

```
==============================================================================
 SGWB GUT — REFORMULACJA PRZEZ STRUNY KOSMICZNE (test 3.7, KOREKTA #7b)
==============================================================================

 1. NAPIĘCIE STRUNY Z ŁAMANIA SO(10):
    μ ≈ π·v_s² (lokalna struna);  Gμ = μ/M_Pl² = π·(v_s/M_Pl)²,  M_Pl = 1.22e+19 GeV
    v_s [GeV]    | Gμ (π·v²/M_Pl²)    | Gμ (min, v²/M_Pl²)   | uwagi
    --------------------------------------------------------------------
    1.00e+15     | 2.11e-08           | 6.72e-09             
    2.00e+15     | 8.44e-08           | 2.69e-08             
    3.00e+15     | 1.90e-07           | 6.05e-08             
    5.00e+15     | 5.28e-07           | 1.68e-07             
    1.00e+16     | 2.11e-06           | 6.72e-07             
    1.03e+16     | 2.24e-06           | 7.13e-07             ← M_GUT (RGE 2-loop)
    2.00e+16     | 8.44e-06           | 2.69e-06             ← M_GUT (standard)

 2. PLATEAU Ω_GW(f)h² ≈ 1e-9·(Gμ/1e-7) — porównanie z detektorami:
    v_s [GeV]   | Gμ (π)     | Ω (pref. 1) | Ω (pref. 0.3) | vs LVK O4a 2.9e-9
    ----------------------------------------------------------------------
    1.00e+15    | 2.11e-08   | 2.11e-10    | 6.33e-11     | ZGODNE (margines 14×)
    2.00e+15    | 8.44e-08   | 8.44e-10    | 2.53e-10     | ZGODNE (margines 3×)
    3.00e+15    | 1.90e-07   | 1.90e-09    | 5.70e-10     | ZGODNE (margines 2×)
    5.00e+15    | 5.28e-07   | 5.28e-09    | 1.58e-09     | WYKLUCZONE (×1.8)
    1.00e+16    | 2.11e-06   | 2.11e-08    | 6.33e-09     | WYKLUCZONE (×7.3)
    1.03e+16    | 2.24e-06   | 2.24e-08    | 6.72e-09     | WYKLUCZONE (×7.7)
    2.00e+16    | 8.44e-06   | 8.44e-08    | 2.53e-08     | WYKLUCZONE (×29.1)

 3. JAKA SKALA STRUN DAJE Ω ≈ 1e-9 @ 100 Hz?
    prefaktor 1.0: Gμ = 1.0e-07 → v_s ≈ 2.18e+15 GeV
    prefaktor 0.3: Gμ = 3.3e-07 → v_s ≈ 3.97e+15 GeV
    prefaktor 3.0: Gμ = 3.3e-08 → v_s ≈ 1.26e+15 GeV
    → v_s ≈ (2-7)·10^15 GeV — skala PONIŻEJ M_GUT (ostatni krok łamania).

 4. WNIOSEK (test 3.7):
    - Struny z v_s = M_GUT = 1.0e+16 GeV: Gμ ≈ 2.2e-06, Ω ≈ 2.2e-08
      → 7.7× POWYŻEJ limitu LVK O4a — WYKLUCZONE.
    - Publ. III '1e-9 @ 100 Hz' odpowiada strunom z v_s ≈ (2-7)·10^15 GeV
      (Gμ ≈ 1e-7) — NA GRANICY limitu LVK O4a (2.9e-9); O4b/O5 (proj. ~3e-10)
      rozstrzygnie. ET (1e-12) da SNR ≥ 100; LISA (1e-14 @ mHz) silnie ogranicza
      (plateau rozciąga się do mHz).
    - Konsekwencja: jeśli łamanie SO(10)→SM produkuje struny z v_s ≈ M_GUT,
      model jest WYKLUCZONY przez LVK O4a — albo mechanizm wymaga łańcucha
      łamania z ostatnim krokiem v_s < 10^16 GeV, albo struny metastabilne
      (tłumiona emisja pętli). Predykcja staje się KONKRETNA i testowalna DZIŚ.
    - Uwaga: plateau rozciąga się do pasma nHz (PTA) — GUT-struny z Ω~1e-9
      w nHz są też ograniczane przez NANOGrav/EPTA (interpretacja sygnału).
==============================================================================
```
