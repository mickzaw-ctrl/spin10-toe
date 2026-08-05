# 0νββ ROADMAP — m_ββ = 14.4 meV vs progi czasowe (test 4.2, KOREKTA #6f)

**Wygenerowano:** 2026-08-05  
**Skrypt:** `scripts/mbb_roadmap.py`

```
==============================================================================
 0νββ ROADMAP — m_ββ = 14.4 meV vs progi czasowe (test 4.2, KOREKTA #6f)
==============================================================================

 1. EKSPERYMENTY — oczekiwane zdarzenia λ = 2.3·(m_ββ/S)² dla 14.4 meV:
    eksperyment        | start     | pełna czuł. [meV] | λ @14.4  | σ = √λ  | wyrok @ m=14.4        
    --------------------------------------------------------------------------------------
    KamLAND-Zen 800    | running   | 36.0             | 0.37     | 0.6     | BRAK rozróżnienia     
    KamLAND2-Zen       | ~2028     | 20.0             | 1.19     | 1.1     | BRAK rozróżnienia     
    LEGEND-1000        | 2028-29   | 17.0             | 1.65     | 1.3     | BRAK rozróżnienia     
    CUPID              | ~2030     | 10.0             | 4.77     | 2.2     | wykluczenie 90% lub sygnał ~2.2σ
    nEXO               | ~2032     | 5.7              | 14.68    | 3.8     | DETEKCJA ~3.8σ        

 2. ŚCIEŻKA CZASOWA (kiedy co rozstrzyga):
    ≤2027  KamLAND-Zen 800 final (~36 meV): m_ββ = 14.4 NIE wykluczone — brak decyzji.
    ~2030  KamLAND2-Zen (~20 meV): λ = 1.2 → granica; sygnał ~1.1σ lub wykluczenie niepewne.
    2034   LEGEND-1000 (17 meV): λ = 1.7 → blisko; ~1.3σ — sygnał możliwy, nie pewny.
    2032-35 CUPID (10 meV): λ = 4.9 → sygnał ~2.2σ; 0 zdarzeń → 14.4 meV WYKLUCZONE (90%).
    2035   nEXO (5.7 meV): λ = 15.1 → DETEKCJA ~3.9σ (lub 0 zdarzeń → 14.4 wykluczone na wysokim CL).

    DECYZJA KOŃCOWA: nEXO (~2035) — detekcja 14.4 meV przy ~3.9σ potwierdza
    teksturę #6d (η_B + m_ββ z jednego źródła); 0 zdarzeń → predykcja FALSYFIKOWANA.

 3. PROGI FIZYCZNE m_ββ:
    < 5 meV : tekstura #6d martwa (wymaga anulowania faz/IH) — nEXO rozstrzyga
    5-50 meV  : okno modelu NO (m₁ = 0-50 meV); 14.4 meV w środku (m₁ = 13 meV)
    > 50 meV : IH lub quasi-degeneracja — sprzeczne z NO m₁ = 13 meV (test 7.6)

 4. PORÓWNANIE Z PREDYKCJĄ REPO (15 meV):
    repo: m_ββ = 15 meV; tekstura #6d: 14.4 meV — różnica 0.6 meV (0.6 meV, < 5%) — spójne.
    KamLAND-Zen (repo): < 75 meV — predykcja w granicach (pasmo 5-50 ✓).

 5. WNIOSEK (test 4.2 — zaktualizowany o roadmap):
    - m_ββ = 14.4 meV: zgodne z KamLAND-Zen (< 75 meV), w pasmie 5-50 meV (PASS).
    - KamLAND2-Zen (~2030) i LEGEND-1000 (2034, 17 meV) są NA GRANICY (λ = 1.2-1.7);
      brak sygnału do ~2032-34 stawia predykcję w napięciu.
    - CUPID (~10 meV, 2032-35): sygnał ~2.2σ lub wykluczenie 90% — PUNKT ZWROTNY.
    - nEXO (~5.7 meV, 2035): DETEKCJA ~3.9σ / FALSYFIKACJA — ROZSTRZYGAJĄCY.
    - Status testu 4.2 pozostaje ZGODNE (PASS), z jawnym harmonogramem decyzji.
==============================================================================
```
