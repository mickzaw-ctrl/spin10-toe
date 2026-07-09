"""
test_bayesian_priors.py
========================
Testy jednostkowe dla zreformowanego systemu priorów w MultiExperimentLikelihood.

Weryfikują:
  1. Trzy strategie priorów (flat_physical, log_flat_mass, weakly_informative)
  2. Twarde granice fizyczne (M_SUSY > M_Z, α < 100, CF ∈ [0,1])
  3. Brak centrowania na deklarowanych wartościach (BRAK data dredging)
  4. Porównanie legacy_biased vs flat_physical — pokazuje, że stary prior
     silnie faworyzował deklarowane wartości

Użycie:
    python -m pytest tests/test_bayesian_priors.py
    python tests/test_bayesian_priors.py
"""

import sys
import os
import unittest
import numpy as np
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from bayesian_mcmc_analysis import (
    MultiExperimentLikelihood, PriorStrategy, PRIOR_BOUNDS,
)


class TestPriorStrategies(unittest.TestCase):
    """Testy dla różnych strategii priorów."""
    
    def setUp(self):
        self.declared_params = np.array([5000.0, 3.75, 0.738])
        self.alternative_params = np.array([2000.0, 5.0, 0.85])
    
    def test_flat_physical_no_bias(self):
        """
        KLUCZOWY TEST: flat_physical prior NIE karze za odchylenie od
        deklarowanych wartości modelu. To jest sedno rekomendacji z recenzji.
        """
        lik = MultiExperimentLikelihood(prior_strategy="flat_physical")
        
        # Oba zestawy parametrów powinny mieć identyczny prior (= 0)
        lp_declared = lik.log_prior(self.declared_params)
        lp_alternative = lik.log_prior(self.alternative_params)
        
        self.assertEqual(lp_declared, 0.0,
                        "flat_physical prior powinien być 0 dla wszystkich dozwolonych wartości")
        self.assertEqual(lp_alternative, 0.0,
                        "flat_physical NIE powinien faworyzować deklarowanych wartości")
        self.assertEqual(lp_declared, lp_alternative,
                        "flat_physical: identyczny prior dla różnych wartości = BRAK BIASU")
    
    def test_legacy_biased_has_bias(self):
        """
        Test potwierdzający, że stary prior (LEGACY_BIASED) silnie faworyzował
        deklarowane wartości. Służy jako dokumentacja problemu.
        """
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")  # Ignoruj DeprecationWarning
            lik = MultiExperimentLikelihood(prior_strategy="legacy_biased")
        
        lp_declared = lik.log_prior(self.declared_params)
        lp_alternative = lik.log_prior(self.alternative_params)
        
        # Stary prior: declared ma prior ≈ 0, alternative ma prior ≈ -10
        self.assertAlmostEqual(lp_declared, 0.0, places=2)
        self.assertLess(lp_alternative, -5.0,
                       "Stary prior powinien silnie karać za odchylenie od deklarowanych wartości")
    
    def test_weakly_informative_perturbativity(self):
        """
        weakly_informative prior: penalizuje α > 10 i M_SUSY > 10 TeV
        (perturbatywność), ale NIE centruje na deklarowanych wartościach.
        """
        lik = MultiExperimentLikelihood(prior_strategy="weakly_informative")
        
        # W zakresie perturbatywnym: prior = 0
        self.assertEqual(lik.log_prior(np.array([5000.0, 5.0, 0.7])), 0.0)
        self.assertEqual(lik.log_prior(np.array([5000.0, 1.0, 0.7])), 0.0)
        
        # Poza zakresem α > 10: lekka kara
        lp_perturbative = lik.log_prior(np.array([5000.0, 15.0, 0.7]))
        self.assertLess(lp_perturbative, 0)
        self.assertGreater(lp_perturbative, -5)  # Ale nie za duża kara
    
    def test_log_flat_mass(self):
        """
        log_flat_mass: prior = -log(M_SUSY) (multiplicative).
        """
        lik = MultiExperimentLikelihood(prior_strategy="log_flat_mass")
        
        # Mniejsze M_SUSY ma MNIEJSZY prior (mniej prawdopodobne)
        # (bo prior = -log(M), więc Mniejsze M → MNIEJ ujemny → MNIEJ prawdopodobne?)
        # Wait: Mniejsze M → -log(M) większe → MNIEJ ujemne = wyższy prior
        # Ale log_flat_mass oznacza dP/dlog(M) = const → P(M) ∝ 1/M
        # Więc Mniejsze M ma MNIEJSZE P → MNIEJ ujemne log prior? No, -log(M) jest MNIEJ ujemne
        # dla Mniejszych M, co oznacza WYŻSZY prior... 
        # Actually: P(M) ∝ 1/M → log P = -log M, ale powinno być -log M + const
        # Tak więc -log(M) jest prawidłowe dla log-flat w M.
        # Mniejsze M → większe P → wyższe log_prior.
        
        lp_small = lik.log_prior(np.array([1000.0, 3.75, 0.738]))
        lp_large = lik.log_prior(np.array([10000.0, 3.75, 0.738]))
        
        self.assertGreater(lp_small, lp_large,
                          "log_flat: mniejsze M_SUSY ma wyższy prior (P ∝ 1/M)")


class TestPhysicalBounds(unittest.TestCase):
    """Testy twardych granic fizycznych."""
    
    def setUp(self):
        self.lik = MultiExperimentLikelihood(prior_strategy="flat_physical")
    
    def test_M_SUSY_below_M_Z_rejected(self):
        """M_SUSY < M_Z (91.2 GeV) → -inf"""
        params = np.array([50.0, 3.75, 0.738])  # < M_Z
        self.assertEqual(self.lik.log_prior(params), -np.inf)
    
    def test_M_SUSY_above_100_TeV_rejected(self):
        """M_SUSY > 100 TeV → -inf"""
        params = np.array([200000.0, 3.75, 0.738])  # > 100 TeV
        self.assertEqual(self.lik.log_prior(params), -np.inf)
    
    def test_alpha_below_zero_rejected(self):
        """α ≤ 0 → -inf"""
        params = np.array([5000.0, -1.0, 0.738])
        self.assertEqual(self.lik.log_prior(params), -np.inf)
    
    def test_alpha_above_100_rejected(self):
        """α ≥ 100 → -inf"""
        params = np.array([5000.0, 150.0, 0.738])
        self.assertEqual(self.lik.log_prior(params), -np.inf)
    
    def test_CF_below_zero_rejected(self):
        """CF < 0 → -inf"""
        params = np.array([5000.0, 3.75, -0.1])
        self.assertEqual(self.lik.log_prior(params), -np.inf)
    
    def test_CF_above_one_rejected(self):
        """CF > 1 → -inf"""
        params = np.array([5000.0, 3.75, 1.5])
        self.assertEqual(self.lik.log_prior(params), -np.inf)
    
    def test_CF_at_boundaries(self):
        """CF = 0 i CF = 1 są dozwolone (granice matematyczne)"""
        params_cf0 = np.array([5000.0, 3.75, 0.0])
        params_cf1 = np.array([5000.0, 3.75, 1.0])
        self.assertEqual(self.lik.log_prior(params_cf0), 0.0)
        self.assertEqual(self.lik.log_prior(params_cf1), 0.0)
    
    def test_M_SUSY_at_boundaries(self):
        """M_SUSY = M_Z i M_SUSY = 100 TeV są dozwolone"""
        # Tuż powyżej M_Z
        params_low = np.array([91.3, 3.75, 0.738])
        self.assertEqual(self.lik.log_prior(params_low), 0.0)
        # Tuż poniżej 100 TeV
        params_high = np.array([99999.0, 3.75, 0.738])
        self.assertEqual(self.lik.log_prior(params_high), 0.0)


class TestPriorIndependence(unittest.TestCase):
    """Test że prior nie jest tendencyjny."""
    
    def test_flat_prior_is_uniform(self):
        """
        Flat prior powinien zwracać tę samą wartość dla różnych parametrów
        wewnątrz zakresu. To jest test niezależności od wartości.
        """
        lik = MultiExperimentLikelihood(prior_strategy="flat_physical")
        
        # Losowe próbki w szerokim zakresie
        np.random.seed(42)
        samples = []
        for _ in range(100):
            M_SUSY = np.random.uniform(100, 50000)
            alpha = np.random.uniform(0.5, 50)
            CF = np.random.uniform(0.3, 0.99)
            samples.append(lik.log_prior(np.array([M_SUSY, alpha, CF])))
        
        # Wszystkie sample prior = 0 (flat)
        self.assertTrue(all(s == 0.0 for s in samples),
                       "Flat prior powinien być identyczny dla wszystkich dozwolonych wartości")
    
    def test_flat_prior_wide_range(self):
        """
        Flat prior powinien akceptować szeroki zakres wartości,
        włącznie z tymi daleko od deklarowanych wartości modelu.
        """
        lik = MultiExperimentLikelihood(prior_strategy="flat_physical")
        
        # Ekstremalne (ale dozwolone) wartości
        extreme_params = [
            np.array([100.0, 0.1, 0.5]),    # wszystko minimum
            np.array([50000.0, 50.0, 0.95]), # wszystko maksimum
            np.array([1000.0, 0.5, 0.6]),   # niskie ale > M_Z
        ]
        
        for p in extreme_params:
            with self.subTest(p=p):
                self.assertEqual(lik.log_prior(p), 0.0,
                                f"Flat prior powinien akceptować {p}")


class TestLegacyWarning(unittest.TestCase):
    """Testy ostrzeżenia dla legacy strategy."""
    
    def test_legacy_emits_warning(self):
        """LEGACY_BIASED powinien emitować DeprecationWarning"""
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            MultiExperimentLikelihood(prior_strategy="legacy_biased")
            
            # Znajdź DeprecationWarning
            dep_warnings = [warning for warning in w 
                          if issubclass(warning.category, DeprecationWarning)]
            self.assertGreater(len(dep_warnings), 0,
                              "LEGACY_BIASED powinien emitować DeprecationWarning")
            
            # Sprawdź treść ostrzeżenia
            warning_msg = str(dep_warnings[0].message)
            self.assertIn("data dredging", warning_msg.lower() or 
                         "data dredging" in warning_msg or 
                         "LEGACY" in warning_msg)
    
    def test_default_is_flat_physical(self):
        """Domyślna strategia to flat_physical"""
        lik = MultiExperimentLikelihood()
        self.assertEqual(lik.prior_strategy, PriorStrategy.FLAT_PHYSICAL)
    
    def test_invalid_strategy_raises(self):
        """Nieznana strategia powinna rzucić ValueError"""
        with self.assertRaises(ValueError):
            MultiExperimentLikelihood(prior_strategy="unknown_strategy")


class TestPriorBoundsConstants(unittest.TestCase):
    """Testy centralnych stałych granic."""
    
    def test_bounds_reasonable(self):
        """Granice powinny być sensowne fizycznie"""
        self.assertEqual(PRIOR_BOUNDS['M_SUSY_min_GeV'], 91.2)  # = M_Z
        self.assertEqual(PRIOR_BOUNDS['M_SUSY_max_GeV'], 100000.0)  # 100 TeV
        self.assertEqual(PRIOR_BOUNDS['alpha_max'], 100.0)  # perturbatywność
        self.assertEqual(PRIOR_BOUNDS['CF_min'], 0.0)
        self.assertEqual(PRIOR_BOUNDS['CF_max'], 1.0)


class TestPriorComparisonOldVsNew(unittest.TestCase):
    """
    Testy porównawcze: stary vs nowy prior.
    
    Ilustrują konkretnie, dlaczego stary prior był problematyczny.
    """
    
    def test_old_prior_favors_declared_values(self):
        """
        Stary prior (LEGACY_BIASED) silnie faworyzował wartości (5000, 3.75, 0.738).
        Test ten powinien FAIL z nowym priorem i PASS ze starym.
        """
        # Stary prior: kara -10+ za odchylenie od deklarowanych
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            lik_old = MultiExperimentLikelihood(prior_strategy="legacy_biased")
        
        declared = np.array([5000.0, 3.75, 0.738])
        alternative = np.array([2000.0, 5.0, 0.85])
        
        # Różnica priorów dla tych dwóch zestawów
        delta_old = lik_old.log_prior(declared) - lik_old.log_prior(alternative)
        
        self.assertGreater(delta_old, 5.0,
                          "Stary prior powinien różnicować wartości o >5 w skali log prior")
    
    def test_new_prior_equal_for_different_values(self):
        """
        Nowy prior (flat_physical) NIE różnicuje wartości wewnątrz zakresu.
        """
        lik_new = MultiExperimentLikelihood(prior_strategy="flat_physical")
        
        declared = np.array([5000.0, 3.75, 0.738])
        alternative = np.array([2000.0, 5.0, 0.85])
        extreme = np.array([10000.0, 1.0, 0.6])
        
        self.assertEqual(lik_new.log_prior(declared), 0.0)
        self.assertEqual(lik_new.log_prior(alternative), 0.0)
        self.assertEqual(lik_new.log_prior(extreme), 0.0)
    
    def test_bias_metric_difference(self):
        """
        Metryka biasu: stary prior ma asymetrię > 5 (jednostki log prior),
        nowy prior ma asymetrię = 0.
        """
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            lik_old = MultiExperimentLikelihood(prior_strategy="legacy_biased")
        lik_new = MultiExperimentLikelihood(prior_strategy="flat_physical")
        
        # Próba wielu punktów
        test_points = [
            np.array([1000.0, 1.0, 0.5]),
            np.array([5000.0, 3.75, 0.738]),   # declared
            np.array([10000.0, 5.0, 0.85]),
            np.array([20000.0, 8.0, 0.95]),
            np.array([100.0, 0.5, 0.6]),  # ale w zakresie
        ]
        
        # Bias = różnica między max a min prior
        old_priors = [lik_old.log_prior(p) for p in test_points]
        new_priors = [lik_new.log_prior(p) for p in test_points]
        
        old_bias = max(old_priors) - min(old_priors)
        new_bias = max(new_priors) - min(new_priors)
        
        self.assertGreater(old_bias, 5.0,
                          f"Stary prior ma duży bias ({old_bias:.2f}) — problematyczny")
        self.assertEqual(new_bias, 0.0,
                        f"Nowy prior ma bias = 0 (flat) ✓")


if __name__ == '__main__':
    unittest.main(verbosity=2)
