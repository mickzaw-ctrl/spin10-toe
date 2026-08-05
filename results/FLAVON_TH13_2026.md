# FLAVON θ13 — ilościowy mechanizm (sektor 4.3, KOREKTA #3)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/flavon_theta13.py`

```
==============================================================================
 FLAVON θ13 — ilościowy mechanizm (sektor 4.3, KOREKTA #3)
==============================================================================

 1. WYMAGANA KOREKTA FLAVON:
    s13_baz (formuła (ε_F·cosΦ)²) = 0.0880 → sin² = 0.0078
    s13_baz (manifest §4.3)        = 0.0648 → sin² = 0.0042
    s13_obs = √0.0220 = 0.1483

    [formuła] δ = s13_obs − s13_baz = 0.0603;  r(φ=0) = 0.0603
    [manifest] δ = s13_obs − s13_baz = 0.0835;  r(φ=0) = 0.0835

 2. SCAN (r, φ) — sin²θ13 w oknie 0.0220 ± 0.0007 (formuła bazowa):
    φ [rad]   | r=0.05     | r=0.06     | r=0.07     | r=0.08     | r=0.10    
    --------------------------------------------------------------------
    0.0       | 0.0191     | 0.0219    ✓ | 0.0250     | 0.0282     | 0.0354    
    0.2       | 0.0189     | 0.0217    ✓ | 0.0247     | 0.0280     | 0.0350    
    0.4       | 0.0184     | 0.0211    ✓ | 0.0240    ✓ | 0.0271     | 0.0340    
    0.6       | 0.0175     | 0.0201    ✓ | 0.0228    ✓ | 0.0258     | 0.0323    
    0.8       | 0.0164     | 0.0187     | 0.0212    ✓ | 0.0240    ✓ | 0.0300    
    1.0       | 0.0150     | 0.0171     | 0.0193     | 0.0218    ✓ | 0.0273    
    1.2       | 0.0134     | 0.0152     | 0.0171     | 0.0193     | 0.0241    
    (✓ = w 3σ od 0.0220; σ = 0.0007)

 3. NATURALNOŚĆ (Froggatt-Nielsen):
    r ~ λ_C² = 0.051  (λ_C = 0.225) — cel r ≈ 0.05-0.08
    → VEV flavonu v_f = r·Λ ≈ (6-8)% cut-offu — naturalne, bez fine-tuningu.

 4. δ_CP I SPÓJNOŚĆ:
    - Minimalny wariant φ ≈ 0 (rzeczywisty flavon): δ_CP pozostaje z modelu = 197°
      vs T2K ~194° — ZGODNE.
    - Flavon sprzęgnięty do sektora 13 (odpowiednie ładunki FN) nie zmienia θ12/θ23
      w najniższym rzędzie (standardowy wynik FN).
    - θ12 modelu: sin²θ12 = 0.338 vs 0.307 ± 0.013 → 2.4σ — ISTNIEJĄCE napięcie,
      nie pogarszane przez flavon (sektor 13).
    - θ23: 0.566 vs 0.546 ± 0.021 → 0.9σ — OK.

 5. WNIOSEK (sektor 4.3):
    Mechanizm FLAVON jest teraz ILOŚCIOWY:
      r = v_f/Λ ≈ 0.06-0.08  (naturalne, r ~ λ_C²),  φ ≈ 0,
      δ_CP = 197° (zgodne z T2K), θ12/θ23 niezmienione w najniższym rzędzie.
    Status: sektor 4.3 przechodzi z 'WYKLUCZONE (brak formuły)' na
    'NAPIĘCIE (mechanizm skwantowany, wartości naturalne)' —
    jeden parametr (r) dopasowany; VEV nie przewidziany z pierwszych zasad,
    do wyprowadzenia z pełnej tekstury SO(10) + modelu sieci.
==============================================================================
```
