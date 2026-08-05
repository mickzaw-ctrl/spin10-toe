# SGWB GUT — dynamika przejścia fazowego (test 3.7)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/sgwb_gut_dynamika.py`

```
==============================================================================
 SGWB GUT Z DYNAMIKI PRZEJŚCIA FAZOWEGO — vs ręczne 1e-9 z Publ. III
==============================================================================

 1. CZĘSTOTLIWOŚĆ SZCZYTU vs SKALA PRZEJŚCIA (β/H = 100):
    T* [GeV]     | f_peak [Hz]    | pasmo                 
    ----------------------------------------------------
    1e+02        | 1.89e-03       | LISA (mHz)            
    1e+05        | 1.89e+00       | ET/LIGO (10-10³)      
    1e+07        | 1.89e+02       | ET/LIGO (10-10³)      
    1e+09        | 1.89e+04       | poza pasmami          
    1e+10        | 1.89e+05       | poza pasmami          
    1e+12        | 1.89e+07       | GHz+ (wysoka cz.)     
    1e+16        | 1.89e+11       | GHz+ (wysoka cz.)     

    T* = M_GUT ≈ 1e16 GeV → f_peak ≈ 1.89e+11 Hz = GHz.
    Przejście na skali GUT NIE daje szczytu przy 100 Hz!

 2. JAKA SKALA DAJE SZCZYT PRZY 100 Hz?
    β/H = 10  : T* = 5.3e+07 GeV  (to NIE skala GUT 1e16)
    β/H = 100 : T* = 5.3e+06 GeV  (to NIE skala GUT 1e16)
    β/H = 1000: T* = 5.3e+05 GeV  (to NIE skala GUT 1e16)
    Wniosek: 'szczyt GUT @ 100 Hz' z Publ. III jest NIEZGODNY z przejściem
    fazowym na skali GUT — wymagałby T* ~ 10^6-10^7 GeV.

 3. AMPLITUDA PRZEJŚCIA GUT (T*=1e16 GeV):
    α      | β/H    | Ω_sw·h² (szczyt)   | Ω(100 Hz)    | Ω(1 mHz)    
    --------------------------------------------------------------
    0.05   | 100    | 1.25e-13           | 1.31e-40     | 1.31e-55    
    0.05   | 1000   | 1.25e-14           | 1.31e-44     | 1.31e-59    
    0.10   | 100    | 1.59e-12           | 1.66e-39     | 1.66e-54    
    0.10   | 1000   | 1.59e-13           | 1.66e-43     | 1.66e-58    
    0.30   | 100    | 5.83e-11           | 6.11e-38     | 6.11e-53    
    0.30   | 1000   | 5.83e-12           | 6.09e-42     | 6.09e-57    
    1.00   | 100    | 1.07e-09           | 1.12e-36     | 1.12e-51    
    1.00   | 1000   | 1.07e-10           | 1.12e-40     | 1.12e-55    
    Ω(100 Hz) z przejścia GUT ~ 1e-33 … 1e-28 — NIEZMIERZALNE (ET ~1e-12).

 4. KANDYDAT NA '1e-9 @ 100 Hz': KOSMICZNE STRUNY GUT
    GUT breaking może produkować struny kosmiczne (Gμ ≈ (M_GUT/M_Pl)² ≈ 7e-7):
    Gμ=1e-06: Ω_GW·h² ≈ 3.2e-09 @ 100 Hz — NA/WYZEJ limitu LVK O4a!
    Gμ=1e-07: Ω_GW·h² ≈ 1.0e-09 @ 100 Hz — PONIŻEJ limitu LVK O4a
    Gμ=3e-08: Ω_GW·h² ≈ 5.5e-10 @ 100 Hz — PONIŻEJ limitu LVK O4a
    Gμ=1e-08: Ω_GW·h² ≈ 3.2e-10 @ 100 Hz — PONIŻEJ limitu LVK O4a
    Struny z Gμ ~ 1e-7 dają Ω ~ 1e-9 (plateau, nie 'peak') — spójne z liczbą 1e-9,
    ale wymaga MECHANIZMU strun (monopole/defekty z łamania SO(10)),
    a nie przejścia fazowego. I jest NA GRANICY obecnych limitów LVK.

 5. WNIOSEK KOŃCOWY (test 3.7):
    - 'Ω_GW^GUT ~ 1e-9 @ 100 Hz' z Publ. III (ręczna amplituda) NIE jest wynikiem
      przejścia fazowego na skali GUT: takie przejście ma szczyt przy ~10^11 Hz (GHz)
      i Ω(100 Hz) ~ 1e-28 … 1e-33 (poza zasięgiem LIGO/ET/LISA).
    - Predykcję 3.7 trzeba PRZEFORMUŁOWAĆ: albo (a) mechanizm strun GUT
      (Gμ~1e-7 → Ω~1e-9 @ 100 Hz, NA GRANICY LVK O4a), albo (b) przejście
      pośredniej skali T*~10^7 GeV (szczyt @ 100 Hz, amplituda do policzenia).
    - Amplituda Ω_peak z formuł PT: przy α~0.1, β/H~100: Ω_sw·h² ~ 1e-5×(H/β)…
      rzędu 1e-7–1e-9 przy szczycie, ale szczyt jest w złym paśmie dla skali GUT.
==============================================================================
```
