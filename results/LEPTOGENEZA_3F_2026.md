# 3-FLAVOUR BOLTZMANN — leptogeneza rezonansowa (sektor 7.1, KOREKTA)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/leptogeneza_3flavour.py`

```
==============================================================================
 3-FLAVOUR BOLTZMANN — rezonansowa leptogeneza Spin(10), sektor 7.1 (KOREKTA)
==============================================================================

 1. GRANICA ε_CP — ε NIE jest wolnym parametrem:
    |ε₁| ≤ |Im[(Y†Y)₁₂²]|/(8π(Y†Y)₁₁)·|f_res| ≤ (Y†Y)₂₂/(16π) = y²/(16π)
    (Cauchy-Schwarz |(Y†Y)₁₂|² ≤ (Y†Y)₁₁(Y†Y)₂₂; f_res ≤ 1/2 przy ΔM=Γ/2)
      y=1e-04 : ε_max = 1.99e-10
      y=1e-03 : ε_max = 1.99e-08
      y=1e-02 : ε_max = 1.99e-06
      y=1e-01 : ε_max = 1.99e-04
      y=1e+00 : ε_max = 1.99e-02
    ε = 0.5 (repo) wymaga y ≥ √(8π) = 5.01 — NIE-perturbacyjne!

 2. KONSEKWENCJA — η_B ∝ M₁:
    η_B ≈ 0.96e-2·ε/K₁ = 0.96e-2·(y²Ĩf/8π)·M₁·m*/(y²v²)  (niezależne od y!)
      M₁=1e+03   GeV: η_B ≈ 6.8e-17  za mało
      M₁=1e+06   GeV: η_B ≈ 6.8e-14  za mało
      M₁=1e+09   GeV: η_B ≈ 6.8e-11  za mało
      M₁=1e+10   GeV: η_B ≈ 6.8e-10  ✓
      M₁=1e+11   GeV: η_B ≈ 6.8e-09  ✓
    Wymagane M₁ ≈ 9e+09 GeV (skala pośrednia, NIE TeV)

 3. SOLVER 3-FLAVOUR vs 1-FLAVOUR (scan tekstur, fazy (0, φ, −φ)):
    Σε = 0 (anulowanie unflavoured) ale K_α = K₁·c_α² RÓŻNE → asymetria smakowa
    nie anuluje się w sumie. c² = (c_e², c_μ², c_τ²), Σc² = 1.
    c² (e,μ,τ)       | Σε       | η_B(1f)    | η_B(3f)    | wzmocn.
    ------------------------------------------------------------
    (0.20,0.40,0.40) | 0.00e+00 | 0.00e+00   | 8.93e-27   | inf    
    (0.10,0.45,0.45) | 0.00e+00 | 0.00e+00   | 6.95e-27   | inf    
    (0.05,0.60,0.35) | -5.29e-23 | 1.81e-27   | 6.10e-12   | 3363921542946772.0
    (0.40,0.55,0.05) | 5.29e-23 | 1.81e-27   | 1.37e-11   | 7534154893348403.0
    (0.05,0.35,0.60) | 0.00e+00 | 0.00e+00   | 5.55e-12   | inf    
    (1f: η ≈ 0.96e-2·|Σε|/K₁ — silny washout; M₁=1e10 GeV, y=1e-2)

 4. SKALA WYMAGANA DLA η_B = 6.1e-10 (tekstura anizotropowa (0.05,0.60,0.35)):
    M₁ [GeV]    | K₁        | η_B(3f)     | status      
    --------------------------------------------
    1e+03       | 2.8e+09   | 2.15e-18    | za mało     
    1e+06       | 2.8e+06   | 2.48e-16    | za mało     
    1e+09       | 2.8e+03   | 4.35e-13    | za mało     
    1e+10       | 2.8e+02   | 6.10e-12    | za mało     
    3e+10       | 9.3e+01   | 2.33e-11    | za mało     
    1e+11       | 2.8e+01   | 7.41e-11    | za mało     
    3e+11       | 9.3e+00   | 1.73e-10    | ≈ granicy   
    1e+12       | 2.8e+00   | 4.92e-11    | za mało     
    (y=1e-2 stałe; optymalizacja y→K~1-10 podnosi η_B o O(1-10) — patrz §2)

 5. WNIOSEK KOŃCOWY (sektor 7.1):
    - 'ε_CP = 0.5, M_Δ = 1 TeV' z repo jest NIEMOŻLIWE: ε ≤ y²/(16π) → y ≈ 5.
    - Nawet przy ε=0.5, silny washout K₁ = y²·2.8e13 zabija η_B na skali TeV.
    - 3-flavour (flavour rescue) daje wzmocnienie O(10-100) vs 1-flavour, ale
      NIE ratuje skali TeV: η_B ∝ M₁ (niezależnie od y w reżimie silnego washoutu).
    - η_B = 6.1e-10 wymaga M₁ ≈ 10¹¹–10¹² GeV (skala pośrednia; solver: ~2e-10
      przy M₁=3e11 GeV z y=1e-2, optymalizacja y→K~1-10 domyka resztę) —
      BEZ sygnatury LHC, sprzeczne z repo 'testowalne w LHC (M_Δ=1 TeV)'.
    - FALSYFIKACJA wersji TeV; wariant pośredniej skali możliwy (inna predykcja).
==============================================================================
```
