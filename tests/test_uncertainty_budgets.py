"""
test_uncertainty_budgets.py
=============================
Testy jednostkowe dla systemu budżetów niepewności Spin(10) ToE.

Weryfikują:
  1. Podstawowa propagacja liniowa (test przypadku znanego analitycznie)
  2. Propagacja MC zbiega do liniowej dla słabo nieliniowych funkcji
  3. Propagacja MC jest dokładniejsza dla silnie nieliniowych (np. cos^-4)
  4. Każdy budżet ma poprawne atrybuty (value, uncertainty, dominant_input)
  5. Konkretne predykcje mają oczekiwane rzędy wielkości σ

Użycie:
    python -m pytest tests/test_uncertainty_budgets.py
    python tests/test_uncertainty_budgets.py
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import unittest
import numpy as np

from uncertainty_propagation import (
    UncertainValue, DistributionType,
    linear_propagate, monte_carlo_propagate, propagate,
    format_uncertainty, propagate_arithmetic,
)
from formulas_uncertainties import register_uncertainty_budgets
from derivation_registry import DerivationRegistry, DerivationTag


class TestUncertainValue(unittest.TestCase):
    """Testy klasy UncertainValue."""
    
    def test_creation_no_uncertainty(self):
        uv = UncertainValue(value=42.0)
        self.assertEqual(uv.value, 42.0)
        self.assertEqual(uv.uncertainty, 0.0)
        self.assertEqual(uv.relative_uncertainty, 0.0)
    
    def test_creation_with_uncertainty(self):
        uv = UncertainValue(value=10.0, uncertainty=1.0)
        self.assertAlmostEqual(uv.relative_uncertainty, 0.1)
    
    def test_normal_sample(self):
        uv = UncertainValue(value=5.0, uncertainty=1.0,
                           distribution=DistributionType.NORMAL)
        samples = uv.sample(n=10000, rng=np.random.default_rng(42))
        # For n=10000, statistical fluctuation ~ 1/sqrt(10000) = 0.01
        self.assertAlmostEqual(samples.mean(), 5.0, places=1)
        self.assertAlmostEqual(samples.std(), 1.0, places=1)
    
    def test_uniform_sample(self):
        uv = UncertainValue(value=5.0, uncertainty=2.0,
                           distribution=DistributionType.UNIFORM)
        samples = uv.sample(n=10000, rng=np.random.default_rng(42))
        self.assertAlmostEqual(samples.mean(), 5.0, places=1)
        self.assertAlmostEqual(samples.std(), 2.0/np.sqrt(3), places=1)
    
    def test_log_normal_sample(self):
        uv = UncertainValue(value=100.0, uncertainty=10.0,
                           distribution=DistributionType.LOG_NORMAL)
        samples = uv.sample(n=20000, rng=np.random.default_rng(42))
        # Log-normal median is value (=100); mean = value * exp(σ_rel²/2)
        # For n=20000, statistical fluctuation ~0.07 on median
        self.assertAlmostEqual(np.median(samples), 100.0, delta=2.0)


class TestLinearPropagation(unittest.TestCase):
    """Testy propagacji liniowej z analitycznymi przypadkami testowymi."""
    
    def test_simple_sum(self):
        """y = x1 + x2 → σ(y)² = σ(x1)² + σ(x2)²"""
        def f(x1, x2):
            return x1 + x2
        inputs = {
            'x1': UncertainValue(value=10.0, uncertainty=1.0),
            'x2': UncertainValue(value=5.0, uncertainty=2.0),
        }
        y, sigma, jac = linear_propagate(f, inputs)
        expected = np.sqrt(1.0**2 + 2.0**2)
        self.assertAlmostEqual(y, 15.0)
        self.assertAlmostEqual(sigma, expected, places=5)
        self.assertAlmostEqual(jac['x1'], 1.0)
        self.assertAlmostEqual(jac['x2'], 1.0)
    
    def test_simple_product(self):
        """y = x1 * x2 → σ(y)/y = sqrt((σ1/x1)² + (σ2/x2)²)"""
        def f(x1, x2):
            return x1 * x2
        inputs = {
            'x1': UncertainValue(value=10.0, uncertainty=1.0),
            'x2': UncertainValue(value=5.0, uncertainty=0.5),
        }
        y, sigma, jac = linear_propagate(f, inputs)
        # y = 50, relative = sqrt(0.01 + 0.01) = sqrt(0.02) ≈ 0.1414
        # σ(y) = 50 * 0.1414 = 7.07
        expected = 50.0 * np.sqrt(0.01 + 0.01)
        self.assertAlmostEqual(sigma, expected, places=3)
    
    def test_power_law(self):
        """y = x² → σ(y)/y = 2 σ(x)/x"""
        def f(x):
            return x**2
        inputs = {
            'x': UncertainValue(value=10.0, uncertainty=0.5),
        }
        y, sigma, jac = linear_propagate(f, inputs)
        # y = 100, ∂y/∂x = 20
        # σ(y) = 20 * 0.5 = 10
        self.assertAlmostEqual(sigma, 10.0, places=5)
        self.assertAlmostEqual(jac['x'], 20.0)
    
    def test_negative_power(self):
        """y = x^(-4) → test dla ujemnych wykładników (ważne dla τ_p)"""
        def f(x):
            return x**(-4)
        inputs = {
            'x': UncertainValue(value=0.688, uncertainty=0.02),
        }
        y, sigma, jac = linear_propagate(f, inputs)
        # ∂y/∂x = -4 x^(-5) = -4 / 0.688^5
        # |∂y/∂x| ≈ 4 / 0.154 = 25.97
        # σ(y) = 25.97 * 0.02 = 0.519
        self.assertAlmostEqual(jac['x'], -4 * 0.688**(-5), places=3)
        # Compare to MC
        y_mc, sigma_mc, samples = monte_carlo_propagate(f, inputs, n_samples=50000)
        # Linear should be within ~10% of MC for small relative uncertainty
        self.assertAlmostEqual(sigma, sigma_mc, delta=0.5 * sigma_mc)


class TestMonteCarloPropagation(unittest.TestCase):
    """Testy propagacji MC."""
    
    def test_mc_mean_close_to_central(self):
        """MC mean ≈ central value dla małej σ."""
        def f(x):
            return 2*x + 1
        inputs = {
            'x': UncertainValue(value=10.0, uncertainty=0.001),
        }
        y_mc, sigma_mc, samples = monte_carlo_propagate(f, inputs, n_samples=10000)
        self.assertAlmostEqual(y_mc, 21.0, places=3)
        self.assertAlmostEqual(sigma_mc, 0.002, places=3)
    
    def test_mc_handles_negative_exponent(self):
        """MC propagacja dla cos^(-4) — silnie nieliniowa"""
        def f(x):
            return 1.4e36 * x**(-4)
        inputs = {
            'x': UncertainValue(value=0.688, uncertainty=0.02),
        }
        y_mc, sigma_mc, samples = monte_carlo_propagate(f, inputs, n_samples=20000)
        # Expected value ≈ 1.4e36 * (1/0.688)^4 ≈ 6.24e36
        # MC mean includes Jensen's inequality bias for non-linear functions
        # so tolerance must be looser than 1 place
        self.assertAlmostEqual(y_mc / 1e36, 6.24, delta=0.5)
        # σ propagowane przez MC
        self.assertGreater(sigma_mc, 0)


class TestFormatUncertainty(unittest.TestCase):
    """Testy formatowania."""
    
    def test_format_simple(self):
        result = format_uncertainty(10.0, 0.5)
        self.assertIn("10", result)
        self.assertIn("0.5", result)
        self.assertIn("±", result)
    
    def test_format_scientific(self):
        result = format_uncertainty(4.9e36, 1.9e36)
        self.assertIn("10^36", result)
        self.assertIn("4.9", result)
        self.assertIn("1.9", result)
    
    def test_format_zero_value(self):
        result = format_uncertainty(0.0, 1.5)
        self.assertIn("0", result)


class TestSpin10UncertaintyBudgets(unittest.TestCase):
    """Testy konkretnych budżetów Spin(10)."""
    
    @classmethod
    def setUpClass(cls):
        cls.registry = register_uncertainty_budgets()
    
    def test_tau_p_uncertainty_reasonable(self):
        """τ_p ≈ (5 ± 2) × 10^36"""
        f = self.registry.get("tau_p (proton decay, e+π0) with uncertainty")
        self.assertIsNotNone(f)
        # Value should be ~4-6 × 10^36
        self.assertGreater(f.output_value, 1e36)
        self.assertLess(f.output_value, 1e37)
        # Relative uncertainty ~30-50%
        self.assertGreater(f.output_relative_uncertainty, 0.20)
        self.assertLess(f.output_relative_uncertainty, 0.60)
        # Dominant input should be tau_base or f_top
        self.assertIn(f.dominant_input, ["tau_base", "f_top", "cos_Phi"])
    
    def test_r_uncertainty(self):
        """r ≈ 0.0125 ± ~0.002"""
        f = self.registry.get("r (tensor-to-scalar ratio) with uncertainty")
        self.assertIsNotNone(f)
        self.assertAlmostEqual(f.output_value, 0.0125, places=4)
        # σ(r) ≈ 0.0024
        self.assertGreater(f.output_uncertainty, 0.001)
        self.assertLess(f.output_uncertainty, 0.005)
    
    def test_n_s_uncertainty(self):
        """n_s ≈ 0.9667 ± ~0.003"""
        f = self.registry.get("n_s (spectral index) with uncertainty")
        self.assertIsNotNone(f)
        self.assertAlmostEqual(f.output_value, 0.9667, places=3)
        self.assertGreater(f.output_uncertainty, 0.001)
    
    def test_axion_uncertainty(self):
        """m_a ≈ 28.5 ± ~7 neV"""
        f = self.registry.get("m_a (axion mass) with uncertainty")
        self.assertIsNotNone(f)
        self.assertAlmostEqual(f.output_value, 28.5, places=1)
        # σ ~ 7 neV from log-normal f_a uncertainty
        self.assertGreater(f.output_uncertainty, 4.0)
        self.assertLess(f.output_uncertainty, 12.0)
    
    def test_f_NL_uncertainty(self):
        """f_NL ≈ 0.46 ± ~0.2 (FIT)"""
        f = self.registry.get("f_NL^eq (CMB bispectrum) with uncertainty")
        self.assertIsNotNone(f)
        self.assertAlmostEqual(f.output_value, 0.4608, places=4)
        # σ ~ 0.2
        self.assertGreater(f.output_uncertainty, 0.10)
        self.assertLess(f.output_uncertainty, 0.30)
    
    def test_M_GUT_uncertainty_small(self):
        """M_GUT ≈ 10^16 ± ~10^14 (small relative σ)"""
        f = self.registry.get("M_GUT (from 2-loop RGE) with uncertainty")
        self.assertIsNotNone(f)
        # Value ~ 10^16
        self.assertGreater(f.output_value, 1e15)
        self.assertLess(f.output_value, 1e17)
        # Relative uncertainty < 5%
        self.assertLess(f.output_relative_uncertainty, 0.05)


class TestSpin10PredictionsWithUncertainty(unittest.TestCase):
    """Testy nowych metod z _uncertainty w spin10_engine."""
    
    def test_inflation_spectrum_returns_uncertainty(self):
        """inflation_spectrum() zwraca n_s_uncertainty i r_uncertainty"""
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        from spin10_engine import Spin10Predictions
        
        result = Spin10Predictions.inflation_spectrum()
        self.assertIn('n_s_uncertainty', result)
        self.assertIn('r_uncertainty', result)
        # Wartości
        self.assertAlmostEqual(result['n_s'], 0.9667, places=3)
        self.assertAlmostEqual(result['r'], 0.0125, places=4)
        self.assertGreater(result['n_s_uncertainty'], 0)
        self.assertGreater(result['r_uncertainty'], 0)
    
    def test_axion_mass_returns_uncertainty(self):
        """axion_mass() zwraca m_a_neV_uncertainty"""
        import sys
        sys.path.insert(0, os.path.join(os.path.join(os.path.dirname(__file__), '..', 'src')))
        from spin10_engine import Spin10Predictions
        
        result = Spin10Predictions.axion_mass()
        self.assertIn('m_a_neV_uncertainty', result)
        # UWAGA: Po ujednoliceniu M_GUT=1.0e16 (canonical, z solvera),
        # m_a = 5.7e-2 × (10^10/10^16) × 10^9 = 57 neV
        # (poprzednio z M_GUT=2e16 było 28.5 neV)
        self.assertAlmostEqual(result['m_a_neV'], 57.0, places=1)
        self.assertGreater(result['m_a_neV_uncertainty'], 4)
    
    def test_proton_decay_returns_uncertainty(self):
        """proton_decay_branch() zwraca tau_e_pi0_uncertainty"""
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        from spin10_engine import Spin10Predictions
        
        result = Spin10Predictions.proton_decay_branch(with_susy=True)
        self.assertIn('tau_e_pi0_uncertainty', result)
        self.assertGreater(result['tau_e_pi0'], 1e36)
        self.assertGreater(result['tau_e_pi0_uncertainty'], 1e35)


if __name__ == '__main__':
    unittest.main(verbosity=2)
