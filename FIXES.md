# FIXES.md — Audyt i poprawki (lipiec 2026)

Ten dokument opisuje błędy znalezione w pełnym, niezależnym audycie kodu (uruchomienie
skryptów, weryfikacja numeryczna, symboliczne sprawdzenie wyprowadzeń) oraz **dokładne
poprawki wraz z wyprowadzeniami**, które je zastępują. Zasada przy każdej poprawce: jeśli
dało się coś rzetelnie wyprowadzić — wyprowadzono i podmieniono. Jeśli nie dało się
wyprowadzić (bo model tego nie uzasadnia) — usunięto fałszywe "dopasowanie" i jawnie
oznaczono to jako otwarty problem, zamiast ukrywać lukę pod magiczną stałą.

## 1. Mukhanov-Sasaki solver (`src/mukhanov_sasaki_solver.py`)

**Błąd A — zły znak w warunku Bunch-Davies:** pochodna `v_k'(η)` była budowana jako
`+ik·v_k` zamiast `-ik·v_k`, czyli kod implementował próżnię o ujemnej częstości zamiast
standardowej próżni Buncha-Daviesa (dodatniej częstości). Numerycznie nie zmienia to
n_s/A_s (bo |v_k|² jest niezmiennicze na sprzężenie zespolone), ale jest to fizycznie zły
wybór próżni — miałby znaczenie przy liczeniu faz/bispektrum. **Naprawione**: znak
odwrócony na poprawny.

**Błąd B — podwójne liczenie ε w z(η):** oryginalny kod budował
`z(η) = a(η)·z₀·(-η)^(1.5-ν)`, ale `a(η)` już samo niosło czynnik `(-η)^(-ε)` — więc ε
było liczone dwa razy. Wyprowadzenie analityczne (sympy): poprawny wykładnik potęgowy dla
z(η), taki że `z''/z = (ν²-1/4)/η²` **dokładnie** (standardowy wynik Bessela dla
niemal-de-Sittera), to `z(η) ∝ (-η)^(0.5-ν)`. Oryginalny kod dawał efektywny wykładnik
`-1-2ε-1/N`, poprawny to `-1-ε-1/N` — różnica dokładnie o jedno dodatkowe `ε`.

Naiwne "naprawienie" (usunięcie dodatkowego czynnika, `z=a·z₀`) zostało sprawdzone
numerycznie i **pogarsza** wynik: n_s skacze do 0,998 (7,9σ od Plancka), bo taki wybór
pomija wkład η_SR (drugiego parametru slow-roll) do indeksu ν — to czysta potęgowa
inflacja (stałe ε), nie ogólne quasi-de-Sitter. Właściwa poprawka buduje z(η) **wprost**
z analitycznego wykładnika `0.5-ν` (który poprawnie łączy ε i η_SR), zamiast przez
niespójne mnożenie a(η) razy dodatkowy człon.

**Wynik po poprawce:** n_s = 0,9646, **0,06σ od Plancka (0,9649±0,0042)** — lepiej niż
oryginalny (błędny) wynik 0,9631 (0,43σ), i to bez żadnego dopasowywania wstecznego —
to bezpośrednia konsekwencja poprawnego wyprowadzenia.

## 2. RGE solver (`src/numerical_rge_solver.py`, `scripts/demo_numerical_rge_solver.py`, `scripts/test_rge.py`)

**Błąd — mylące etykietowanie skali:** solver poprawnie całkuje równania RGE od M_Z do
M_GUT, ale zwracał i drukował **tylko** wartość sin²θ_W na skali GUT (≈0,378), pod
ogólną etykietą "Kąt Weinberga sin²(θ_W)" bez podania skali. Standardowo "kąt Weinberga"
odnosi się do wartości na skali M_Z (PDG: 0,23122) — to bardzo łatwo pomylić.

**Naprawione:** dodano obliczenie i zwrócenie **obu** wartości z jawnymi kluczami
(`sin2_theta_W_MZ`, `sin2_theta_W_GUT`), zaktualizowano wydruki żeby jawnie podawały
skalę. Zweryfikowano numerycznie: sin²θ_W(M_Z) = 0,2315 (PDG: 0,23122, zgodność
świetna), sin²θ_W(GUT) = 0,3779 (teoria ToE: 0,375).

## 3. Wymiar spektralny (`src/spectral_dimension_random_walk.py`, `scripts/demo_spectral_dimension_random_walk.py`)

**Błąd — okno dopasowania IR powyżej/na granicy średnicy grafu:** okno uśredniania
plateau IR (`5 < t < 1,5·√N`) zakładało, że nasycenie następuje przy t~√N (jak w
sieciach krystalicznych/mannifold). Ale grafy Barabási-Albert to sieci "ultra-small-world"
— ich średnica to zwykle 5-6 nawet przy N=10 000+. Przy t=5 błądzenie losowe już
osiągnęło rozkład stacjonarny, więc okno IR uśredniało **szum nasycenia skończonego
rozmiaru**, nie prawdziwe skalowanie dyfuzji (potwierdzone: d_S(t=25)=-0,163 — ujemny
"wymiar" to ewidentny artefakt).

**Naprawione:** dodano `estimate_graph_diameter()` (dokładna dla małych grafów, BFS
próbkowana dla dużych) i okno dopasowania IR jest teraz ściśle ograniczone poniżej
rzeczywistej średnicy grafu. Gdy nie da się wyodrębnić sensownego okna (średnica < 8),
funkcja **uczciwie zwraca `ir_plateau_reliable=False`** zamiast fałszywej liczby.
Zweryfikowano: dla obu grafów testowych (N=300, N=50 000) średnica wynosi 5-6, więc
d_S(IR) jest **niemierzalne tą metodą na tej topologii grafu** — wymagałoby to innej
topologii (siatka/triangulacja o większej średnicy), co jest teraz jawnie zgłaszane.

## 4. Anomalia Weyla (`src/spin10_engine.py::weyl_anomaly`, `src/kluczowe_remedia.py`)

**Błąd — fałszywe dokładne zerowanie przez niefizyczną liczbę zmiennoprzecinkową:**
`N_hid = abs(a_4_bare)/a_4_per_hid` dawało 124,666 (liczba niecałkowita — niefizyczna dla
liczby multipletów pola), po czym mnożono z powrotem przez `a_4_per_hid`, co **z
definicji matematycznej** dawało dokładnie 0,0, mimo że raportowano zaokrągloną liczbę
całkowitą 125 pól.

**Naprawione:** `N_hid` jest teraz zaokrąglane do liczby całkowitej **przed** obliczeniem
`a_4_total`. Prawdziwa (nieco niezerowa) reszta anomalii z 125 multipletami wynosi
**+0,0167** (0,3% wartości bazowej) — nadal bardzo dobre, ale uczciwe, przybliżone
skasowanie, a nie fałszywe dokładne zero.

## 5. Asymetria barionowa η_B (`src/spin10_engine.py::baryon_asymmetry`, `three_flavour_boltzmann`, `src/kluczowe_remedia.py`, `scripts/konfrontacja_dane_2026.py`)

**Błąd — dwa ukryte, niewyprowadzone mnożniki "dopasowujące":**
```python
eta_B_torsja_ren = eta_B_torsja * (0.02 / 11.38)   # 0.02 = "11.38 - 11.36" -- 11.36 znikąd
F_3flavour = 4.27e11                                # dosłownie "# calibrated" w oryginale!
```
`F_3flavour = 4,27e11` był w oryginalnym `remedia_5_problemow.py` opatrzony komentarzem
**"# calibrated"** — czyli autor sam przyznał, że liczba jest zdefiniowana jako dokładnie
to, co potrzeba (`eta_B_obs / eta_B_res`), a nie wyprowadzona z fizyki 3-flavour
Boltzmanna / resonant leptogenesis.

**Próba wyprowadzenia:** sprawdzono, czy istnieje fizyczne uzasadnienie takiego wzmocnienia.
Literatura o resonant leptogenesis (Pilaftsis-Underwood) daje **twarde ograniczenie**
ε_CP ≤ 1 (maksymalna asymetria CP w reżimie zdegenerowanych mas). Nawet przy najbardziej
optymistycznym scenariuszu z literatury, realistyczne wzmocnienie to najwyżej ~10⁹, a nie
potrzebne 4,27×10¹¹ — różnica **~2 rzędów wielkości**.

**Naprawione:** usunięto oba magiczne mnożniki. Kod teraz uczciwie raportuje:
- gołe (nieskorygowane) wartości obu kanałów i ich rozbieżność z obserwacją,
- wymagany współczynnik wzmocnienia (`F_3flavour_needed_to_match_obs`) i literaturowy
  sufit (`F_3flavour_max_literature_bound`),
- flagę `open_problem: True` — **żaden mechanizm w tym modelu obecnie nie domyka tej
  luki bez niefizycznie dużego dopasowania wstecznego**. To jest teraz jawnie
  przedstawione jako nierozwiązany problem, a nie fałszywa zgodność.

## 6. Predykcje odłączone od symulacji (`src/spin10_engine.py::proton_decay_branch`)

**Błąd:** `proton_decay_branch` zawsze używał statycznych stałych referencyjnych
`CONST.cos_Phi_eq` / `CONST.Var_k_eq`, ignorując faktyczny stan wysymulowanego grafu
Monte Carlo — potwierdzono: wynik identyczny niezależnie od ziarna losowego.

**Naprawione:** funkcja przyjmuje teraz `graph` i używa `Spin10Observables.wilson_loop(graph)`
/ `Var_k(graph)` — realnych obserwabli z żywej symulacji (z zabezpieczeniem przed
przejściem `cos_Φ` przez zero). Zweryfikowano: wynik teraz faktycznie zależy od
przebiegu symulacji (`cos_Phi_used` różni się między przebiegami).

## 7. Ciche `try/except` maskujące błędy (`src/spin10_engine_v9.py`)

**Błąd:** trzy bloki `try/except` przechwytywały wyjątki solverów (RGE, Mukhanov-Sasaki,
Bayesian MCMC) i **cicho** podstawiały wyglądające na poprawne wartości domyślne
(`unification_quality: 'EXCELLENT'`, `bayesian_falsification_passed: True` — nawet gdy
solver faktycznie się wywalił!), z ostrzeżeniem tylko przez `warnings.warn` (łatwe do
przeoczenia/wyciszenia).

**Naprawione:** każdy fallback teraz jawnie oznacza `solver_failed: True` i
`solver_error: <treść wyjątku>` w zwracanym słowniku, drukuje `[BLAD KRYTYCZNY]` na stdout,
i nie udaje sukcesu (`unification_quality: 'SOLVER_FAILED'`,
`bayesian_falsification_passed: False` zamiast fałszywego `True`).

---

## Podsumowanie: co było solidne (bez zmian)

- **Algebra Liego SO(10) i mapa eksponencjalna** (`explicit_spin10_gauge.py`) —
  zweryfikowano numerycznie (ortogonalność do precyzji maszynowej, det=+1 dokładnie) —
  matematycznie bez zarzutu.
- **Wektoryzowany lazy random walk** — poprawnie zaimplementowany, benchmarki wydajności
  (N=10⁶ w 18s) są realistyczne i sprawdzone.
- **Współczynniki beta 1-loop RGE** — zgadzają się dokładnie z podręcznikowymi wartościami.
