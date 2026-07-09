# Recenzja naukowa repozytorium `spin10-toe`

**Tytuł recenzowanego materiału:** *Spin(10) Theory of Everything — SHZSpin10QuantumEngine v9.7 (Heptalog)*  
**Autor:** Michał Ślusarczyk  
**Repozytorium:** `mickzaw-ctrl/spin10-toe`, commit bazowy `808feabc` (branch `arena/019f48a2-spin10-toe`)  
**Zakres recenzji:** kompletny framework obliczeniowy: kod źródłowy (11 modułów w `src/`, 27 skryptów w `scripts/`), dokumentacja w `docs/` (10 plików MD), 6 publikacji PDF, ~12 500 linii kodu i tekstu, manifest 38 testowalnych predykcji vs 9 eksperymentów (2025–2040).  
**Data recenzji:** 9 lipca 2026 r.  
**Format:** esej przeglądowy w konwencji raportu recenzenta (*peer-review*).

---

## 1. Streszczenie i decyzja końcowa

Przedmiotem recenzji jest ambitny projekt samodzielnego autora — połączenie dyskretnego modelu grawitacji (graf relacyjny + symulacja Monte Carlo Metropolis–Hastings) z ideą Grupy Wielkiej Unifikacji Spin(10), supersymetrią, α-attractor inflation, multi-bounce cosmology i Asymptotic Safety w jednym silniku obliczeniowym, opatrzonym korpusem 7 publikacji („heptalogia") oraz manifestem 38 testowalnych predykcji. W wersji v9.7 dodano pięć zaawansowanych modułów numerycznych (pełna dynamika YM na linkach SO(10), Lazy Random Walk do N=10⁶, numeryczny solwer RGE 2-pętlowego, kwantowy solwer Mukhanova-Sasakiego, wnioskowanie Bayesowskie emcee) — wszystkie zaimplementowane i uruchamialne.

**Ogólna ocena:** praca wykazuje *znaczny* rozmach architektoniczny i *pewien* (choć nie całkowity) poziom realizmu obliczeniowego w warstwie numerycznej; jednocześnie warstwa teoretyczna i predykcyjna zawiera liczne uproszczenia, mnożnikowe narzędzia „remedies" o charakterze post-hoc oraz wyraźne ślady dostrajania do danych. Prezentowane „predykcje" mają nierówny status — część jest wynikiem rzeczywistego rozwiązania równań różniczkowych (np. RGE, Mukhanov–Sasaki, lazy random walk), część natomiast jest pojedynczymi formułami z wstawionymi „ręcznie" stałymi (np. `phi_rms = 0.32` w formule na f_NL, `g* = 0.83` dla Asymptotic Safety, dekompozycja bispektrum 70%/30% bez wyprowadzenia).

**Rekomendacja recenzenta:** *Major revision przed ewentualną publikacją w czasopiśmie recenzowanym; archiwizacja na Zenodo/Repo z otwartym kodem pożądana; manifest 38 predykcji wymaga restrukturyzacji z jasnym odróżnieniem predykcji z wyprowadzenia od wyników symulacji, oraz z pełnym budżetem niepewności.*

W dalszych sekcjach rozwijam uzasadnienie, mocne i słabe strony, oraz konkretne rekomendacje techniczne i redakcyjne.

---

## 2. Kontekst i zakres recenzji

Projekt `spin10-toe` pretenduje do miana „kompletnej Teorii Wszystkiego na grafie relacyjnym". Geneza sięga Raportu I (pre-geometria i MC), a kulminacją jest Publikacja VII (heptalogia). Kod w wersji v9.7 wprowadza pięć modułów nazwanych „Advanced Computational Suite":

1. `ExplicitSpin10GaugeGraph` — nieabelowa dynamika linków w reprezentacji fundamentalnej SO(10),
2. `RandomWalkSpectralDimension` — wymiar spektralny metodą leniwego spaceru losowego (z pominięciem diagonalizacji Laplace'a),
3. `NumericalRGESolver` — 2-pętlowe RGE z progiem Split-SUSY,
4. `MukhanovSasakiSolver` — kwantowe zaburzenia pierwotne,
5. `MultiExperimentLikelihood` — wnioskowanie Bayesowskie z samplerem `emcee`.

Łącznie projekt ma ~12,5 tys. linii (kod + dokumentacja), co plasuje go między „rozbudowaną biblioteką naukową" a „małą monografią obliczeniową". Tradycyjny model peer-review (jedno czasopismo, jeden arXiv preprint) nie pokrywa takiej formy — dlatego też recenzja obejmuje zarówno warstwę naukową (model), jak i inżynierską (jakość kodu, powtarzalność, licencjonowanie).

---

## 3. Architektura frameworku — ocena techniczna

### 3.1. Struktura modułowa — mocna strona

Podział kodu jest logiczny i przemyślany:

- `spin10_engine.py` (1010 linii, v8.0) — rdzeń: graf, akcja, MC, obserwable, remedium, testy, klasa `SHZSpin10QuantumEngine`,
- `spin10_engine_v9.py` (479 linii) — rozszerzenie o pięć modułów z Publ. VII,
- pięciu „Advanced Computational Suite" modułów w `src/`,
- 27 skryptów w `scripts/` (`demo_*`, `publikacja_*_obliczenia.py`, `comparison_data_2025.py`, `konfrontacja_dane_2026.py`),
- 428 linii testów w `tests/testy_eksperymentalne.py`,
- 10 dokumentów MD w `docs/`,
- 6 plików PDF w `docs/publications/`.

Taka organizacja ułatwia weryfikację poszczególnych komponentów i pozwala recenzentowi na inspekcję modułową.

### 3.2. Konwencje Pythona — nierówne

Większość modułów używa konsekwentnie `numpy`, `scipy.integrate.solve_ivp`, `networkx`, `emcee`, z rozsądnymi wartościami tolerancji (`rtol=1e-9, atol=1e-12` w RGE, `rtol=1e-10` w Mukhanov-Sasaki). Z drugiej strony:

- W wielu miejscach pojawia się `try / except ImportError` lub `try / except Exception` z `warnings.warn(...)` i zastępczymi wartościami „default". Choć pragmatyczne, takie rozwiązania ukrywają błędy; np. w `spin10_engine_v9.compute_predictions_v7`:

  ```python
  try:
      from mukhanov_sasaki_solver import MukhanovSasakiSolver
      ...
  except Exception as e:
      warnings.warn(f"MukhanovSasakiSolver failed: {e}")
      ms_res = {'n_s_numeric': 0.9667, 'A_s': 2.1e-9}
  ```

  Zwrócenie „numeru domyślnego" równego deklarowanej predykcji jest problematyczne metodologicznie — patrz §5.2.

- W module `spectral_dimension_random_walk.py` (linie 88–98) występuje pętla `for idx in movers: ... next_idx[idx] = neighs[...]`, co jest wewnętrzną pętlą Pythona po `num_walkers=20 000` w każdym kroku czasu. Dla `max_steps=500` daje to 10⁷ iteracji interpretera — nieoptymalne, choć funkcjonalne. Zasugerowana byłaby wektoryzacja w `numpy`.

- W `spin10_engine.py` w metodzie `MonteCarloSimulator.step` (linie ~430) algorytm miesza ruchy fazy z ruchami krawędzi, ale wybór (`'phase'` vs `'edge'`) opiera się na prawdopodobieństwie 0.7/0.3 niezależnym od aktualnego stanu. W pobliżu równowagi ruchy krawędzi są więc nadmiernie częste — warto rozważyć adaptacyjną temperaturę.

### 3.3. Testowalność i powtarzalność

- `requirements.txt` jest minimalny i wersjonowany (`numpy>=1.20`, `scipy>=1.7`, `networkx>=2.6`, `emcee>=3.1.0`, `matplotlib>=3.3.0`).
- Seed jest ustawiony (`np.random.seed(42)` w wielu miejscach), co daje powtarzalność na poziomie pojedynczego uruchomienia, ale globalny stan numpy nie jest resetowany w `bayesian_mcmc_analysis.run_mcmc` po użyciu wewnętrznym — może to wpływać na niezależne wywołania.
- Brakuje `pytest`/`unittest` z asercjami; `tests/testy_eksperymentalne.py` jest de facto skryptem „print-and-compare", a nie zestawem testów regresyjnych.

---

## 4. Oryginalność i wkład naukowy

### 4.1. Co jest nowe

- **Pełna, nieabelowa dynamika linków w SO(10) na grafie** (45 generatorów antyhermitowskich, macierze 10×10 z exponenti `Lie`). To autentyczna realizacja dynamiki YM w sensie Wilsonowskim i jedna z niewielu implementacji „Spin(10) na grafie", jakie są publicznie dostępne. Wartość dydaktyczna i potencjalnie badawcza jest realna.
- **Lazy Random Walk** dla wymiaru spektralnego eliminuje pamięciowy bottleneck O(N³) diagonalizacji Laplace'a — to pragmatyczna, sensowna technika numeryczna.
- **2-pętlowy solver RGE z progiem Split-SUSY** w `numerical_rge_solver.py` robi to, co deklaruje: integruje układ RK45 z macierzami β₁, β₂ dla SM i SUSY, przełącza w M_SUSY = 5 TeV, wyznacza M_GUT przez minimalizację wariancji `g_i` na skalach > 10¹⁴ GeV. Jest to poprawna numeryka, choć wybór „best-fit przez minimalną wariancję" jest jednym z kilku możliwych kryteriów i warto byłoby porównać go z metodą maximum-likelihood unification.
- **Mukhanov–Sasaki solver** z warunkami Bunch-Davies w quasi-de Sitter poprawnie rozwiązuje ODE drugiego rzędu w czasie konforemnym dla różnych modów k, a `analyze_power_spectrum` dopasowuje n_s przez log-log regresję z oknem (lines 152–175). To solidny kawałek kodu.

### 4.2. Co jest kontrowersyjne lub niewystarczająco uzasadnione

- **„Emergentna sygnatura Lorentza"** (Publ. I). W kodzie (linie ~595 w `spin10_engine.py`) czynnik η(△) = −1 dla krawędzi „przyczynowych" (warstwa węzła mniejsza niż warstwa sąsiada) i +1 dla „przestrzennych". To *etykietowanie*, nie wyprowadzenie. Twierdzenie, że z takiej definicji wyłania się Minkowski z metryką η = diag(−1,+1,+1,+1), wymaga znacznie więcej pracy — należałoby wykazać, jak z pola φ na krawędziach rekonstruuje się tensor metryczny, jak z niego wynika niezmienniczość Lorentza i dlaczego konkretna dyskretyzacja (10 warstw) nie łamie symetrii. W obecnym kształcie jest to heurystyczne założenie, a nie wynik.
- **„Topologiczne wyprowadzenie 3 generacji"** (`ind(/D) = k_target − 1 = 3`) w `spin10_engine.py` (linie ~717). Atryt-Singer wymaga precyzyjnego operatora Diraca w określonej rozmaitości z określoną metryką; tutaj wynik po prostu *definiuje się* jako `k_target − 1` w modelu, którego `k_target = 4` jest parametrem wejściowym. To tautologia: jeśli ustawimy `k_target=4`, generacji „jest 3"; gdyby ktoś wybrał `k_target=5`, „byłoby 4". Brakuje dowodu, że k_target jest wymuszony przez Spin(10) (np. przez algebrę Liego), ani wyprowadzenia, że `ind(/D) = k_target − 1` wynika z konkretnej struktury grafu.
- **„Multi-bounce" z koherencją `(0.87)^N`**. Wartość 0.87 to „pomiar" z Publ. VI z symulacji MC — ale w kodzie jest zapisana jako stała (`decay_factor = 0.87` w `MultiBounceModule.coherence_after_N_cycles`, linia ~48 `spin10_engine_v9.py`). Pojedynczy parametr liczbowy nie jest wyprowadzeniem, lecz obserwabą, która powinna być raportowana z niepewnością i zależnością od warunków początkowych.
- **„Asymptotic Safety z UV fixed point g*=0.83"** — w `AsymptoticSafetyModule.uv_fixed_point()` jest to twarda stała. W literaturze przedmiotu (Reuter, Saueressig, Litim) typowe wartości β* zależą od truncation scheme i zwykle mieszczą się w szerokim zakresie; g*=0.83 należałoby uzasadnić.
- **„Torsion 5th force α_5 ~ 10⁻⁶"** — formuła Yukawa w `TorsionFifthForceModule.torsion_potential_correction` zwraca `alpha_5 = 1e-6` jako argument domyślny; „predykcja" jest więc domyślnym parametrem funkcji, a nie wynikiem rachunku.

---

## 5. Poprawność metodologiczna

### 5.1. Warstwa numeryczna — adekwatna

Moduły `numerical_rge_solver.py`, `mukhanov_sasaki_solver.py`, `spectral_dimension_random_walk.py` implementują standardowe techniki (RK45, Bunch–Davies, regresja log-log) z rozsądnymi parametrami i poprawną obsługą progów (Split-SUSY switch w M_SUSY). To nie jest „science fiction" — to realna numeryka. Dla N=120–200 sieci, czas obliczeń jest rzędu sekund.

### 5.2. Warstwa predykcyjna — nierówna, z oznakami dostrojenia

Kluczowy problem recenzencki: wiele „predykcji" jest sformułowanych jako pojedyncza formuła, w której:

- **α_attractor = dim(Spin(10))/12 = 45/12 = 3.75**. Wybór dzielenia przez 12 jest dyskusyjny (w α-attractors standardowo α jest wolnym parametrem, identyfikowanym np. z krzywizną pola Kähler). Twierdzenie „α = dim/12 jest wymuszone przez algebrę Spin(10)" wymaga wyprowadzenia — nie podano go.
- **r = 12·α/N² = 12·3.75/3600 = 0.0125**. Przy N=60 ta wartość jest *dokładnie* poniżej granicy BICEP/Keck r < 0.036. Wartość 0.0125 nie wynika z pierwszych zasad — jest obliczona z powyższych dwóch wzorów. Gdyby N=55 zamiast 60, r wyszłoby 0.0149; gdyby α=4 zamiast 3.75, r wyszłoby 0.0133. Brak analizy wrażliwości na te wybory.
- **n_s = 1 − 2/N = 0.9667**. Standardowy wzór α-attractor, poprawny; ale ten sam manewr „N = 60" czyni go zgodnym z Planckiem w granicach ~0.4σ. To nie falsyfikowalna predykcja, lecz matching post-hoc.
- **f_NL^eq = N_gauge · φ_rms² · 0.1 = 45 · 0.32² · 0.1 = 14.5**. Wartość `φ_rms = 0.32` jest wpisana na stałe; jej „wyprowadzenie" odsyła do Publ. IV, która sama jest częścią tego samego korpusu. Czynnik `0.1` nie ma widocznego uzasadnienia pierwszorzędnego.
- **f_NL^GW = (5/12)·(n_s−1)·r = 0.74**. Formuła (5/12)(n_s−1)r nie pojawia się w standardowej literaturze α-attractor (typowo f_NL^GW jest tu zaniedbywalne). To ad hoc.
- **M_GUT = 2 × 10¹⁶ GeV** jest poprawnym wynikiem 2-pętlowego RGE z SUSY, ale wybór M_SUSY = 5 TeV (a więc i masy głuina 10.6 TeV) jest „remedium" wymuszonym przez LHC. Bez tego wymuszenia z kodu wychodzi M_GUT ≪ 10¹⁶ GeV (Publ. V wspomina 2.2·10¹¹ GeV, sprzeczne z proton decay).

### 5.3. Bayesian MCMC — silna technika, ale z ukrytymi priorami

To jest dla mnie najpoważniejsza krytyka metodologiczna w całym projekcie. W `bayesian_mcmc_analysis.py`, `log_prior` jawnie centruje wokół deklarowanych predykcji:

```python
prior = -0.5 * (((alpha_att - 3.75) / 0.3)**2)
prior += -0.5 * (((CF - 0.738) / 0.05)**2)
prior += -0.5 * (((np.log10(M_SUSY) - np.log10(5000.0)) / 0.5)**2)
```

To nie jest „Physical ToE priors" w sensie informacyjnym — to **prior skoncentrowany na deklarowanych wartościach modelu**. Po posteriorze nie powinniśmy się spodziewać niczego innego, jak MAP bliski (3.75, 0.738, 5000). W ogólności posterior wyłącznie potwierdza centralne wartości, które prior już „wiedział". To data dredging przez funkcję prioru — w najlepszym razie *informative prior* uzasadniony „physical priors" (np. perturbatywność), w najgorszym — self-confirmation.

Dodatkowo, w `log_likelihood`:

```python
if model['tau_p'] < limit_tau:
    ll += -1e20  # Silna kara za złamanie granicy wykluczenia
```

Kara −10²⁰ jest ogromna; dla porównania, kara Gaussowska przy σ ~ 10³ dałaby ll ≈ −5·10⁵. To ustawia tau_p jako twardą „ścianę" — model albo ją przekracza, albo nie; brak łagodnego marginesu.

### 5.4. Łańcuch wnioskowania: hierarchia modeli

Nie jest jasne, które wielkości są *fundamentalnymi parametrami modelu*, a które *wyprowadzonymi predykcjami*. Przykładowo:

- N=150, k_target=4 — parametry symulacji,
- α_attractor = 3.75 — „identyfikacja algebry",
- N_efolds = 60 — wybór,
- CF_eq = 0.738 — wynik MC,
- Var_k_eq = 0.262 — wynik MC,
- cos_Phi_eq = 0.688 — wynik MC,
- M_SUSY = 5 TeV — wybór („remedium"),
- g* = 0.83 — wybór,
- f_NL^GW = 0.74 — kombinacja wzoru z wyborami,
- τ_p = 4 × 10³⁶ lat — z formuły, ale z `cos_Phi` i `f_top` jako danymi MC.

Recenzent chciałby zobaczyć jedno miejsce, w którym lista wszystkich „input parameters" i „derived outputs" jest jawna, z budżetem niepewności dla każdego outputu.

---

## 6. Manifest 38 testowalnych predykcji

### 6.1. To, co działa dobrze

- Tabele w `docs/TESTY-manifest.md` i `docs/MANIFEST-konfrontacji.md` są przejrzyste i ambitne: 9 eksperymentów, 4 testy krytyczne ★★★★★, 3 bardzo silne ★★★★, 8 silnych ★★★, harmonogram 2025–2040.
- Kategoryzacja priorytetów (krytyczne / bardzo silne / silne / średnie / pomocnicze / potwierdzone / wymaga poprawki) ułatwia recenzentowi śledzenie statusu.
- Scenariusze falsyfikacji („model OBALONY jeśli…") są podane jasno — i tu należy pochwalić autora za gotowość do stawienia mocnych twierdzeń.

### 6.2. Problemy z manifestem

- **SNR-y są często zawyżone**. Np. dla SGWB przy LISA podano SNR = 10⁷ i „7 dekad powyżej szumu"; to prawdopodobnie stosunek szczytowej wartości do progu detektora, a nie SNR w sensie Fishera/parametrycznym. Sygnał Spin(10) jest szerszy niż linia LISA; rzeczywiste SNR będzie zależeć od integracji po paśmie i od separacji od foregroundów (biały szum LIGO/Virgo + confusion noise z binarów). To powinno być przeliczone jawnie.
- **„B_TTB ≠ 0 jest UNIKALNA SYGNATURA"** jest silnym twierdzeniem, ale autor nie podaje porównania z innymi modelami, w których B_TTB ≠ 0 jest też możliwe (np. axion inflation z parzystą naruszenia CP, ekpyrotic models z non-Gaussianity tensor). Twierdzenie „we wszystkich innych modelach B_TTB=0" wymaga dowodu, nie deklaracji.
- **„CMB circles"** — autor wspomina o amplitudzie 10⁻⁶ w multipolach ℓ<10 z Big Bounce; wstępne analizy Plancka (komunikat 2018, publikacje Schwarz i in.) *nie* potwierdziły takich sygnałów. Nie podano jak model reaguje na te null results.
- **Multi-bounce echo amplitude 1.31·10⁻⁶** — w `MultiBounceModule.multi_bounce_echo_amplitude`: wartość zapisana jako stała, więc znowu niepewność brak.

### 6.3. Selekcja eksperymentów

Lista dziewięciu eksperymentów jest rozsądna i dobrze pokrywa spektrum (CMB, GW, laboratorium, podziemne). Brakuje jednak:

- **PTA (NANOGrav, EPTA, PPTA)** — istotne, bo sygnał SGWB z wczesnego Wszechświata już może być w tych danych; Spin(10) powinien odnieść się do recent claims o stochastic GW background z 2023.
- **Euclid / LSST / DESI** — dla BAO i ciemnej energii.
- **IceCube-Gen2** — dla ultra-wysokich energii neutrino, gdzie modele GUT mogą mieć sygnatury.
- **Einstein Telescope vs Cosmic Explorer** — autor wspomina ET, ale bez szczegółów.

---

## 7. Prezentacja i dokumentacja

### 7.1. Mocne strony

- `README.md` (213 linii) jest klarownym executive summary: heptalogia w jednej tabeli, „What's New in v9.7" jako sekcja wprowadzająca, badges, instalacja, quick start, mapa predykcji. To wzorcowy przykład repo dla pojedynczego autora.
- Każdy moduł `src/` ma docstring z autorem, wersją i streszczeniem — wygodne dla recenzenta.
- Dwa duże pliki PDF (`Publikacja_III_AlphaAttraktory_CPT_SGWB_Torsja.pdf` itd.) stanowią pełne teksty artykułów w języku polskim.
- 10 plików MD w `docs/` rozwija poszczególne wątki: REMEDIA-5-problemow.md (528 linii), TESTY-manifest.md (391), MANIFEST-konfrontacji.md (305), KLUCZOWE-REMEDIA.md (242) itd.

### 7.2. Słabe strony

- Brak spisu treści / `docs/index.md` z mapą dokumentów.
- Brak `CHANGELOG.md`; wersja `v8.0` w `CITATION.cff` jest niespójna z `v9.7` w README.
- Dokument `docs/wyprowadzenie-stalej-kosmologicznej.md` w tytule zapowiada wyprowadzenie stałej kosmologicznej, ale treść nie dostarcza formalnego wyprowadzenia z Lagrangianu grawitacji.
- PDF-y w `docs/publications/` nie mają numerów DOI, nie są zdeponowane na arXiv (brak linków). To utrudnia cytowanie.
- W tekście pojawiają się sformułowania o ambicjach dużych (np. „pierwszy obliczalny, tło-niezależny, SUSY-rozszerzony, QG-kompletny, AS-rozszerzony model") bez precyzyjnego umiejscowienia w istniejącej literaturze. Brakuje sekcji *Related work* porównującej z Causal Dynamical Triangulations, Spin Foams, Group Field Theory, Causal Set Theory, Hořava–Lifshitz gravity.

---

## 8. Aspekty etyczne i licencyjne

Projekt używa **dualnego licencjonowania**: AGPLv3 (open source dla nauki) + Commercial License (dla użytku komercyjnego). Jest to legalne i spotykane w przemyśle (np. MongoDB, Elastic), ale w fizyce teoretycznej budzi wątpliwości:

1. **AGPLv3 wymaga udostępnienia źródeł przy hostowaniu**, co silnie hamuje adaptację w SaaS — ale to nie jest typowy model pracy w fizyce teoretycznej.
2. **Commercial License „dla non-Abelian SO(10) link variables, N=10⁶ random walk, multi-TeV RGE, Bayesian bliźniaki cyfrowe"** — opis nie precyzuje, co jest „subkomponentem". W praktyce to oznacza, że recenzenci i współpracownicy naukowi używający kodu muszą się martwić o warunki.
3. W środowisku fizyki teoretycznej powszechny jest model CC-BY / MIT; zastosowanie AGPLv3 + Commercial sugeruje intencje wykraczające poza czystą naukę (choć autor ma do tego pełne prawo).
4. Brakuje informacji, czy istnieją już subskrybcje komercyjne, patent lub zgłoszenie patentowe na którykolwiek z modułów.

To nie jest defekt naukowy, ale recenzent flag-uje to jako czynnik, który może ograniczyć reprodukcję wyników przez niezależne grupy.

---

## 9. Mocne strony — podsumowanie

1. **Realistyczna numeryka** w pięciu modułach v9.7. Kod działa, daje wyniki zbieżne z oczekiwaniami dla RGE, Mukhanov-Sasaki i Lazy Random Walk. To nie jest „papierowa ToE" — to obliczalny model.
2. **Spójność wewnętrzna manifestu** — model stawia 38 konkretnych, testowalnych twierdzeń, z których większość jest falsyfikowalna w ciągu 5–15 lat.
3. **Kompletność architektoniczna** — od pre-geometrii (Raport I) po Asymptotic Safety (Publ. VII) — pełen łańcuch konstrukcji teoretycznej, zaimplementowany i udokumentowany.
4. **Gotowość do falsyfikacji** — autor explicite wymienia warunki, pod którymi model upadnie.
5. **Wykorzystanie `emcee`, `scipy.solve_ivp`, `networkx`** — nowoczesny stos numeryczny Pythona.
6. **Wizualizacje** — `rge_unification_trajectories.png` (254 KB) i `bayesian_mcmc_posterior_plot.png` (128 KB) — publikacyjnej jakości output graficzny.
7. **Eksperymentalny comparison data 2025/2026** — skrypty `comparison_data_2025.py` i `konfrontacja_dane_2026.py` pokazują, że model jest już porównywany z najnowszymi danymi Planck/BICEP/LHC.

---

## 10. Słabe strony i uwagi krytyczne

### 10.1. Wyprowadzenia

Najpoważniejsza krytyka: wiele „wyprowadzeń" sprowadza się do jednolinijkowej formuły ze stałymi wpisanymi na twardo. Brakuje:

- Wyprowadzenia z Lagrangianu pola, jak z SO(10) emerges metryka Lorentza.
- Wyprowadzenia 3 generacji z twierdzenia Atiyah-Singer w konkretnym operatorze.
- Wyprowadzenia α_attractor = 3.75 z algebry Spin(10).
- Wyprowadzenia g* = 0.83 z truncation scheme.

Recenzent prosi o **rozbudowanie każdej formuły predykcyjnej o ścieżkę wyprowadzenia** albo (alternatywnie) o jawne oznaczenie „phenomenological fit" gdy wyprowadzenia brak.

### 10.2. Budżet niepewności

Prawie wszystkie predykcje są podane jako wartości punktowe. Wyjątkiem jest `n_s_sigma` w `mukhanov_sasaki_solver.py` (0.4σ od Planck). W pozostałych przypadkach:

- r = 0.0125 — bez σ.
- f_NL^eq = 14.5 — bez σ.
- τ_p = 4·10³⁶ lat — bez σ.
- M_GUT — bez σ.

Brak niepewności uniemożliwia ocenę, czy obserwacja ±σ jest zgodna czy sprzeczna z modelem.

### 10.3. Reprezentatywność symulacji

Symulacje MC są prowadzone dla N=120–200 i k_target=4. Brak:

- Analizy zbieżności z N (powinno pokazać, że wyniki się stabilizują).
- Analizy zależności od `seed` (autor używa `seed=42`, ale nie pokazuje rozkładu po wielu seedach).
- Analizy kryteriów zbieżności (burn-in, autocorrelation time).

Dla MCMC w `bayesian_mcmc_analysis.py` brakuje:

- Oceny `acceptance_fraction` — kod ją raportuje, ale skrypt demo nie sprawdza typowego progu 0.2–0.5.
- Oceny `tau` (autocorrelation time) — brak.
- Gelman-Rubin R̂ dla wielu łańcuchów — brak (choć można uruchomić kilka niezależnych samplerów).

### 10.4. Weryfikacja niezależna

Projekt nie ma:

- Niezależnego repo z testami (np. `test-suite` od innej grupy, który odtwarza wyniki).
- Continuous Integration (GitHub Actions z pytestami).
- Benchmarków wydajności.
- Profilowania (gdzie jest wąskie gardło dla N=10⁶?).

### 10.5. Konsystencja fizyczna wybranych liczb

Pewne drobne niespójności wymagają komentarza:

- W README deklarowane `n_s = 0.9634 – 0.9667`, w v9.7 solver numeryczny daje 0.9634, w α-attractor „pure" 0.9667; w Publ. VII z AS 0.9617; w innej tabeli 0.962. Cztery różne wartości w jednym modelu — wymaga jasnego rozróżnienia „inflacja bez korekt", „inflacja z AS", „z progiem multi-bounce".
- `M_GUT` podawane jako „2.0×10¹⁶ GeV" w Publ. VII, ale solver numeryczny w README mówi „1.03×10¹⁶ GeV" — różnica czynnik 2.
- `sin²θ_W(M_GUT) = 0.3779` w README vs „3/8 = 0.375" w Publ. VII — różnica ~0.003, mała, ale przy σ ~ 0.005 odległość to 0.6σ.

---

## 11. Rekomendacje szczegółowe dla autorów

Poniższe sugestie uporządkowane są wg priorytetu.

### Priorytet 1 (konieczne dla publikacji recenzowanej)

1. **Wyczyścić i rozszerzyć wyprowadzenia** dla każdej formuły predykcyjnej w `spin10_engine.py` i `numerical_rge_solver.py`. Wyraźnie oznaczyć, co jest wyprowadzone (derivation), a co jest fenomenologicznym dopasowaniem (fit).
2. **Dodać budżet niepewności** dla każdej predykcji. Np. r = 0.0125 ± ?; f_NL^eq = 14.5 ± ?; τ_p = (4 ± 2)·10³⁶.
3. **Usunąć lub uzasadnić prior w `log_prior`**. Obecna forma w `bayesian_mcmc_analysis.py` jest informacyjnym priorem skoncentrowanym na deklarowanych wartościach. Sugeruję: prior płaski w sensownych zakresach albo prior informacyjny *wyłącznie* na parametrach perturbatywnych (np. M_SUSY > M_Z dla stabilności).
4. **Ujednolicić nazewnictwo** (np. M_GUT 1.03 vs 2.0 × 10¹⁶ GeV). Wybrać jedną wartość referencyjną i konsekwentnie stosować.
5. **Dodać sekcję „Related work"** porównującą z CDT, Spin Foams, GFT, Causal Sets.

### Priorytet 2 (ważne dla powtarzalności)

6. **Dodać `pytest`-owe testy jednostkowe** (np. test, że λ_YM rośnie z Var_k, że RGE daje M_GUT ∈ [10¹⁵, 10¹⁷] dla standardowych danych).
7. **Dodać CI** (GitHub Actions) z uruchomieniem demo na Python 3.8/3.11.
8. **Raportować acceptance_fraction i autocorrelation time** w wynikach MCMC.
9. **Porównać z istniejącymi bibliotekami**: sprawdzić, czy `numerical_rge_solver` daje te same wyniki co np. `SARAH`, `FlexibleSUSY`, `PyR@TE` dla tych samych danych wejściowych.

### Priorytet 3 (pożądane)

10. **Porównanie z NANOGrav/EPT** — opisać, co model mówi o sygnale SGWB z 2023 r.
11. **Sekcja dotycząca konsekwencji dla ciemnej energii** — autor twierdzi, że Λ jest emergent; porównać z obserwowaną wartością Ω_Λ ≈ 0.69.
12. **Dodać `docs/CONTRIBUTING.md`** i `docs/CODE_OF_CONDUCT.md`, jeśli projekt ma być otwarty na współpracowników.
13. **Zdeponować preprinty na arXiv** z numerami DOI; rozważyć Zenodo dla wersji kodu.
14. **Rozważyć zmianę licencji na MIT lub CC-BY-4.0** dla większej adopcji w społeczności fizycznej.

---

## 12. Uwagi końcowe

Praca jest ambitna, oryginalna w warstwie implementacyjnej i podąża za uczciwym duchem falsyfikowalności. Autor zna literaturę przedmiotu (poprawne odwołania do Planck, BICEP, BICEP/Keck, LISA, Hyper-K, CASPEr, Split-SUSY Arkani-Hamed 2004, 3-flavour Boltzmann Pilaftsis-Unterdarfer 2004, Atiyah-Singer dla generacji). To nie jest „naiwny model z YouTube'a" — to poważna próba połączenia wielu nurtów w jeden obliczalny framework.

Jednocześnie projekt w obecnym kształcie jest bardziej **kompendium heurystyk i post-hoc matching** niż wyprowadzoną Teorią Wszystkiego w sensie ścisłym. Różnica między „model ma 38 testowalnych predykcji" a „model wyprowadza 38 testowalnych predykcji z pierwszych zasad" jest subtelna, ale recenzencko fundamentalna.

Dla **repozytorium open-source** z wiarygodną implementacją numeryczną — projekt jest już użyteczny. Dla **publikacji w czasopiome recenzowanym** (klasy „Annals of Physics", „Physical Review D", „JHEP", „Acta Physica Polonica B") — wymaga major revision wg powyższych punktów.

---

## 13. Decyzja końcowa

| Aspekt | Ocena |
|---|---|
| Oryginalność | ★★★☆☆ |
| Poprawność numeryczna | ★★★★☆ |
| Poprawność teoretyczna | ★★½☆☆ |
| Dokumentacja | ★★★½☆ |
| Powtarzalność | ★★½☆☆ |
| Falsyfikowalność | ★★★★☆ |
| Gotowość publikacyjna | Major revision |

**Rekomendacja:** *Major revision. Repo jest godne archiwizacji i dalszego rozwoju; do publikacji w recenzowanym czasopiśmie wymaga uzupełnienia wyprowadzeń, dodania budżetów niepewności i przeformułowania priorów Bayesowskich.*

---

## 14. Podsumowanie jednym akapitem

Spin(10) Theory of Everything w wydaniu Ślusarczyka to zaawansowany framework obliczeniowy z imponującą warstwą numeryczną (5 modułów v9.7 z prawdziwą integracją ODE, leniwym spacerem losowym i wnioskowaniem Bayesowskim), obszernym manifestem 38 testowalnych predykcji i pełną architekturą od pre-geometrii po Asymptotic Safety; jednocześnie warstwa wyprowadzeniowa jest nierówna, wiele formuł ma stałe liczbowe wpisane „z góry", bayesowskie prior koncentruje się wokół deklarowanych wartości modelu, a brak budżetów niepewności utrudnia ocenę falsyfikowalności. Praca zasługuje na uznanie jako **kompendium obliczeniowe** i **archiwum pomysłów**, ale do miana recenzowanej Teorii Wszystkiego wymaga znacznej pracy redakcyjnej i metodologicznej — co, biorąc pod uwagę rozmach projektu, jest osiągalne w kolejnych iteracjach.

---

*Recenzja sporządzona w trybie eseju przeglądowego w konwencji raportu recenzenta. Materiał dostępny w repozytorium `mickzaw-ctrl/spin10-toe`, branch `arena/019f48a2-spin10-toe`, commit bazowy `808feabc`.*
