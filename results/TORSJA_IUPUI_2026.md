# TORSJA JAKO 5. SIŁA — α₅ vs granice ISL (test 4.9, KOREKTA #9)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/torsja_iupui.py`

```
==============================================================================
 TORSJA JAKO 5. SIŁA — α₅ vs REALNE granice ISL (test 4.9, KOREKTA #9)
==============================================================================

 1. KOREKTA #9 — CZYM JEST IUPUI:
    IUPUI = MIKROELEKTROMECHANICZNY OSCYLATOR TORSYJNY (MEMS)
    → zakres λ = 30 nm – 8 μm (Chen et al., PRL 2016).
    W tym zakresie granice α są SŁABE (Yukawa ~G w μm: |α| < 1.4e4 @ 10 μm).
    Repo ('IUPUI czułość α₅ < 10^-6, W ZASIĘGU') było BŁĘDNE: α₅ = 1e-6
    jest 10-11 rzędów poniżej granic IUPUI — IUPUI NIE MOŻE jej testować.
    Relewantne: torsion balance HUST/Eöt-Wash w 100 μm - 1 mm.

 2. KRZYWA GRANICZNA α_max(λ) [95% CL, punkty publikowane]:
    λ          | α_max      | źródło
    --------------------------------------------
    1e-06      | 1.0e+06    | IUPUI MEMS (rząd wielkości)
    1e-05      | 1.4e+04    | microcantilever
    4e-05      | 1.0e+00    | Eöt-Wash 2020
    5e-05      | 1.0e+00    | HUST 2020
    2e-04      | 1.0e-04    | HUST (najsilniejsze)
    3e-04      | 5.0e-05    | HUST (proj. 2022)
    1e-03      | 1.0e-04    | HUST-class
    1e-02      | 1.0e-04    | HUST-class

 3. PREDYKCJA MODELU (α₅ = 1e-6) vs GRANICE:
    λ₅         | α_max(λ₅)   | margines  | status
    ------------------------------------------------
    1e-06      | 1.0e+06     | 1.0e+12   | BEZPIECZNA (nietestowalna)  (1 μm (manifest))
    1e-05      | 1.4e+04     | 1.4e+10   | BEZPIECZNA (nietestowalna)  (10 μm)
    1e-04      | 3.6e-03     | 3.6e+03   | BEZPIECZNA (nietestowalna)  (100 μm)
    1e-03      | 1.0e-04     | 1.0e+02   | BEZPIECZNA (margines)  (1 mm (module))

 4. NIESPÓJNOŚĆ REPO:
    - spin10_engine_v9.py (TorsionFifthForceModule): λ₅ = 1 mm (default).
    - docs/MANIFEST-konfrontacji.md: 'α₅ ~ 10^-6 na skali μm'.
    - tests/test_falsyfikacji.py (4.9): 'α₅ ~ 1e-6 na skali μm'.
    → wymaga ujednolicenia: predykcja centralna λ₅ = 1 mm, α₅ = 1e-6;
      'μm' w opisach to zakres oddziaływania (Yukawa tłumiona e^{-r/λ₅}),
      nie λ₅. (Yukawa przy r = 1 μm: e^{-1e-6/1e-3} ≈ 0.999 — bez tłumienia.)

 5. WYPROWADZENIE α₅ Z TORSJI (status):
    Repo: α₅ = 1e-06 — ZAŁOŻONE (TorsionFifthForceModule default),
    nie wyprowadzone. Parametry sieci: T²_rms = 0.1959, ε_F = 0.128
    Kandydaci: (T²·ε)² = 6.3e-04; (T²·ε)²/4π = 5.0e-05; T⁴/4π = 3.1e-03
    → żaden nie daje 1e-6 wprost; potrzebny mechanizm (masa torsji m₅ = 1/λ₅,
    sprzężenie do fermionów) z lagranżjanu modelu — poza zakresem repo.
    Analiza fenomenologiczna (α₅, λ₅ wolne) — standardowe traktowanie.

 6. ŚCIEŻKA TESTOWALNOŚCI α₅ = 1e-6 @ λ₅ = 1 mm:
    - Obecnie: BEZPIECZNA (margines ~100× przy 1 mm, HUST-class α_max ≈ 1e-4).
    - HUST propozycja 2022 (32-symetryczny attractor): poprawa ~10× przy 300 μm
      (α_max ~ 5e-6) — nadal 5× za słaba na 1e-6.
    - Wymagane: ~10-100× poprawa torsion balance w 100 μm - 1 mm
      (kriogeniczne / lewitowane propozycje) → test ~2030+.
    - IUPUI/MEMS (30 nm - 8 μm): NIE testuje (α_max ~ 10^4-10^6 w tym zakresie).

 7. WNIOSEK (test 4.9):
    - KOREKTA: 'IUPUI NA GRANICY / wynik lada dzień' było błędne — IUPUI mierzy
      30 nm - 8 μm z α_max ~ 10^4-10^6; α₅ = 1e-6 tam NIETESTOWALNA.
    - Predykcja α₅ = 1e-6 @ 1 mm jest ZGODNA ze wszystkimi granicami ISL
      (margines ≥ 100×) — status: OCZEKUJE (nie NA GRANICY).
    - Testowalność: HUST-class upgrade ~10-100× (propozycja 2022: 10× przy 300 μm)
      → możliwa ~2030+. IUPUI nie jest właściwym eksperymentem.
    - Niespójność λ₅ (1 mm module vs μm manifest) do naprawy w repo.
==============================================================================
```
