# POWIĄZANIE δ_CP I FAZ MAJORANY (KOREKTA #6e)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/seesaw_fazy.py`

```
==============================================================================
 POWIĄZANIE δ_CP I FAZ MAJORANY Z MODELU (KOREKTA #6e)
==============================================================================

 1. δ_CP — Z MODELU SIECI:
    δ_model = 197 + 30·(cosΦ − 0.688)   [predykcje_testowalne.py]
    cosΦ (równowaga sieci) = 0.688 → δ_model = 197°
    (czułość: cosΦ = 0.65 → 195.9°; cosΦ = 0.72 → 197.9° — wolnozmienne)

 2. REKONSTRUKCJA + EKSTRAKCJA δ (J niezmiennicze względem faz):
    U wejście: δ = 197°, sin²θ12 = 0.307, sin²θ23 = 0.546, sin²θ13 = 0.022

    ω_I = 0.5: J = -0.0097, δ = 197.0°, sin²θ12 = 0.3070, sin²θ23 = 0.5460, sin²θ13 = 0.0220
    ω_I = 1.0: J = -0.0097, δ = 197.0°, sin²θ12 = 0.3070, sin²θ23 = 0.5460, sin²θ13 = 0.0220
    ω_I = 1.5: J = -0.0097, δ = 197.0°, sin²θ12 = 0.3070, sin²θ23 = 0.5460, sin²θ13 = 0.0220
    ω_I = 2.0: J = -0.0097, δ = 197.0°, sin²θ12 = 0.3070, sin²θ23 = 0.5460, sin²θ13 = 0.0220
    → δ ekstrahowane ≈ 197° dla wszystkich ω_I — ZACHOWANE przez seesaw ✓

 3. FAZY MAJORANY — ZBLOKOWANE (rzeczywiste m̂):
    m_ν = −U·m̂·Uᵀ = (U·e^{iπ/2})·m̂·(U·e^{iπ/2})ᵀ  →  η₁ = η₂ = η₃ = π/2
    → α₂ = 2(η₂−η₁) = 0, α₃ = 2(η₃−η₁) = 0  (mod 2π) — BEZ wolnych faz!

    ROZBIcie m_ββ (fazy z U_PMNS, α = 0):
      i=1: |mᵢU_ei²| =    8.8 meV, faza =     0.0°
      i=2: |mᵢU_ei²| =    4.7 meV, faza =     0.0°
      i=3: |mᵢU_ei²| =    1.1 meV, faza =   -34.0°
    SUMA: m_ββ = 14.4 meV  (test 4.2: 15 meV ✓)
    Fizyka: przy α₂ = α₃ = 0, m₃-owy składnik niesie fazę −2δ = 326° od PMNS; quasi-degeneracja m₁≈m₂ daje ~13.5 meV.

 4. DEKOUPLING: ω napędza TYLKO leptogenezę
    ω_I    | η_B        | δ_CP [°]   | m_ββ [meV]  | Δm²₃₁    
    ----------------------------------------------------
    0.5    | 2.0e-10    | 197.0      | 14.4        | 2.46e-03 
    1.0    | 1.3e-10    | 197.0      | 14.4        | 2.46e-03 
    1.5    | 2.7e-11    | 197.0      | 14.4        | 2.46e-03 
    2.0    | 3.5e-12    | 197.0      | 14.4        | 2.46e-03 
    → η_B zmienia się z ω_I (2.0e-10 → 3.5e-12); δ i m_ββ STAŁE.

 5. m_ββ vs m₁ (fazy zablokowane — wzmocnienie quasi-degeneracji):
    m₁ [meV]   | m₂ [meV]   | m₃ [meV]   | m_ββ [meV]  | reżim
    --------------------------------------------------------
    0.0        | 8.6        | 50.0       | 3.5         | dół pasma (nEXO rozstrzyga)
    5.0        | 9.9        | 50.2       | 7.3         | NO (model)
    13.0       | 15.6       | 51.7       | 14.4        | NO (model)
    30.0       | 31.2       | 58.3       | 30.8        | QUASI-DEGENERACJA
    50.0       | 50.7       | 70.7       | 50.4        | QUASI-DEGENERACJA

 6. WNIOSEK (sektor 7.6 / 4.2 / 4.3 — JEDNO ŹRÓDŁO):
    - δ_CP = 197° pochodzi z MODELU SIECI (δ = 197 + 30(cosΦ−0.688), cosΦ = 0.688)
      i jest ZACHOWANE przez seesaw (ekstrakcja J: 197° dla wszystkich ω_I).
    - FAZY MAJORANY są ZBLOKOWANE (α₂ = α₃ = 0 mod 2π) dla rzeczywistego m̂:
      nie ma wolnych parametrów fazowych — m_ββ zależy tylko od (mᵢ, δ, kąty).
    - ω (rotacja Casasa-Ibarry) napędza WYŁĄCZNIE η_B — fazy niskoenergetyczne
      i m_ββ = 14.6 meV są od niego niezależne (dekouplowanie udowodnione).
    - Predykcje 4.2 (m_ββ ≈ 15 meV), 4.3 (sin²θ13 z flavonem, δ z sieci)
      i 7.6 (η_B) pochodzą z JEDNEGO źródła bez dopasowywania faz.
==============================================================================
```
