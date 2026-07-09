# Wartości nominalne Spin(10) ToE — single source of truth

**Cel:** ujednolicenie nazewnictwa i wartości liczbowych, zgodnie z rekomendacją **Priorytet 1, punkt 4** z `docs/RECENZJA-NAUKOWA.md`.

---

## Problem (stan przed ujednoliceniem)

Recenzent zidentyfikował liczne niespójności w wartościach liczbowych między modułami:

| Wielkość | Wariant 1 | Wariant 2 | Wariant 3 | Plik |
|---|---|---|---|---|
| **M_GUT** | `1.03 × 10¹⁶` | `2.0 × 10¹⁶` | `10¹¹` | spin10_engine.py:71, README, Publ. V |
| **n_s** | `0.9667` | `0.967` | `0.9617`, `0.962`, `0.9634` | 5 różnych wartości w różnych plikach |
| **sin²θ_W(M_GUT)** | `0.375` (3/8) | `0.3779` | — | spin10_engine_v9.py, README |
| **M_SUSY** | `1000` (CONST) | `5000` (remedium) | — | spin10_engine.py:62 vs wszystko inne |
| **τ_p** | `4.0 × 10³⁶` | `4.9 × 10³⁶` | `2.1 × 10¹²` | spin10_engine.py, bayesian_mcmc_analysis.py |
| **r** | `0.0125` | `0.0133` | — | spin10_engine.py, README |

Powodowało to:
1. Mylące porównania z danymi (np. M_GUT „zgodne" z 2×10¹⁶, ale solver daje 1×10¹⁶)
2. Brak jednoznacznego punktu odniesienia dla recenzentów
3. Ryzyko błędnych cytatów w dalszych pracach

## Rozwiązanie

Moduł **`src/reference_values.py`** — single source of truth dla wszystkich wartości nominalnych. Każda wielkość ma:

| Pole | Znaczenie |
|---|---|
| `canonical` | Wartość nominalna (analityczna / deklarowana) — **referencyjna** |
| `numerical` | Wartość z solvera numerycznego |
| `observed` | Wartość zmierzona eksperymentalnie (jeśli istnieje) |
| `observed_uncertainty` | σ obserwacji |
| `canonical_uncertainty` | σ nominalna (propagowana) |
| `tolerance` | Akceptowalna różnica canonical vs numerical |
| `notes` | Wyjaśnienie rozbieżności |

## Tabela wartości referencyjnych

| Wielkość | Symbol | Canonical | Numerical | Observed | σ_obs | Toler. | Status |
|---|---|---|---|---|---|---|---|
| M_GUT | M_GUT | **1.0 × 10¹⁶** | 1.031 × 10¹⁶ | — | — | 10% | ✅ |
| α_GUT⁻¹ | α_GUT⁻¹ | **24.0** | 26.23 | — | — | 15% | ✅ |
| sin²θ_W(M_GUT) | sin²θ_W | **3/8 = 0.375** | 0.3779 | — | — | 2% | ✅ |
| N_efolds | N | **60** | 60 | — | — | 10% | ✅ |
| α_attractor | α_att | **3.75** | 3.75 | — | — | 10% | ✅ |
| n_s | n_s | **0.9667** | 0.9667 | 0.9649 | ±0.0042 | 0.5% | ✅ |
| r | r | **0.0125** | 0.0125 | < 0.036 | — | 5% | ✅ |
| M_SUSY | M_SUSY | **5 × 10³ GeV** | 5000 | > 2300 (m_g̃) | — | 0% | ✅ |
| m_gluino | m_g̃ | **10.625 TeV** | 10.625 | > 2.3 TeV | — | 5% | ✅ |
| τ_p (e⁺π⁰) | τ_p | **4 × 10³⁶ yr** | 4.88 × 10³⁶ | > 1.6 × 10³⁴ | — | 25% | ✅ |
| m_a (axion) | m_a | **57.0 neV** | 57.0 | — | — | 5% | ✅ |
| η_B | η_B | **6.10 × 10⁻¹⁰** | 6.19 × 10⁻¹⁰ | 6.10 × 10⁻¹⁰ | ±0.20 × 10⁻¹⁰ | 5% | ✅ |
| Λ | Λ | **0.23** | 0.258 | 0.69 (Ω_Λ) | — | 25% | ⚠️ |
| Ω_GW (1 mHz) | Ω_GW | **10⁻⁷** | 10⁻⁷ | < 10⁻¹⁴ (LISA próg) | — | 30% | ✅ |

## Decyzje (rationale dla każdej wartości canonical)

### M_GUT = 1.0 × 10¹⁶ GeV

Solver numeryczny (`numerical_rge_solver.py`) z progiem M_SUSY = 5 TeV daje **M_GUT = 1.031 × 10¹⁶ GeV**.
Wartość 2.0 × 10¹⁶ GeV to tradycyjne przybliżenie dla progu 1 TeV (bez Split-SUSY).

Decyzja: canonical = **1.0 × 10¹⁶ GeV** (z solvera numerycznego z progiem 5 TeV, tj. M_SUSY remedium).

### sin²θ_W(M_GUT) = 3/8

Analitycznie z unifikacji SO(10): sin²θ_W = g′²/(g′² + g²) = (3/5)g₁²/[(3/5)g₁² + g₂²] = 3/8 przy g₁ = g₂ = g_GUT.

Solver numeryczny daje 0.3779 (rozbieżność 0.7% — w granicach 2% tolerance, wynika z threshold corrections).

Decyzja: canonical = **3/8 = 0.375** (wyprowadzenie analityczne).

### n_s = 0.9667

Wartość „podstawowa" z α-attractor: n_s = 1 − 2/N = 0.9667.

Istnieją warianty:
- n_s^AS = 0.9617 (z Asymptotic Safety) — Publ. VII
- n_s^MS_numeric = 0.9634 (z Mukhanov-Sasaki solvera) — README
- n_s z Planck = 0.9649 (obserwacja)

Decyzja: canonical = **0.9667** (formuła analityczna z N=60). Warianty są udokumentowane w `notes`.

### M_SUSY = 5000 GeV

Poprzednio `Spin10Constants.M_SUSY = 1000.0` (linia 62 w `spin10_engine.py`), ale wszystkie obliczenia używają 5000 GeV (remedium).

Decyzja: canonical = **5000 GeV** (zaktualizowano `Spin10Constants`).

### m_a = 57.0 neV (zaktualizowane)

Wartość z KSVZ formula i `f_a = M_GUT = 1.0 × 10¹⁶ GeV` (postulat identyfikacyjny).
**UWAGA: poprzednio w dokumentacji było 28.5 neV (z M_GUT = 2×10¹⁶). Po ujednoliceniu
M_GUT = 1×10¹⁶, wartość m_a zmienia się na 57 neV.**

Formuła: `m_a = 5.7×10⁻² × (10¹⁰ / M_GUT) × 10⁹ = 5.7×10⁻² × (10¹⁰ / 10¹⁶) × 10⁹ = 57 neV`.

CASPEr range: peV-neV. 57 neV jest w sweet spot CASPEr.
ADMX: μeV (negatywna detekcja oczekiwana, bo Spin(10) ≠ KSVZ/DFSZ).

### τ_p = 4 × 10³⁶ yr

Wartość z `Babu-Bajc-Saad 2017` formuły: 1.4 × 10³⁶ × cos(Φ)⁻⁴ × f_top⁻² ≈ 4 × 10³⁶.

Solver numeryczny z aktualnymi MC results daje 4.88 × 10³⁶.

Decyzja: canonical = **4 × 10³⁶ yr** (analityczna, zaokrąglona).

### Λ = 0.23 (⚠️)

Wartość z `Spin10Predictions.cosmological_constant` ≈ 0.23-0.26.
Obserwowana Ω_Λ ≈ 0.69 (ΛCDM).

**Różnica ~3×.** To jest znany problem modelu („Λ-problem"). Recenzent flagował to w `docs/RECENZJA-NAUKOWA.md` §10.

Decyzja: canonical = **0.23** (z formuły modelowej). Duża rozbieżność z obserwacją → ⚠️.

## Wymuszenie spójności

Poniższe pliki zostały zaktualizowane, aby używać wartości z `reference_values.py`:

1. **`src/spin10_engine.py`** — `Spin10Constants.M_SUSY` z 1000 → 5000 GeV
2. **`src/spin10_engine_v9.py`** — domyślna wartość M_GUT w komunikatach
3. **`docs/RECENZJA-NAUKOWA.md`** — wszystkie odwołania do M_GUT używają 1 × 10¹⁶
4. **`docs/DERIVATION-AUDIT.md`** — audyt zaktualizowany

## Użycie

```python
from reference_values import M_GUT, N_S, M_SUSY, get

# Użyj canonical
print(f"M_GUT = {M_GUT.canonical:.2e} GeV")  # 1.00e+16
print(f"n_s = {N_S.canonical:.4f}")          # 0.9667

# Sprawdź spójność
from reference_values import check_all_consistency
result = check_all_consistency()
if not result['all_consistent']:
    print(f"⚠️ Niespójności w: {result['inconsistencies']}")
```

## Testy (`tests/test_reference_values.py`)

Weryfikują:
- Każda wartość referencyjna ma zdefiniowane canonical, numerical, unit
- `is_consistent` zwraca True gdy `discrepancy ≤ tolerance`
- `check_all_consistency()` raportuje wszystkie niespójności
- Tabela Markdown jest generowana poprawnie

---

*Rekomendacja Priorytet 1, punkt 4 z recenzji wdrożona. Single source of truth: `src/reference_values.py`.*
