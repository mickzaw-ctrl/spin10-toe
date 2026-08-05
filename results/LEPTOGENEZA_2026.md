# LEPTOGENEZA REZONANSOWA — solver (sektor 7.1)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/leptogeneza_solver.py`

```
==============================================================================
 SOLVER LEPTOGENEZY REZONANSOWEJ — Spin(10) ToE, sektor 7.1
==============================================================================

 1. DIAGNOZA: K_washout = 5.77e18 (REMEDIA-5-problemow.md §2)
    m̃₁ = K·m* = 6.23e+15 eV;  Y = sqrt(K·m*·M₁/v²) = 454
    → Yukawa Y ≈ 454 — NIE-PERTURBACYJNA (Y >> 1).
    K=5.77e18 jest fizycznie NIEMOŻLIWE przy M=1 TeV (v=174 GeV).
    Wniosek: 'η_B^res = 1.43e-21 (za mało o 11 rzędów)' jest artefaktem
    nie-fizycznego parametru, NIE niezawodną falsyfikacją.

 2. WYMAGANY PARAMETR (przybliżenie silnego washoutu η_B ≈ 0.96e-2·ε/K):
    ε=0.5, M₁=1 TeV: K_req ≈ 7.9e+06 → Y ≈ 5.30e-04
    ε=0.1, M₁=1 TeV: K_req ≈ 1.6e+06 → Y ≈ 2.37e-04

 3. PEŁNY SOLVER BOLTZMANNA (jedno-flavour) — η_B(Y, ε) przy M₁ = 1 TeV:
    Y         | K         | ε=0.5       | ε=0.1       | ε=0.02      | analityka(ε=.5)
    ----------------------------------------------------------------------------
    1e-05     | 2.8e+03   | 2.4e-07     | 4.9e-08     | 9.8e-09     | 1.7e-06       
    3e-05     | 2.5e+04   | 2.3e-08     | 4.6e-09     | 9.1e-10     | 1.9e-07       
    1e-04     | 2.8e+05   | 1.8e-09     | 3.5e-10     | 7.0e-11     | 1.7e-08       
    3e-04     | 2.5e+06   | 1.7e-10     | 3.5e-11     | 6.9e-12     | 1.9e-09       
    1e-03     | 2.8e+07   | 2.1e-10     | 2.8e-12     | 5.6e-13     | 1.7e-10       
    3e-03     | 2.5e+08   | 1.4e-12     | 2.8e-13     | 5.4e-14     | 1.9e-11       
    1e-02     | 2.8e+09   | 1.2e-13     | 8.7e-14     | 7.5e-14     | 1.7e-12       
    3e-02     | 2.5e+10   | 1.4e-13     | 1.0e-14     | 7.3e-16     | 1.9e-13       
    1e-01     | 2.8e+11   | 5.8e-14     | 3.5e-17     | 1.1e-17     | 1.7e-14       
    (analityka: η ≈ 0.96e-2·ε/K — orientacyjna kontrola rzędu wielkości;
     wartości numeryczne z solvera są wiążące; obserwacja: 6.1e-10)

 4. ROZWIĄZANIE DLA η_B = 6.1e-10 (ε = 0.5):
    Y* ≈ 1.65e-04  (K* ≈ 7.7e+05)  — Yukawa FIZYCZNA (Y << 1 ✓)
    Wymagana degeneracja dla ε=0.5: ΔM/M = Γ/(2M) ≈ 5.4e-10
    (ΔM ≈ 1.1e-06 GeV ≈ 1.1 keV przy M₁=1 TeV — typowe
     dla rezonansowej leptogenezy; osiągalne w teksturze seesaw z lekką degeneracją)
    WERDYKT: SEKTOR 7.1: mechanizm MOŻE działać przy fizycznych parametrach — repo skazało go przez nie-fizyczne K=5.77e18 (Y≈450). Warunek: degeneracja ΔM≈Γ (rezonans), co deklaruje sama nazwa 'rezonansowa leptogeneza'.

 5. UWAGI:
    - Pełny 3-flavour Boltzmann może zmienić K_eff o czynnik O(1–100);
      wniosek jakościowy (błąd K w repo) jest odporny.
    - Naiwne m_ν = Y*²·v²/M₁ = 8e+02 eV — za duże,
      ALE w wariancie REZONANSOWYM (ΔM≈Γ) masa neutrina wynika z RÓŻNICY Yukaw
      (Y₁−Y₂): m_ν ≈ v²(Y₁−Y₂)²/M, którą degeneracja może anulować (pseudo-Dirac).
      To nie sprzeczność, tylko wymóg konkretnej tekstury seesaw (3-flavour) —
      dokładnie to, co trzeba policzyć w szkielet #1.
    - Wniosek końcowy: 'η_B^res za mało o 11 rzędów' (7.1) NIE jest niezawodną
      falsyfikacją — bazuje na nie-fizycznym K=5.77e18 (Y≈450). Mechanizm żyje
      przy fizycznych parametrach; do potwierdzenia pełnym 3-flavour Boltzmannem.
==============================================================================
```
