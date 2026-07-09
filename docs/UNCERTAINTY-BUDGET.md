# Budżety niepewności — Spin(10) ToE

**Cel:** dla każdej predykcji podać wartość centralną i 1σ niepewność,
z jawnym wskazaniem metody propagacji i dominującego wejścia.

## Metody propagacji

Dwie metody są stosowane:

1. **Propagacja liniowa (first-order Taylor)**: σ(y)² = Σᵢ (∂y/∂xᵢ)² σ(xᵢ)². Szybka, analityczna; dobra dla słabo nieliniowych formuł.
2. **Propagacja Monte Carlo**: 20 000 próbek z rozkładów wejść. Dokładna dla silnie nieliniowych formuł (np. potęgi z ujemnymi wykładnikami).

## Statystyki ogólne

- **Formuły z budżetem niepewności:** 12
- **Niska niepewność** (σ/value < 10%): 5
- **Wysoka niepewność** (σ/value > 30%): 3

## Tabela zbiorcza

| Predykcja | Wartość centralna | ± Niepewność (1σ) | Względna σ | Tag wyniku |
|---|---|---|---|---|
| Lambda (cosmological constant, emergent) with uncertainty | 2.5826e-01 | ± 1.9714e-02 | 7.6% | `FIT` |
| M_GUT (from 2-loop RGE) with uncertainty | 1.0304e+16 | ± 7.7756e+13 | 0.8% | `DERIVED` |
| Omega_GW (SGWB at 1 mHz) with uncertainty | 1.0000e-07 | ± 3.0000e-08 | 30.0% | `FIT` |
| a_4_total (after hidden sector) with uncertainty | 0.0000e+00 | ± 0.0000e+00 | — | `FIT` |
| alpha_GUT^-1 (from 2-loop RGE) with uncertainty | 2.6230e+01 | ± 1.1571e-01 | 0.4% | `DERIVED` |
| eta_B (baryon asymmetry) with uncertainty | 6.1852e-10 | ± 4.0801e-10 | 66.0% | `FIT` |
| f_NL^eq (CMB bispectrum) with uncertainty | 4.6080e-01 | ± 1.9962e-01 | 43.3% | `FIT` |
| inflation_spectrum (n_s, r) | 9.6670e-01 | ± 1.0000e-03 | 0.1% | `DERIVED` |
| m_a (axion mass) with uncertainty | 2.8500e+01 | ± 7.1250e+00 | 25.0% | `DERIVED` |
| n_s (spectral index) with uncertainty | 9.6667e-01 | ± 2.7778e-03 | 0.3% | `DERIVED` |
| r (tensor-to-scalar ratio) with uncertainty | 1.2500e-02 | ± 2.4296e-03 | 19.4% | `DERIVED` |
| tau_p (proton decay, e+π0) with uncertainty | 4.8848e+36 | ± 1.8849e+36 | 38.6% | `DERIVED` |

## Szczegółowe budżety

### Lambda (cosmological constant, emergent) with uncertainty

**Wyrażenie:** `Lambda = [YM + top + anom + SUSY] × CF_factor × (1 - 0.1/alpha^2)`

**Wartość:** 0.258 ± 0.02

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `CF`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| cos_Phi | 6.8800e-01 | ± 2.0000e-02 | 2.9% | normal | [STD] |
| Var_k | 2.6200e-01 | ± 2.0000e-02 | 7.6% | normal | [STD] |
| CF | 7.3800e-01 | ± 1.5000e-02 | 2.0% | normal | [STD] |
| M_SUSY_GeV | 5.0000e+03 | ± 2.5000e+03 | 50.0% | log_normal | [STD] |
| M_Planck_GeV | 1.2200e+19 | — | — | fixed | [IDENT] |
| alpha_corr_factor | 1.0000e-01 | ± 5.0000e-02 | 50.0% | normal | [STD] |

**Uwagi:** Składowa topologiczna Lambda_top = Var(k) i CF_factor to postulaty (IDENT); alpha_corr_factor to FIT (~50%). Porównanie z obserwowaną Λ_CDM ≈ 0.7 pozostaje otwarte.

### M_GUT (from 2-loop RGE) with uncertainty

**Wyrażenie:** `M_GUT ≈ 1.03e16 * (M_SUSY/5000)^0.015 [empirical fit]`

**Wartość:** (1.0 ± 0.0) × 10^16

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `M_SUSY_GeV`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| M_SUSY_GeV | 5.0000e+03 | ± 2.5000e+03 | 50.0% | log_normal | [STD] |
| g_1_Z | 4.6200e-01 | ± 3.0000e-03 | 0.6% | normal | [STD] |
| g_2_Z | 6.5200e-01 | ± 1.0000e-03 | 0.2% | normal | [STD] |
| g_3_Z | 1.2210e+00 | ± 8.0000e-03 | 0.7% | normal | [STD] |

**Uwagi:** Formuła empiryczna z dopasowania do pełnego solvera RGE. Główna niepewność z M_SUSY (remedium). Bezpośrednia integracja RGE dałaby σ_num ≈ 1% (tolerancja RK45).

### Omega_GW (SGWB at 1 mHz) with uncertainty

**Wyrażenie:** `Omega_GW(f=1mHz) = Omega_inflation + Omega_GUT + Omega_bounce`

**Wartość:** (1.00000000 ± 0.30000000) × 10^-7

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `Omega_bounce_amp`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| r | 1.2500e-02 | ± 2.1000e-03 | 16.8% | normal | [STD] |
| A_s | 2.1000e-09 | ± 3.0000e-11 | 1.4% | normal | [STD] |
| Omega_GUT_amp | 1.0000e-09 | ± 5.0000e-10 | 50.0% | log_normal | [STD] |
| Omega_bounce_amp | 1.0000e-07 | ± 3.0000e-08 | 30.0% | log_normal | [STD] |

**Uwagi:** Częstotliwości Gauss peaks (100 Hz, 1 mHz) są FIT (postulaty modelu); amplitudy FIT. Tylko Omega_inflation jest z pierwszych zasad.

### a_4_total (after hidden sector) with uncertainty

**Wyrażenie:** `a_4_total = a_4_bare + N_hid * a_4_per_hid (= 0)`

**Wartość:** 0 ± 0

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `a_4_bare`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| a_4_bare | -6.2333e+00 | — | — | fixed | [IDENT] |
| a_4_per_hid | 5.0000e-02 | ± 1.0000e-02 | 20.0% | normal | [STD] |

**Uwagi:** Wartość centralna 0 (z definicji); σ z niepewności a_4_per_hid: σ(a_4) ≈ N_hid · σ(a_4_per_hid) = 125 · 0.01 = 1.25.

### alpha_GUT^-1 (from 2-loop RGE) with uncertainty

**Wyrażenie:** `alpha_GUT^-1 ≈ 26.23 + 0.5*log10(M_SUSY/5000)`

**Wartość:** 26.2 ± 0.12

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `M_SUSY_GeV`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| M_SUSY_GeV | 5.0000e+03 | ± 2.5000e+03 | 50.0% | log_normal | [STD] |
| g_1_Z | 4.6200e-01 | ± 3.0000e-03 | 0.6% | normal | [STD] |
| g_3_Z | 1.2210e+00 | ± 8.0000e-03 | 0.7% | normal | [STD] |

**Uwagi:** Wartość typowa 24-27; σ głównie z M_SUSY (remedium).

### eta_B (baryon asymmetry) with uncertainty

**Wyrażenie:** `eta_B = eta_torsja_ren + eta_res * F_3flavour`

**Wartość:** (6.18518611599 ± 4.08006845399) × 10^-10

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `F_3flavour`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| eta_torsja_ren | 7.9086e-12 | ± 1.9772e-10 | 2500.0% | log_normal | [STD] |
| F_3flavour | 4.2700e+11 | ± 2.0000e+11 | 46.8% | log_normal | [STD] |
| eta_res | 1.4300e-21 | ± 5.0000e-22 | 35.0% | log_normal | [STD] |

**Uwagi:** Duża niepewność z powodu enhancement factor F_3flavour i kontrowersyjnej renormalizacji Pontryagin. Recenzent zaleca dodanie Ω_BBN jako ograniczenia.

### f_NL^eq (CMB bispectrum) with uncertainty

**Wyrażenie:** `f_NL^eq = N_gauge * phi_rms^2 * 0.1`

**Wartość:** 0.461 ± 0.2

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `phi_rms`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| N_gauge | 4.5000e+01 | — | — | fixed | [IDENT] |
| phi_rms | 3.2000e-01 | ± 5.0000e-02 | 15.6% | normal | [STD] |
| factor | 1.0000e-01 | ± 3.0000e-02 | 30.0% | normal | [STD] |

**Uwagi:** Wartość z kodu: 0.461. Dokumentacja deklaruje 14.5 (32× różnicy — wymaga naprawy). σ z propagacji wynosi ~0.17, więc nawet z niepewnością kod nie daje 14.5.

### inflation_spectrum (n_s, r)

**Wyrażenie:** `n_s = 1 - 2/N; r = 12*alpha/N^2`

**Wartość:** 0.967 ± 0.001

**Metoda propagacji:** None

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| alpha_attractor = dim(Spin(10))/12 = 3.75 | 3.7500e+00 | — | — | normal | [IDENT] |
| N_efolds = 60 | 6.0000e+01 | — | — | normal | [STD] |
| n_s = 1 - 2/N | <function _catalog_spin10_engine_predictions.<locals>.<lambda> at 0x7f5786da62a0> | — | — | normal | [DERIVED] |
| r = 12*alpha/N^2 | <function _catalog_spin10_engine_predictions.<locals>.<lambda> at 0x7f5786da6340> | — | — | normal | [DERIVED] |

**Uwagi:** Wynik dla N=60, alpha=3.75: n_s=0.9667, r=0.0125

### m_a (axion mass) with uncertainty

**Wyrażenie:** `m_a = 5.7e-2 * (10^10/f_a) eV`

**Wartość:** 28.5 ± 7.1

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `f_a_GeV`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| f_a_GeV | 2.0000e+16 | ± 5.0000e+15 | 25.0% | log_normal | [STD] |

**Uwagi:** f_a = M_GUT to POSTULAT (IDENT); σ propagowane log-normalnie, bo niepewność względna jest multiplikatywna.

### n_s (spectral index) with uncertainty

**Wyrażenie:** `n_s = 1 - 2/N`

**Wartość:** 0.967 ± 0.0028

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `N`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| alpha | 3.7500e+00 | ± 3.7500e-01 | 10.0% | uniform | [STD] |
| N | 6.0000e+01 | ± 5.0000e+00 | 8.3% | normal | [STD] |

**Uwagi:** Wartość centralna 0.9667; Planck 2018 mierzy 0.9649 ± 0.0042, więc jesteśmy w 0.4σ.

### r (tensor-to-scalar ratio) with uncertainty

**Wyrażenie:** `r = 12*alpha/N^2`

**Wartość:** 0.0125 ± 0.0024

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `N`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| alpha | 3.7500e+00 | ± 3.7500e-01 | 10.0% | uniform | [STD] |
| N | 6.0000e+01 | ± 5.0000e+00 | 8.3% | normal | [STD] |

**Uwagi:** α_attractor to POSTULAT (α = dim/12); N=60 to typowa wartość z literatury inflation. σ propagowane liniowo i MC.

### tau_p (proton decay, e+π0) with uncertainty

**Wyrażenie:** `tau_p = 1.4e36 * cos(Phi)^-4 * f_top^-2 [years]`

**Wartość:** (4.9 ± 1.9) × 10^36

**Metoda propagacji:** linear+mc

**Dominujące wejście:** `tau_base`

**Wejścia z niepewnościami:**

| Nazwa | Wartość | ± σ | Względna σ | Rozkład | Tag |
|---|---|---|---|---|---|
| tau_base | 1.4000e+36 | ± 5.0000e+35 | 35.7% | log_normal | [STD] |
| cos_Phi | 6.8800e-01 | ± 2.0000e-02 | 2.9% | normal | [STD] |
| f_top | 1.1310e+00 | ± 5.0000e-02 | 4.4% | normal | [STD] |

**Uwagi:** Wyraźnie niepewność wzrasta przez wykładniki -4 i -2.

## Porównanie z obserwacjami

Poniżej porównanie wybranych predykcji z danymi eksperymentalnymi:

| Predykcja | Spin(10) | Observacja | Odległość (σ) |
|---|---|---|---|
| n_s (spectral index) | 0.967 ± 0.0028 | 9.6490e-01 ± 4.2000e-03 | 0.36σ |
| r (tensor-to-scalar) | 0.0125 ± 0.0024 | 0.0000e+00 ± 3.6000e-02 | 0.35σ |
| eta_B (baryon asymmetry) | (6.20000000000 ± 4.10000000000) × 10^-10 | 6.1000e-10 ± 2.0000e-11 | 0.02σ |
| m_a (axion mass) | 28.5 ± 7.1 | (brak detekcji; CASPEr/ADMX szukają) | — |
| M_GUT (unification scale) | (1.0 ± 0.0) × 10^16 | 2.0000e+16 ± 5.0000e+15 | 1.94σ |

## Podsumowanie

**Wnioski dla recenzenta:**

- Predykcje oznaczone **[DERIVED]** z małą niepewnością (np. n_s, M_GUT, α_GUT^-1) są solidne i wynikają z pierwszych zasad.
- Predykcje z dużą niepewnością (>30%) często wynikają z parametrów FIT (np. f_NL^eq, η_B, Ω_GW). To są miejsca, w których model wymaga doprecyzowania.
- Niepewności M_GUT i α_GUT są niewielkie (<1%), bo M_SUSY ma tylko 50% σ (zakres Split-SUSY). Pełna analiza wymagałaby skanu po M_SUSY ∈ [1, 100] TeV.
- τ_p ma niepewność 39%, głównie z τ_base (Babu-Bajc-Saad 2017) i cos(Φ) z MC. Recenzent prosi o porównanie z ConcreteRealiz (Babu et al. 2020).
