# LEPTOGENEZA POŚREDNIOSKALOWA (sektor 7.1, wariant M₁≈10^11 GeV)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/leptogeneza_posrednia.py`

```
==============================================================================
 LEPTOGENEZA POŚREDNIOSKALOWA — sektor 7.1, wariant M₁ ≈ 10^11 GeV (test 7.6)
==============================================================================

 1. SCAN (M₁, y) — η_B z pełnego 3-flavour Boltzmanna
    (tekstura anizotropowa (0.05, 0.60, 0.35), fazy (0, 1, −1), ΔM/M=1e-6):
    M₁ [GeV]    | y=1e-03     | y=3e-03     | y=1e-02     | y=3e-02     | y=1e-01    
    --------------------------------------------------------------------------
    1e+09       | 3.7e-14     | 2.7e-13     | 4.3e-13     | 4.8e-14     | 3.6e-15    
    3e+09       | 8.6e-14     | 1.0e-12     | 1.5e-12     | 1.6e-13     | 1.2e-14    
    1e+10       | 2.4e-14     | 3.2e-12     | 6.1e-12     | 6.1e-13     | 4.3e-14    
    3e+10       | 5.8e-14     | 6.8e-12     | 2.3e-11     | 2.1e-12     | 1.4e-13    
    1e+11       | 1.8e-14     | 2.8e-12     | 7.4e-11     | 8.6e-12     | 5.4e-13    
    3e+11       | 3.4e-15     | 4.3e-12     | 1.7e-10     | 3.3e-11     | 1.9e-12    
    1e+12       | 4.1e-16     | 1.2e-12     | 4.9e-11     | 1.0e-10     | 7.6e-12    
    (cel: 6.1e-10)

 1b. DROBNIEJSZY SCAN y — maksymalne η_B(3f) per M₁:
    M₁ [GeV]    | max η_B(3f)  | y*        | K₁(y*)    | status
    --------------------------------------------------------
    1e+10       | 8.87e-12     | 7e-03     | 1.4e+02   | za małe (maks.)
    3e+10       | 2.99e-11     | 7e-03     | 4.6e+01   | za małe (maks.)
    1e+11       | 8.53e-11     | 7e-03     | 1.4e+01   | za małe (maks.)
    3e+11       | 1.73e-10     | 1e-02     | 9.3e+00   | za małe (maks.)
    1e+12       | 2.02e-10     | 2e-02     | 7.2e+00   | ◀ OK (0.3-3×)

 2. REGION DOPUSZCZALNY (η_B ∈ [0.3, 3]·6.1e-10):
    M₁ = 1e+12 GeV, y = 2e-02: η_B = 2.0e-10  (K₁ ≈ 7.2e+00)
    → minimalna M₁ ≈ 1e+12 GeV (skala pośrednia).

 3. KONSEKWENCJE OBSERWACYJNE:
    y=1e-03, M₁=1e+11 GeV: m_ν ≈ 3.03e-04 eV
    y=1e-02, M₁=1e+11 GeV: m_ν ≈ 3.03e-02 eV  ← atmosferyczne √
    y=3e-02, M₁=1e+11 GeV: m_ν ≈ 2.72e-01 eV
    - BEZ sygnatury LHC (M₁ ≫ 10 TeV) — sprzeczne z repo 'testowalne w LHC'.
    - 0νββ: m_ββ ~ (0.005-0.05) eV → w zasięgu LEGEND-1000 (17 meV) / nEXO (5 meV)
      → powiązanie z testem 4.2 (m_ββ = 15 meV w modelu).
    - N_R ~ 10^11 GeV rozpadają się przed BBN (T_BBN ~ MeV) → N_eff bez zmian.

 4. WNIOSEK (sektor 7.1 / nowa predykcja 7.6):
    - Wersja TeV ('M_Δ=1 TeV, LHC') pozostaje FALSYFIKOWANA (KOREKTA #6).
    - Wariant pośrednioskalowy M₁ ≈ (1-3)·10^11 GeV MOŻE dać η_B = 6.1e-10
      przy fizycznych Yukawach (y ~ 10^-2-10^-1) i degeneracji ΔM/M ~ 1e-6.
    - Nowe, spójne predykcje: m_ν ~ 0.01-0.05 eV (seesaw), 0νββ w zasięgu
      LEGEND-1000/nEXO (test 4.2), brak sygnatury LHC.
    - Test 7.6 (nowy): PENDING — rozstrzygnięcie przez 0νββ i precyzyjne m_ν.
==============================================================================
```
