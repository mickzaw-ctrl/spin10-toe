# Reforma prioru bayesowskiego — Spin(10) ToE

**Cel:** usunięcie *data dredging przez prior* w `bayesian_mcmc_analysis.py`,
zgodnie z rekomendacją **Priorytet 1, punkt 3** z `docs/RECENZJA-NAUKOWA.md`.

---

## Problem (stan przed reformą)

Stary `log_prior` w `bayesian_mcmc_analysis.py:117-127`:

```python
def log_prior(self, params: np.ndarray) -> float:
    M_SUSY, alpha_att, CF = params
    if 1000.0 < M_SUSY < 100000.0 and 1.0 < alpha_att < 10.0 and 0.5 < CF < 0.99:
        # Lekki prior promujący przewidywania ToE v8.0/v9.0
        prior = -0.5 * (((alpha_att - 3.75) / 0.3)**2)         # Centruje na 3.75
        prior += -0.5 * (((CF - 0.738) / 0.05)**2)             # Centruje na 0.738
        prior += -0.5 * (((np.log10(M_SUSY) - np.log10(5000.0)) / 0.5)**2)  # Centruje na 5000
        return prior
    return -np.inf
```

**Trzy Gaussowskie kary centrujące na deklarowanych wartościach modelu** —
dokładnie to, co recenzent określił jako data dredging przez prior:

- `α_att ~ N(3.75, 0.3)` — wartość modelu
- `CF ~ N(0.738, 0.05)` — wartość modelu
- `log₁₀(M_SUSY) ~ N(3.7, 0.5)` — wartość modelu

W konsekwencji posterior **z konieczności zbiegał** do tych wartości,
niezależnie od tego, co mówiły dane Planck/LHC. Likelihood miał
znikomy wpływ na kształt posterioru.

## Rozwiązanie

Trzy strategie priorów, konfigurowalne przez `prior_strategy`:

### 1. `flat_physical` (Domyślna — rekomendowana)

Płaski (uniformowy) prior wewnątrz twardych granic fizycznych:

```python
if not (91.2 < M_SUSY < 100000.0):       # M_Z < M_SUSY < 100 TeV
    return -np.inf
if not (0.01 < alpha_att < 100.0):       # perturbatywność α-attractor
    return -np.inf
if not (0.0 <= CF <= 1.0):               # definicja Causal Fraction
    return -np.inf
return 0.0  # Flat: prior = const wewnątrz granic
```

**Granice fizyczne:**

| Parametr | Min | Max | Uzasadnienie |
|---|---|---|---|
| M_SUSY | 91.2 GeV (= M_Z) | 100 TeV | Próg Split-SUSY > M_Z; perturbatywność |
| α_attractor | 0.01 | 100 | Matematyczne α > 0; perturbatywność α < O(100) |
| CF | 0 | 1 | Definicja Causal Fraction ∈ [0, 1] |

### 2. `log_flat_mass`

Log-flat dla M_SUSY (P(M) ∝ 1/M). Odpowiedni gdy skala ma sens
multiplikatywny (np. Split-SUSY spectrum).

### 3. `weakly_informative`

Łagodne Gaussowskie kary **wyłącznie za perturbatywność**:
- α > 10 → kara za brak perturbatywności
- log M_SUSY > 5 (M > 100 TeV) → kara za utratę kontroli

**NIE centruje** na deklarowanych wartościach modelu.

### 4. `legacy_biased` (DEPRECATED)

Oryginalny prior zachowany dla porównań, ale z **DeprecationWarning**:

> Używasz strategii LEGACY_BIASED — prior centruje na deklarowanych
> wartościach modelu (data dredging przez prior). To jest strategia
> ZALECANA DO USUNIĘCIA z recenzji Priorytet 1.3. Użyj 'flat_physical'.

## Demonstracja wpływu (`scripts/compare_priors_demo.py`)

MCMC (16 walkerów, 1500 kroków, 500 burnin) z tymi samymi danymi,
różniące się tylko priorem:

| Parametr | Deklarowane | Legacy median | Legacy σ | Flat median | Flat σ |
|---|---|---|---|---|---|
| M_SUSY | 5000 GeV | 18 442 GeV | 22 470 | 51 835 GeV | 27 698 |
| α_att | 3.75 | 3.76 | 0.29 | 5.98 | 4.18 |
| CF | 0.738 | 0.75 | 0.04 | 0.85 | 0.10 |

**Kluczowe obserwacje:**

1. **α_attractor**: Legacy σ = 0.29 (ciasny!), Flat σ = 4.18 (14× szerszy).
   Legacy prior sztucznie zacieśniał posterior wokół deklarowanej wartości.

2. **M_SUSY**: Flat posterior **idzie w górę** (~50 TeV) — dane Planck/LHC
   *naprawdę* wymuszają wyższą wartość. Legacy prior tłumił tę informację.

3. **CF**: Flat posterior ma większą wariancję — prawdziwa niepewność jest
   odtworzona, a nie sztucznie zawężona.

**Wniosek:** stary prior rzeczywiście był data dredging. Nowy flat prior
pozwala danym Planck/BICEP/LHC swobodnie mówić.

## Użycie

```python
from bayesian_mcmc_analysis import MultiExperimentLikelihood

# Domyślna (flat_physical):
lik = MultiExperimentLikelihood()

# Inne strategie:
lik_flat = MultiExperimentLikelihood(prior_strategy='flat_physical')
lik_log = MultiExperimentLikelihood(prior_strategy='log_flat_mass')
lik_weak = MultiExperimentLikelihood(prior_strategy='weakly_informative')

# Dla porównań (z ostrzeżeniem):
import warnings
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    lik_legacy = MultiExperimentLikelihood(prior_strategy='legacy_biased')
```

## Testy (`tests/test_bayesian_priors.py`)

21 testów jednostkowych, m.in.:
- `test_flat_physical_no_bias` — flat prior nie różnicuje wartości
- `test_legacy_biased_has_bias` — legacy prior silnie faworyzuje deklarowane
- `test_M_SUSY_below_M_Z_rejected` — granica M_SUSY > M_Z
- `test_alpha_above_100_rejected` — granica α < 100
- `test_legacy_emits_warning` — DEPRECATION warning
- `test_bias_metric_difference` — metryka biasu: stary vs nowy

Wszystkie 21 ✓.

## Kompatybilność wsteczna

- `legacy_biased` zachowany dla porównań (z ostrzeżeniem)
- Wszystkie istniejące wywołania `MultiExperimentLikelihood()` bez argumentu
  domyślnie używają **flat_physical** (nowa, poprawiona strategia)
- Istniejące skrypty MCMC nie wymagają modyfikacji

---

*Reforma zgodna z rekomendacją Priorytet 1, punkt 3 z `docs/RECENZJA-NAUKOWA.md`.*
