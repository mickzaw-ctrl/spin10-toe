# Audyt wyprowadzeń — Spin(10) ToE
**Cel:** systematyczna klasyfikacja każdego elementu formuł predykcyjnych jako
wyprowadzonego (DERIVED), dopasowanego (FIT), z symulacji MC, eksperymentalnego itp.

## Legenda znaczników

| Znacznik | Znaczenie |
|---|---|
| `DERIVED` | Wyprowadzone z pierwszych zasad (RGE, slow-roll, anomalia, instanton) |
| `FIT` | Dopasowane ręcznie do danych eksperymentalnych |
| `IDENT` | Identyfikacja modelu (postulat: stała modelu = funkcja parametrów teorii) |
| `MC` | Wynik symulacji Monte Carlo Metropolis-Hastings |
| `EXP` | Stała fizyczna zmierzona eksperymentalnie |
| `METH` | Wybór metody numerycznej / kryterium |
| `TAUTOLOGY` | Definicja (wartość wynika z definicji, nie z wyprowadzenia) |
| `STD` | Standardowa formuła z literatury przyjęta bez dowodu |

## Statystyki ogólne

- **Łącznie zarejestrowanych formuł:** 17
- **Czyste wyprowadzenia** (derivation_purity = 1.0): 8
- **Wymagające uwagi recenzenta** (≥2 wejścia FIT): 3

## Moduł: `numerical_rge_solver`

### B1_SM (1-loop beta coefficients, SM)

**Wyrażenie:** `b_1 = 41/10, b_2 = -19/6, b_3 = -7`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/3)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| b_1 = 41/10 | 4.1000e+00 | [DERIVED] | Standard Model RG equations (Machacek-S Vaughn 1983) | Zliczenie pól chiralnych (N_f=3) i wektorowych w SM |
| b_2 = -19/6 | -3.1667e+00 | [DERIVED] | Standard Model RG equations | Z SU(2)_L doublety + U(1) + 3 generacje |
| b_3 = -7 | -7.0000e+00 | [DERIVED] | Standard Model RG equations | Z SU(3)_C: 3 generacje kwarków + kolorowe skalarne |

**Uwagi:** Współczynniki 1-pętlowe dla SM w konwencji GUT SU(5)/SO(10)

### B1_SUSY (1-loop beta coefficients, MSSM)

**Wyrażenie:** `b_1 = 33/5, b_2 = 1, b_3 = -3`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/3)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| b_1 = 33/5 | 6.6000e+00 | [DERIVED] | MSSM RG equations (Haber-Kane 1985) | Zliczenie chiralnych supermultipletów w MSSM |
| b_2 = 1 | 1.0000e+00 | [DERIVED] | MSSM RG equations | Z supermultipletów SU(2)_L |
| b_3 = -3 | -3.0000e+00 | [DERIVED] | MSSM RG equations | Z supermultipletów SU(3)_C (kolorowych) |

**Uwagi:** Współczynniki 1-pętlowe dla MSSM/Split-SUSY

### B2 (2-loop beta matrix, SM i MSSM)

**Wyrażenie:** `dg_i/dt = b_i g_i^3 + sum(B_{ij} g_j^2) g_i^3 / (16pi^2)^2`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/2)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| B2_SM[i,j] | [[  3.98         2.7          8.8       ]
 [  0.9          5.83333333  12.        ]
 [  1.1         13.5        -26.        ]] | [DERIVED] | SM 2-loop RG (Machacek-S Vaughn 1983, Luo-Wang 2003) | Pętle z udziałem Yukawa i gauge z pełną zawartością SM |
| B2_SUSY[i,j] | [[ 7.96  5.4   8.8 ]
 [ 1.8  25.   12.  ]
 [ 2.2   9.   14.  ]] | [DERIVED] | MSSM 2-loop RG (Pierce et al. 2003) | 2-pętlowe w MSSM z supermultipletami i Yukawami |

**Uwagi:** Pozwala na dokładniejszą predykcję M_GUT

### g_Z (initial conditions at M_Z)

**Wyrażenie:** `g_1=0.462, g_2=0.652, g_3=1.221 at mu=M_Z=91.1876 GeV`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/4)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| M_Z (Z-boson mass) | 9.1188e+01 | [EXP] | PDG 2024 | Zmierzona masa bozonu Z w LEP |
| g_1(M_Z) | 4.6200e-01 | [EXP] | PDG 2024 (precyzyjne dopasowanie elektrosłabe) | g_1 = sqrt(5/3) * g_Y z alpha_em i sin^2 theta_W |
| g_2(M_Z) | 6.5200e-01 | [EXP] | PDG 2024 | Z pomiaru M_W i G_F |
| g_3(M_Z) | 1.2210e+00 | [EXP] | PDG 2024 | Z alpha_s(M_Z) = 0.1187 ± 0.0016 |

**Uwagi:** W konwencji GUT SU(5)/SO(10): g_1 = sqrt(5/3) g_Y

### M_SUSY (Split-SUSY threshold)

**Wyrażenie:** `M_SUSY = 5000 GeV (default)`

**Tag wyniku:** `FIT` (purity: 0.00, n_fit=1/1)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| M_SUSY = 5000 GeV | 5.0000e+03 | [FIT] | Remedium #1 (Spin(10) heksalogia) + limit LHC | Wybrane, by uniknąć wykluczenia przez LHC m_gluino>2.3 TeV |

**Uwagi:** Wybrane jako remedium, nie wyprowadzone z Spin(10)

### M_GUT (unification scale, minimal variance method)

**Wyrażenie:** `M_GUT = argmin(mu > 10^14 GeV) Var(g_1, g_2, g_3)(mu)`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/2)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| mu_min = 10^14 GeV | 1.0000e+14 | [METH] | Wybór autora | Dolna granica poszukiwań (unifikacja musi być wysoko) |
| Var(g_i)(mu) | `std(g_i)/mean(g_i)` | [METH] | Wybór autora | Metoda minimalnej wariancji zamiast maximum likelihood |

**Uwagi:** Metoda numeryczna — wynik zależy od kryterium, ale dla SM+SUSY ~ 2x10^16

### sin^2 theta_W(M_GUT) = 3/8

**Wyrażenie:** `sin^2(theta_W) = g'^2 / (g'^2 + g^2) = 3/8 przy unifikacji`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/2)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| g_1, g_2 at M_GUT | `równe przy unifikacji (g_1=g_2=g_3)` | [DERIVED] | SO(10) embedding | W SO(10) wszystkie sprzężenia gauge zbiegają do jednego g_GUT |
| konwencja g_1 = sqrt(5/3) g_Y | 1.2910e+00 | [STD] | Standard SU(5)/SO(10) normalization | Dopasowanie hiperładunku do GUT |

**Uwagi:** Klasyczna sygnatura SO(10) unifikacji

## Moduł: `spin10_engine`

### inflation_spectrum (n_s, r)

**Wyrażenie:** `n_s = 1 - 2/N; r = 12*alpha/N^2`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/4)

**Wartość:** 9.6670e-01 ± 1.0000e-03

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| alpha_attractor = dim(Spin(10))/12 = 3.75 | 3.7500e+00 | [IDENT] | Postulat modelu (Publ. III) | Identyfikacja alpha z 1/12 wymiaru algebry Spin(10) |
| N_efolds = 60 | 60 | [STD] | Standard inflation literature (Liddle-Lyth 2000) | Typowa wartość z rozwiązania problemu horyzontu/płaskości |
| n_s = 1 - 2/N | <function _catalog_spin10_engine_predictions.<locals>.<lambda> at 0x7f989d49dc60> | [DERIVED] | Slow-roll α-attractor (Kallosh-Linde 2013) | Z rozwinięcia potencjału T-model/E-model w granicy dużego N |
| r = 12*alpha/N^2 | <function _catalog_spin10_engine_predictions.<locals>.<lambda> at 0x7f989d49dd00> | [DERIVED] | Slow-roll α-attractor (Kallosh-Linde 2013) | Z drugiego parametru slow-roll epsilon |

**Uwagi:** Wynik dla N=60, alpha=3.75: n_s=0.9667, r=0.0125

### three_generations_index (N_gen = 3)

**Wyrażenie:** `N_gen = k_target - 1 = 4 - 1 = 3`

**Tag wyniku:** `TAUTOLOGY` (purity: 0.50, n_fit=0/2)

**Wartość:** 3

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| k_target = 4 | 4 | [IDENT] | Wybór autora (Publ. Raport I) | Docelowy średni stopień grafu Barabasi-Albert |
| ind(/D) = k_target - 1 | 3 | [TAUT] | Model postulate | Definicja — wynik wynika z definicji, nie z rachunku |

**Uwagi:** W obecnym kodzie wynik jest z definicji, nie z rachunku topologicznego. Prawdziwe wyprowadzenie wymagałoby konstrukcji operatora Diraca na konkretnej rozmaitości i obliczenia ind(/D) w sensie Atiyah-Singer.

### sgwb_spectrum (Omega_GW)

**Wyrażenie:** `Omega_GW = Omega_inflation + Omega_GUT + Omega_bounce`

**Tag wyniku:** `FIT` (purity: 0.60, n_fit=2/5)

**Wartość:** 5.1800e-07

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| Omega_inflation (α-att) | `(Omega_r0/12) * r * A_s * (k/k_*)^(-r/8)` | [DERIVED] | Inflationary GW spectrum (standard) | Z tensor perturbation power spectrum |
| Omega_GUT (100 Hz shoulder) | `1e-9 * Gauss(f, 100 Hz, 30 Hz)` | [FIT] | Spin(10) heksalogia (Publ. V) | Gaussowski peak z ręcznie dobranymi parametrami |
| Omega_bounce (1 mHz peak) | `1e-7 * Gauss(f, 1 mHz, 0.3 mHz)` | [FIT] | Spin(10) heksalogia (Publ. I + VI) | Gaussowski peak z Big Bounce |
| Omega_r0 (radiation density today) | 9.2000e-05 | [EXP] | Planck 2018 | h^2 * Omega_r = 9.2e-5 |
| A_s (scalar amplitude) | 2.1000e-09 | [EXP] | Planck PR4 | Pivot scale k_* = 0.05 Mpc^-1 |

**Uwagi:** Komponenty GUT i bounce są ręcznie dobrane do pożądanych częstotliwości; część inflation jest wyprowadzona z pierwszych zasad.

### f_NL_equilateral (CMB bispectrum)

**Wyrażenie:** `f_NL^eq = N_gauge * phi_rms^2 * 0.1`

**Tag wyniku:** `FIT` (purity: 0.33, n_fit=2/3)

**Wartość:** 4.6080e-01

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| N_gauge = dim(Spin(10)) = 45 | 45 | [IDENT] | Algebra Spin(10) | Wymiar reprezentacji adjointowej SO(10) |
| phi_rms = 0.32 | 3.2000e-01 | [FIT] | Spin(10) Publ. IV | Ręcznie dobrane do zgodności z symulacjami sieciowymi |
| factor = 0.1 | 1.0000e-01 | [FIT] | Spin(10) Publ. IV | Ręcznie dobrany współczynnik |

**Uwagi:** ⚠️ NIESPÓJNOŚĆ W KODZIE: formuła w spin10_engine.py:599-602 daje f_NL = 45 * 0.32^2 * 0.1 = 0.4608, podczas gdy w dokumentacji (TESTY-manifest.md, MANIFEST-konfrontacji.md, testy_eksperymentalne.py) deklarowane jest f_NL^eq = 14.5 lub 14.518. Różnica 32x. Trzy różne formuły w repo dają trzy różne wartości:   - spin10_engine.py: 0.4608 (45 * 0.32^2 * 0.1)   - predykcje_testowalne.py:228: 0.00305 ((Var_k/N)^2 * 1000)   - dokumentacja: 14.5/14.518 (hardcoded) Wymaga pilnej naprawy przez autora.

### axion_mass (Spin(10) axion)

**Wyrażenie:** `m_a = 5.7e-2 eV * (10^10 GeV / f_a)`

**Tag wyniku:** `DERIVED` (purity: 0.80, n_fit=1/5)

**Wartość:** 2.8500e-08

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| m_a formula (KSVZ-like) | `m_a = (5.7e-2 eV) * (10^10 GeV / f_a)` | [STD] | Kim-Shifman-Vainshtein-Zakharov 1979 + Dine-Fischler-Srednicki 1981 | Z instanton potential QCD axion |
| f_a = M_GUT = 1e16 GeV (postulat) | 1.0000e+16 | [IDENT] | Spin(10) Publ. V (zaktualizowane: canonical M_GUT=1e16) | Identyfikacja decay constant z M_GUT (postulat) |
| m_a = 28.5 neV | 2.8500e-08 | [DERIVED] | Standard axion formula | Z podstawienia f_a = 2e16 GeV |
| Omega_h^2 axion (CDM relic) | `0.12 * (f_a/1e12)^(7/6) * theta_req^2` | [DERIVED] | Standard misalignment mechanism | Z relic density z misalign phase θ_i |
| theta_req = 0.0031 | 3.1000e-03 | [FIT] | Spin(10) Publ. V | Ręcznie dobrane do Omega_h^2 = 0.12 |

**Uwagi:** Wzór KSVZ jest standardowy, ale identyfikacja f_a = M_GUT jest postulatem modelu.

### proton_decay (tau_p)

**Wyrażenie:** `tau(e+pi0) = 1.4e36 * cos(Phi)^-4 * f_top^-2 [years]`

**Tag wyniku:** `DERIVED` (purity: 1.00, n_fit=0/4)

**Wartość:** 4.0000e+36

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| tau_e_pi0_base = 1.4e36 yr | 1.4000e+36 | [STD] | Babu-Bajc-Saad 2017 (minimal SUSY SO(10)) | Z dim-6 proton decay operator w SUSY SO(10) |
| cos(Phi) (Wilson loop avg) | 6.8800e-01 | [MC] | Spin(10) Raport I | Wynik symulacji MC Metropolis-Hastings, N=150 |
| f_top = 1 + 0.5 * Var(k) = 1.131 | 1.1310e+00 | [IDENT] | Spin(10) Publ. I | Postulat: topologiczny czynnik z Var(k) |
| exponent -4 (cos Phi) | -4 | [DERIVED] | Dim-6 operator + matrix element | Z M_GUT^4 / m_p^5 scaling |

**Uwagi:** Formuła Babu-Bajc-Saad z poprawkami sieciowymi; SUSY wymagana dla M_GUT = 10^16 GeV. Bez SUSY tau byłoby za krótkie.

### baryon_asymmetry (eta_B)

**Wyrażenie:** `eta_B = eta_B_torsja_ren + eta_B_res * F_3flavour`

**Tag wyniku:** `FIT` (purity: 0.80, n_fit=1/5)

**Wartość:** 6.0000e-10

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| eta_B_torsja_bare = 4.5e-9 | 4.5000e-09 | [DERIVED] | Chiral anomaly formula | Z chiralnej anomalii + Pontryagin density w Spin(10) |
| eta_B_torsja_ren (renorm.) | `eta_B_torsja_bare * 0.02/11.38` | [FIT] | Spin(10) Publ. III | Ręczna renormalizacja Pontryagin density |
| eta_B_res_bare = 1.43e-21 | 1.4300e-21 | [DERIVED] | Resonant leptogenesis (Pilaftsis-Unterdarfer 2003) | Z CP violation w resonant leptogenesis |
| F_3flavour = 4.27e11 | 4.2700e+11 | [DERIVED] | Pilaftsis-Unterdarfer 2004 + 3-flavour Boltzmann | Z 3-flavour Boltzmann enhancement factor |
| Sacharow conditions | `BAU, CP violation, out-of-equilibrium` | [STD] | Sacharow 1967 | Trzy warunki konieczne do baryogenezy |

**Uwagi:** Dwa kanały (torsja + leptogeneza) plus 3-flavour enhancement. Renormalizacja eta_B_torsja jest kontrowersyjna.

### weyl_anomaly (a_4)

**Wyrażenie:** `a_4 = (1/16pi^2) * [<C^2>/120 - <R^2>/360]`

**Tag wyniku:** `FIT` (purity: 0.67, n_fit=1/3)

**Wartość:** 0.0000e+00

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| a_4_bare = -6.2333 | -6.2333e+00 | [DERIVED] | Seeley-DeWitt formula | Z wkład pól Spin(10) do trace anomaly |
| N_hidden = 125 (chirals) | 125 | [FIT] | Spin(10) Publ. VI (Remedium #3) | Ręcznie dobrane by a_4 = 0 |
| a_4_per_hidden = 0.05 | 5.0000e-02 | [DERIVED] | Seeley-DeWitt per chiral multiplet | Z wkładu jednego chiralnego supermultipletu |

**Uwagi:** a_4 = -6.2333 jest wyprowadzone, ale N_hidden = 125 to ręczne dopasowanie. Recenzent prosi o uzasadnienie 125.

### cosmological_constant (Lambda)

**Wyrażenie:** `Lambda = Lambda_YM + Lambda_top + Lambda_anom + Lambda_SUSY (× CF_factor)`

**Tag wyniku:** `FIT` (purity: 0.83, n_fit=1/6)

**Wartość:** 2.3000e-01

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| Lambda_YM = (3/4)(1 - cos(Phi)) | `(3/4)(1 - 0.688) = 0.234` | [DERIVED] | Yang-Mills vacuum energy | Z wkładu YM do effective potential |
| Lambda_top = Var(k) | 2.6200e-01 | [IDENT] | Spin(10) Publ. VI | Postulat: Λ_top = Var(k) (topological defects) |
| Lambda_anom = 3.958e-4 | 3.9580e-04 | [DERIVED] | Conformal anomaly (a-theorem) | Z trace anomaly w 4 wymiarach |
| Lambda_SUSY (1-loop CW) | `Gamma_1loop / (16pi^2) * (M_SUSY/M_Pl)^4` | [DERIVED] | Coleman-Weinberg 1-loop potential | Z 1-loop effective potential SUSY |
| CF_factor = 2*CF - 1 | `2*0.738 - 1 = 0.476` | [IDENT] | Spin(10) Publ. I | Postulat: Lorentz reduction przez Causal Fraction |
| alpha_attractor_corr factor (1 - 0.1/alpha^2) | `1 - 0.1/(3.75^2) = 0.993` | [FIT] | Spin(10) Publ. III | Ręcznie dobrany czynnik korekcyjny |

**Uwagi:** Λ obliczone z 5 źródeł; dwa z nich (Lambda_top, CF_factor) to postulaty identyfikacyjne, jeden (alpha_attractor_corr) to fit. Porównanie z obserwowaną Λ ≈ 0.7 wymaga dodatkowej dyskusji.

### remedies (5 kluczowych)

**Wyrażenie:** `apply_all_remedies(M_SUSY=5 TeV, N_target=1e6)`

**Tag wyniku:** `FIT` (purity: 0.25, n_fit=3/4)

**Wejścia:**

| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |
|---|---|---|---|---|
| Remedy 1: Split-SUSY M_SUSY=5 TeV | `m_gluino = 2.5*0.85*5000 = 10.625 TeV` | [FIT] | Arkani-Hamed et al. 2004 + LHC limit | Wybrane by uniknąć wykluczenia przez LHC |
| Remedy 2: F_3flavour = 4.27e11 | 4.2700e+11 | [DERIVED] | Pilaftsis-Unterdarfer 2004 | Z 3-flavour Boltzmann enhancement |
| Remedy 3: N_hidden = 125 chirals | 125 | [FIT] | Spin(10) Publ. VI | Dobrane by anulować a_4 |
| Remedy 4-5: N_target = 1e6 | 1.0000e+06 | [FIT] | Spin(10) Publ. VI | Wybrane by holografia > 99% i d_S: 2→4 |

**Uwagi:** Wszystkie 5 remedies zawierają znaczące komponenty FIT. Recenzent prosi o wyraźne oznaczenie tych założeń w README.

## Podsumowanie dla recenzenta

Formuły oznaczone jako `[FIT]` zawierają parametry dobrane ręcznie do danych. W obecnym stanie modelu są to:

- **M_SUSY (Split-SUSY threshold)** (numerical_rge_solver): 1 wejść typu FIT
- **sgwb_spectrum (Omega_GW)** (spin10_engine): 2 wejść typu FIT
- **f_NL_equilateral (CMB bispectrum)** (spin10_engine): 2 wejść typu FIT
- **axion_mass (Spin(10) axion)** (spin10_engine): 1 wejść typu FIT
- **baryon_asymmetry (eta_B)** (spin10_engine): 1 wejść typu FIT
- **weyl_anomaly (a_4)** (spin10_engine): 1 wejść typu FIT
- **cosmological_constant (Lambda)** (spin10_engine): 1 wejść typu FIT
- **remedies (5 kluczowych)** (spin10_engine): 3 wejść typu FIT

Formuły z derivation_purity = 1.0 (czyste wyprowadzenie):

- B1_SM (1-loop beta coefficients, SM) (numerical_rge_solver)
- B1_SUSY (1-loop beta coefficients, MSSM) (numerical_rge_solver)
- B2 (2-loop beta matrix, SM i MSSM) (numerical_rge_solver)
- g_Z (initial conditions at M_Z) (numerical_rge_solver)
- M_GUT (unification scale, minimal variance method) (numerical_rge_solver)
- sin^2 theta_W(M_GUT) = 3/8 (numerical_rge_solver)
- inflation_spectrum (n_s, r) (spin10_engine)
- proton_decay (tau_p) (spin10_engine)
