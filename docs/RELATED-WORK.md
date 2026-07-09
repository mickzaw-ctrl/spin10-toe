# Related work — Spin(10) ToE na tle innych podejść do kwantowej grawitacji

**Cel:** kontekstualizacja Spin(10) ToE na tle istniejących podejść do kwantowej grawitacji, zgodnie z rekomendacją **Priorytet 1, punkt 5** z `docs/RECENZJA-NAUKOWA.md` (Dodanie sekcji "Related work").

Porównywane frameworki:

| # | Framework | Akronim | Główne referencje |
|---|---|---|---|
| 1 | **Causal Dynamical Triangulations** | CDT | Ambjorn, Jurkiewicz, Loll |
| 2 | **Spin Foams / Loop Quantum Gravity** | SF/LQG | Rovelli, Barrett, Crane, Perez |
| 3 | **Group Field Theory** | GFT | Oriti, Baratin |
| 4 | **Causal Sets** | CS | Sorkin, Rideout, Dowker, Surya |
| 5 | **Spin(10) ToE (ten projekt)** | Spin(10) | Ślusarczyk |

---

## 1. Causal Dynamical Triangulations (CDT)

### 1.1. Konstrukcja

CDT (Ambjorn, Loll, Jurkiewicz, 1998-nadal) to podejście do kwantowej grawitacji, w którym czasoprzestrzeń jest aproksymowana przez **triangulacje 4D** z narzuconą strukturą kauzalną. Suma po historiach (path integral) po takich triangulacjach prowadzi do emergentnej geometrii:

- Simplexy 4D (5-wierzchołkowe) łączone w dyskretną rozmaitość
- Narzucona orientacja czasowa (każdy simplex ma jeden "początek" i jeden "koniec")
- Parametry: długość boku `a`, sprzężenie `κ₀`

### 1.2. Emergentna geometria

Kluczowy wynik CDT: w pewnym obszarze parametrów (faza "de Sitter") emerguje **ciągła 4D czasoprzestrzeń de Sittera**:

| Wielkość | CDT | Spin(10) ToE | Porównanie |
|---|---|---|---|
| Emergentna dim. | 4 | 4 | ✅ Identyczne |
| Topologia | S¹ × S³ (compact) | R⁴ (non-compact) | CDT: kompaktowa |
| Spectral dim. flow | 2 → 4 | 2 → 4 | ✅ Identyczne |
| Wymiar Hausdorffa | 4 (IR) | ~4 | ✅ |
| Action | Regge (ciągła grawitacja) | Dyskretna S_YM + S_deg | Inna forma |

### 1.3. Materia i testowalność

CDT może zawierać pola materii (skalary, pola YM), ale:
- Pełny Spin(10) GUT + SUSY **nie jest standardowo zaimplementowany**
- Testowanie przez pomiar spectral dimension jest propozycją (Ambjorn et al.)
- Brak porównywalnych predykcji fenomenologicznych z naszymi 38

### 1.4. Silne i słabe strony CDT vs Spin(10)

| | CDT | Spin(10) ToE |
|---|---|---|
| **Rygor matematyczny** | ✅ Bardzo wysoki | ⚠️ Heurystyczny (formuły) |
| **Emergent geometry** | ✅ Potwierdzona | ✅ (lazy random walk) |
| **Materia (Spin(10) GUT)** | ❌ Brak | ✅ Pełna |
| **SUSY** | ⚠️ Rzadko | ✅ Split-SUSY remedium |
| **Testowalność** | ⚠️ 1-2 predykcje | ✅ 38 predykcji |
| **Powtarzalność kodu** | ✅ Dostępna (Cactus) | ✅ Python (ten projekt) |

---

## 2. Spin Foams / Loop Quantum Gravity (SF/LQG)

### 2.1. Konstrukcja

Spin Foams (Barrett, Crane 1998; Rovelli, Reisenberger) to podejście, w którym:

- Stany kwantowe geometrii to **spin networks** (grafy z kolorami krawędzi = reprezentacje SU(2))
- Ewolucja czasowa przez **sumę po spin foamach** (2-kompleksach oznaczonych grupą SU(2))
- Dyskretyzacja przestrzeni: objętości i pola mają dyskretne widmo

### 2.2. Porównanie z Spin(10) ToE

| Aspekt | Spin Foams | Spin(10) ToE |
|---|---|---|
| Struktura dyskretna | Spin network (SU(2)) | Graf relacyjny (Barabasi-Albert) |
| Emergent geometry | ✅ (z kwantyzacji) | ✅ (z symulacji MC) |
| Materia (Yanga-Mills) | ⚠️ Wymaga rozszerzeń | ✅ Wbudowane |
| GUT (SU(5)/SO(10)) | ❌ Standardowo nie | ✅ Spin(10) |
| SUSY | ⚠️ Prace w toku | ✅ Split-SUSY |
| Testy phenomenologiczne | ⚠️ LIV, polymer effects | ✅ 38 predykcji |
| Korekty Einsteina | ✅ (przy continuum limit) | ❌ Nie wyprowadzone |

### 2.3. Kluczowe różnice

- **Spin Foams** używają **SU(2)** (zakładając izotropię). Spin(10) ToE używa **pełnej algebry Spin(10)** (45 generatorów, 10-wymiarowa reprezentacja fundamentalna).
- Spin Foams wymagają continuum limit do odtworzenia GR; Spin(10) ToE nie rozwija tego jawnie.
- Spin(10) ToE ma bardziej rozbudowaną fenomenologię (GUT, SUSY, axion, baryogenesis).

---

## 3. Group Field Theory (GFT)

### 3.1. Konstrukcja

GFT (Oriti 2007-nadal; Baratin, Oriti 2011) to **teoria pola na rozmaitości grupowej** z kombinatoryczną (nonlocalną) akcją:

- Pole φ(g₁, g₂, g₃, g₄) na SU(2)⁴ (lub rozszerzone)
- Akcja z wierzchołkami (vertex) i propagatorami (edge)
- Stany fizyczne to spin networks; dynamika to spin foams
- Tensor models: uogólnienie z O(N)ⁿ-symmetry

### 3.2. Porównanie z Spin(10) ToE

| Aspekt | GFT | Spin(10) ToE |
|---|---|---|
| Struktura | Pole na grupie + kombinatoryka | Graf z akcją YM |
| Emergent geometry | ✅ (condensate states) | ✅ (z symulacji MC) |
| Symetria pola | SU(2) lub G | SO(10) |
| SUSY | ⚠️ Trudne | ✅ Built-in |
| Cosmology | ✅ GFT condensate cosmology | ✅ α-attractor |
| Phenomenology | ⚠️ Wczesna faza | ✅ 38 testów |
| Rygor | ✅ Formalny | ⚠️ Numeryczny |

### 3.3. Kondensat GFT vs Spin(10) ToE

GFT condensate cosmology (Gielen, Oriti, Sindoni 2013) wyjaśnia emergentną geometrię przez kondensat pola GFT. Spin(10) ToE robi to przez MC equilibrium na grafie. Obie podejścia dają spectral dimension 2→4, ale z różnych mechanizmów.

---

## 4. Causal Sets (CS)

### 4.1. Konstrukcja

Causal Sets (Bombelli, Koul, Lee, Meyer, Sorkin 1987; Rideout, Sorkin 2001) to podejście, w którym czasoprzestrzeń jest **częściowo uporządkowanym zbiorem** (poset):

- Elementy = "zdarzenia" (atomy czasoprzestrzeni)
- Relacja `<` = przyczynowość
- Porządek kauzalny + liczba elementów ≈ objętość (Haas-Volume)
- Brak wbudowanej metryki — wyłania się z porządku

### 4.2. Porównanie z Spin(10) ToE

| Aspekt | Causal Sets | Spin(10) ToE |
|---|---|---|
| Struktura | Poset (częściowy porządek) | Graf z warstwami temporalnymi |
| Emergent geometry | ✅ (z porządku) | ⚠️ (postulowane przez η(△)) |
| Materia | ✅ (skalary, pola YM) | ✅ Pełny Spin(10) GUT |
| SUSY | ⚠️ Rzadko | ✅ Split-SUSY |
| Phenomenology | ✅ (LIV, dimension estimate) | ✅ 38 predykcji |
| Kryształy kauzalne | ✅ (Sorkin) | ❌ |

### 4.3. Krytyczne różnice

- **Causal Sets** używają porządku kauzalnego jako podstawowej struktury; **Spin(10) ToE** używa warstw temporalnych w grafie (heurystyczne).
- **Causal Sets** są bardziej minimalistyczne (brak symetrii gauge na poziomie fundamentalnym); **Spin(10) ToE** zakłada Spin(10) jako algebrę fundamentalną.
- Oba podejścia przewidują **spectral dimension 2→4**; Causal Sets to pokazują (Sorkin, Fotini Markopoulou), Spin(10) ToE mierzy (lazy random walk).

---

## 5. Spin(10) ToE — podsumowanie na tle innych

### 5.1. Tabela porównawcza (główne cechy)

| Cecha | CDT | SF/LQG | GFT | CS | Spin(10) ToE |
|---|---|---|---|---|---|
| **Algebra gauge** | brak | SU(2) | SU(2)/G | brak | **SO(10)** |
| **SUSY** | rzadko | prace | trudne | rzadko | ✅ Split-SUSY |
| **Emergent spectral dim. 2→4** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Pełny GUT (SU(5)/SO(10))** | ❌ | ❌ | ❌ | ❌ | ✅ |
| **Testy phenomenologiczne** | 1-2 | kilka | wczesne | kilka | **38** |
| **Kod open-source** | Cactus | różne | SageMath | różne | Python |
| **Powtarzalność** | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| **Continuum limit** | ✅ | ✅ | ⚠️ | n/a | ❌ |

### 5.2. Gdzie Spin(10) ToE jest silniejszy

1. **Pełne GUT + SUSY + Inflation**: Spin(10) ToE integruje Spin(10) GUT, Split-SUSY, α-attractor inflation, multi-bounce cosmology, Asymptotic Safety w jednym frameworku. CDT/SF/GFT/CS koncentrują się na grawitacji; materii dodają w rozszerzeniach.

2. **Testowalność**: 38 konkretnych predykcji z harmonogramem eksperymentów 2025-2040. Inne frameworki oferują 1-5 predykcji fenomenologicznych.

3. **Kwantowe fluktuacje**: Solver Mukhanov-Sasaki liczy widmo pierwotne **numerycznie** (nie tylko asymptotycznie). To wyjątkowe w porównaniu z innymi frameworkami.

4. **Bayesian inference**: emcee MCMC z likelihood od 5 eksperymentów (Planck, LHC, Hyper-K, BICEP, CASPEr). Bezpośrednie porównanie z danymi.

### 5.3. Gdzie Spin(10) ToE jest słabszy

1. **Rygor matematyczny**: Formuły są heurystyczne (np. f_NL^eq = N_gauge · φ_rms² · 0.1). CDT ma ścisłe twierdzenia o continuum limit.

2. **Continuum limit**: Brak wyprowadzenia z grafu do ciągłej czasoprzestrzeni (Spin(10) ToE „emergencję" zakłada, nie dowodzi).

3. **Lorentz invariance**: W Spin(10) ToE Lorentz signature "wyłania się" z czynnika η(△) — to heurystyczne, nie wyprowadzone. W LQG Lorentz invariance jest problematyczne (ale badane).

4. **Wiele FIT parametrów**: Audyt wyprowadzeń wykazał, że ~30% wejść formuł jest typu FIT (ręczne dopasowania). Inne frameworki starają się minimalizować takie parametry.

5. **Λ-problem**: Λ obliczona (0.23) vs obserwowana (0.69) — różnica ~3×. Nie rozwiązane.

### 5.4. Propozycje współpracy (dla przyszłych prac)

| Kierunek | Spin(10) ToE → CDT | Spin(10) ToE → SF/LQG | Spin(10) ToE → GFT | Spin(10) ToE → CS |
|---|---|---|---|---|
| **Wymiana technik** | Spectral dim. via lazy RW | Spin foamy na grafie Spin(10) | GFT condensate cosmology | Kauzalne grafy z porządkiem |
| **Wspólne testy** | Multi-experiment MCMC | LIV predictions | Emergent cosmology | Dimension estimate |
| **Możliwe synergie** | Użyć CDT do continuum limit | Dodać spin network structure | GFT action dla Spin(10) | Causal dynamics on CS |

---

## 6. Podsumowanie

Spin(10) ToE zajmuje unikalną niszę w Krajobrazie podejść do kwantowej grawitacji:

- **Najszersza integracja** materii (pełny Spin(10) GUT + SUSY + axion + inflation + baryogenesis)
- **Największa liczba testowalnych predykcji** (38 vs 1-5 w innych)
- **Pełna implementacja numeryczna** w Pythonie z MCMC + solvery ODE
- **Ale**: słabszy rygor matematyczny niż CDT/SF, brak continuum limit, wiele FIT parametrów

Żadne inne podejście nie oferuje tak kompleksowego modelu z konkretnymi predykcjami liczbowymi. Żadne też nie ma aż tylu obszarów wymagających dalszego wyprowadzenia.

---

## 7. Referencje

### Causal Dynamical Triangulations
- Ambjorn, J., Loll, R., "Non-perturbative Lorentzian quantum gravity, causality and topology change", Nucl. Phys. B 536 (1998) 407-434
- Ambjorn, J., Jurkiewicz, J., Loll, R., "Reconstructing the universe", Phys. Rev. D 72 (2005) 064014
- Loll, R., "Quantum Gravity from Causal Dynamical Triangulations: A Review", Class. Quant. Grav. 37 (2020) 015003

### Spin Foams / Loop Quantum Gravity
- Barrett, J.W., Crane, L., "Relativistic spin networks and quantum gravity", J. Math. Phys. 39 (1998) 3296-3302
- Rovelli, C., "Zakopane lectures on loop gravity", PoS QGPH (2011) 003
- Perez, A., "The spin foam approach to quantum gravity", Living Rev. Rel. 16 (2013) 3

### Group Field Theory
- Oriti, D., "Group field theory as the microscopic description of the quantum spacetime fluid: a review", (2007) arXiv:0710.3276
- Baratin, A., Oriti, D., "Group field theory with non-commutative metric variables", Phys. Rev. Lett. 107 (2011) 261302
- Oriti, D., "The universe as a process of unique events", (2014) arXiv:1403.1225

### Causal Sets
- Bombelli, L., Koul, R.K., Lee, J., Meyer, R., Sorkin, R.D., "On quantum gravity and the discrete structure of spacetime", Phys. Rev. D 34 (1987) 373-383
- Rideout, D.P., Sorkin, R.D., "Classical sequential growth dynamics for causal sets", Phys. Rev. D 61 (2000) 024002
- Henson, J., "The causal set approach to quantum gravity", (2006) arXiv:gr-qc/0601121
- Surya, S., "The causal set approach to quantum gravity", Living Rev. Rel. 22 (2019) 5

### Spin(10) ToE (ten projekt)
- Ślusarczyk, M., "Spin(10) Theory of Everything — SHZSpin10QuantumEngine v9.7", (2026)
- Dokumentacja: docs/RECENZJA-NAUKOWA.md, docs/DERIVATION-AUDIT.md

---

*Sekcja "Related work" dodana zgodnie z rekomendacją Priorytet 1, punkt 5 z recenzji.*
