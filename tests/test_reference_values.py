"""
test_reference_values.py
==========================
Testy jednostkowe dla modułu reference_values.py (single source of truth).

Weryfikują:
  1. Każda wartość referencyjna ma canonical, numerical, unit
  2. Wszystkie znane canonical wartości są zdefiniowane
  3. Check_all_consistency() poprawnie raportuje niespójności
  4. Tabela Markdown jest generowana poprawnie
  5. Konkretne wartości canonical są zgodne z dokumentacją (RECENZJA)

Użycie:
    python -m pytest tests/test_reference_values.py
    python tests/test_reference_values.py
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import unittest

from reference_values import (
    ReferenceValue, ALL_REFERENCE_VALUES, get,
    M_GUT, N_S, R_TENSOR_SCALAR, M_SUSY, TAU_PROTON_E_PI0,
    SIN2_THETA_W_GUT, ALPHA_GUT_INV, M_GLUINO, M_AXION,
    ETA_B, LAMBDA_LORENTZ, OMEGA_GW_PEAK,
    check_all_consistency, format_canonical_table,
)


class TestReferenceValueClass(unittest.TestCase):
    """Testy klasy ReferenceValue."""
    
    def test_creation(self):
        rv = ReferenceValue(
            name="test", symbol="X", unit="GeV",
            canonical=1.0, numerical=1.05,
        )
        self.assertEqual(rv.name, "test")
        self.assertEqual(rv.canonical, 1.0)
        self.assertEqual(rv.numerical, 1.05)
        self.assertEqual(rv.tolerance, 0.05)  # default
        self.assertTrue(rv.is_consistent)
    
    def test_discrepancy_calculation(self):
        rv = ReferenceValue(
            name="test", symbol="X", unit="GeV",
            canonical=1.0, numerical=1.10, tolerance=0.05
        )
        self.assertAlmostEqual(rv.discrepancy, 0.10)
        self.assertFalse(rv.is_consistent)
    
    def test_repr(self):
        rv = ReferenceValue(
            name="test", symbol="X", unit="GeV",
            canonical=1.0, numerical=1.05,
        )
        text = repr(rv)
        self.assertIn("test", text)
        self.assertIn("OK", text)


class TestCanonicalValues(unittest.TestCase):
    """Testy konkretnych wartości canonical."""
    
    def test_M_GUT_canonical(self):
        """M_GUT canonical = 1.0e16 GeV (z solvera numerycznego, M_SUSY=5 TeV)"""
        self.assertEqual(M_GUT.canonical, 1.0e16)
    
    def test_n_s_canonical(self):
        """n_s canonical = 1 - 2/60 = 0.9667"""
        self.assertAlmostEqual(N_S.canonical, 0.9667, places=4)
    
    def test_r_canonical(self):
        """r canonical = 12 × 3.75 / 3600 = 0.0125"""
        self.assertAlmostEqual(R_TENSOR_SCALAR.canonical, 0.0125, places=4)
    
    def test_M_SUSY_canonical(self):
        """M_SUSY canonical = 5000 GeV (Split-SUSY remedium)"""
        self.assertEqual(M_SUSY.canonical, 5000.0)
    
    def test_sin2_theta_W_canonical(self):
        """sin²θ_W(M_GUT) canonical = 3/8 = 0.375 (analityczne z SO(10))"""
        self.assertEqual(SIN2_THETA_W_GUT.canonical, 3.0/8.0)
        self.assertAlmostEqual(SIN2_THETA_W_GUT.canonical, 0.375, places=4)
    
    def test_tau_p_canonical(self):
        """τ_p(e+π0) canonical = 4 × 10^36 yr"""
        self.assertAlmostEqual(TAU_PROTON_E_PI0.canonical, 4.0e36, places=30)
    
    def test_m_gluino_canonical(self):
        """m_gluino canonical = 10.625 TeV"""
        self.assertAlmostEqual(M_GLUINO.canonical, 10.625, places=2)
    
    def test_m_axion_canonical(self):
        """m_a canonical = 28.5 neV"""
        self.assertAlmostEqual(M_AXION.canonical, 28.5, places=1)
    
    def test_eta_B_canonical(self):
        """η_B canonical = 6.10 × 10^-10"""
        self.assertAlmostEqual(ETA_B.canonical, 6.10e-10, places=12)


class TestConsistencyCheck(unittest.TestCase):
    """Testy sprawdzania spójności canonical vs numerical."""
    
    def test_check_runs(self):
        """check_all_consistency() should run without error."""
        result = check_all_consistency()
        self.assertIn('all_consistent', result)
        self.assertIn('inconsistencies', result)
        self.assertIn('details', result)
    
    def test_specific_values_consistent(self):
        """Pare kluczowych wartości jest konsistentnych."""
        # M_GUT: canonical=1e16, numerical=1.031e16 → ~3% diff, tolerance=10%
        self.assertTrue(M_GUT.is_consistent)
        # sin²θ_W: canonical=0.375, numerical=0.3779 → 0.7% diff, tolerance=2%
        self.assertTrue(SIN2_THETA_W_GUT.is_consistent)
        # n_s: canonical=0.9667, numerical=0.9667 → identical
        self.assertTrue(N_S.is_consistent)
    
    def test_format_canonical_table(self):
        """Tabela Markdown jest generowana."""
        table = format_canonical_table()
        self.assertIsInstance(table, str)
        self.assertGreater(len(table), 500)
        # Powinna zawierać kluczowe nazwy
        self.assertIn("M_GUT", table)
        self.assertIn("n_s", table)
        self.assertIn("r", table)


class TestAllReferenceValues(unittest.TestCase):
    """Testy kolekcji ALL_REFERENCE_VALUES."""
    
    def test_at_least_10_values(self):
        """Powinno być ≥10 wartości referencyjnych."""
        self.assertGreaterEqual(len(ALL_REFERENCE_VALUES), 10)
    
    def test_all_have_required_fields(self):
        """Każda wartość ma canonical, numerical, unit, name, symbol."""
        for name, rv in ALL_REFERENCE_VALUES.items():
            self.assertIsNotNone(rv.canonical)
            self.assertIsNotNone(rv.numerical)
            self.assertIsNotNone(rv.unit)
            self.assertIsNotNone(rv.name)
            self.assertIsNotNone(rv.symbol)
            self.assertGreaterEqual(rv.tolerance, 0)  # Może być 0 dla FIT
    
    def test_get_function(self):
        """get() zwraca poprawną wartość."""
        rv = get('M_GUT')
        self.assertEqual(rv.name, 'M_GUT')
        self.assertEqual(rv.canonical, 1.0e16)
    
    def test_get_unknown_raises(self):
        """get() dla nieznanej wartości rzuca KeyError."""
        with self.assertRaises(KeyError):
            get('nonexistent_value')


class TestSpin10ConstantsConsistency(unittest.TestCase):
    """Testy że Spin10Constants jest spójny z reference_values."""
    
    def test_M_SUSY_constant_uses_canonical(self):
        """Spin10Constants.M_SUSY = 5000 (canonical, NIE 1000)"""
        from spin10_engine import Spin10Constants, CONST
        self.assertEqual(CONST.M_SUSY, 5000.0,
                        "Spin10Constants.M_SUSY powinno być 5000 (canonical), nie 1000")
    
    def test_M_GUT_GeV_uses_canonical(self):
        """Spin10Constants.M_GUT_GeV = 1.0e16 (canonical, NIE 2.0e16)"""
        from spin10_engine import CONST
        self.assertEqual(CONST.M_GUT_GeV, 1.0e16,
                        "Spin10Constants.M_GUT_GeV powinno być 1.0e16 (canonical)")


if __name__ == '__main__':
    unittest.main(verbosity=2)
