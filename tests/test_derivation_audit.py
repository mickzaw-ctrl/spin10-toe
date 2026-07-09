"""
test_derivation_audit.py
========================
Testy jednostkowe dla modułu audytu wyprowadzeń (Derivation Audit).

Weryfikują:
  1. Registry singleton działa poprawnie
  2. Każda formuła ma unikalne wejścia
  3. Każda formula ma przynajmniej jedno wejście
  4. Dla formuł typu DERIVED, purity ≥ 0.5
  5. Dla formuł typu FIT, n_fit ≥ 1
  6. Audyt generuje poprawny Markdown
  7. f_NL^eq inconsistency jest udokumentowana

Użycie:
    python -m pytest tests/test_derivation_audit.py
    lub
    python tests/test_derivation_audit.py
"""

import sys
import os

# Dodaj src/ do ścieżki
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import unittest

from derivation_registry import (
    DerivationTag, Derivation, Formula,
    DerivationRegistry, generate_audit_markdown,
)
from formulas_catalog import register_all_formulas


class TestDerivationRegistry(unittest.TestCase):
    """Testy podstawowych operacji na rejestrze."""
    
    def test_singleton(self):
        """Registry jest singletonem."""
        r1 = DerivationRegistry.instance()
        r2 = DerivationRegistry.instance()
        self.assertIs(r1, r2)
    
    def test_reset(self):
        """Reset czyści rejestr."""
        DerivationRegistry.reset()
        r = DerivationRegistry.instance()
        self.assertEqual(len(r.all_formulas()), 0)


class TestFormulasCatalog(unittest.TestCase):
    """Testy katalogu formuł."""
    
    @classmethod
    def setUpClass(cls):
        """Rejestruj wszystkie formuły raz."""
        cls.registry = register_all_formulas(reset=True)
    
    def test_at_least_one_formula(self):
        """Powinno być zarejestrowanych ≥10 formuł."""
        n = len(self.registry.all_formulas())
        self.assertGreaterEqual(n, 10, f"Oczekiwano ≥10 formuł, mam {n}")
    
    def test_unique_formula_names(self):
        """Każda formuła ma unikalną nazwę."""
        names = [f.name for f in self.registry.all_formulas()]
        self.assertEqual(len(names), len(set(names)),
                         "Nazwy formuł nie są unikalne!")
    
    def test_all_formulas_have_inputs(self):
        """Każda formuła ma przynajmniej jedno wejście."""
        for f in self.registry.all_formulas():
            self.assertGreater(len(f.inputs), 0,
                              f"Formula '{f.name}' nie ma wejść!")
    
    def test_inflation_spectrum_derived(self):
        """inflation_spectrum jest oznaczona jako DERIVED."""
        f = self.registry.get("inflation_spectrum (n_s, r)")
        self.assertIsNotNone(f)
        self.assertEqual(f.output_tag, DerivationTag.DERIVED)
        # Powinna mieć purity ≥ 0.5 (z identyfikacją alpha)
        self.assertGreaterEqual(f.derivation_purity(), 0.5)
    
    def test_three_generations_tautology(self):
        """three_generations_index jest oznaczony jako TAUTOLOGY."""
        f = self.registry.get("three_generations_index (N_gen = 3)")
        self.assertIsNotNone(f)
        self.assertEqual(f.output_tag, DerivationTag.TAUTOLOGY)
    
    def test_f_NL_inconsistency_documented(self):
        """f_NL^eq ma udokumentowaną niespójność."""
        f = self.registry.get("f_NL_equilateral (CMB bispectrum)")
        self.assertIsNotNone(f)
        self.assertEqual(f.output_tag, DerivationTag.FIT)
        # Powinno być udokumentowane w notes
        self.assertIn("NIESPÓJNOŚĆ", f.notes)
        # Wartość to 0.4608, nie 14.5
        self.assertAlmostEqual(f.output_value, 0.4608, places=4)
    
    def test_b1_sm_derived(self):
        """Współczynniki SM RGE są DERIVED."""
        f = self.registry.get("B1_SM (1-loop beta coefficients, SM)")
        self.assertIsNotNone(f)
        self.assertEqual(f.output_tag, DerivationTag.DERIVED)
        self.assertEqual(f.derivation_purity(), 1.0)
    
    def test_M_SUSY_fit(self):
        """M_SUSY jest FIT (remedium)."""
        f = self.registry.get("M_SUSY (Split-SUSY threshold)")
        self.assertIsNotNone(f)
        self.assertEqual(f.output_tag, DerivationTag.FIT)
        self.assertEqual(f.n_fit_inputs(), 1)
    
    def test_audit_markdown_generated(self):
        """Raport Markdown jest generowany."""
        report = generate_audit_markdown(self.registry)
        self.assertIsInstance(report, str)
        self.assertGreater(len(report), 1000)
        # Powinien zawierać kluczowe sekcje
        self.assertIn("Audyt wyprowadzeń", report)
        self.assertIn("Legenda znaczników", report)
        self.assertIn("Statystyki ogólne", report)
        self.assertIn("Podsumowanie dla recenzenta", report)
    
    def test_audit_stats_consistent(self):
        """Statystyki w raporcie są spójne."""
        report = generate_audit_markdown(self.registry)
        # Powinno być 17 formuł
        self.assertIn("Łącznie zarejestrowanych formuł:** 17", report)


class TestCriticalFlags(unittest.TestCase):
    """Testy dla krytycznych ustaleń audytu."""
    
    @classmethod
    def setUpClass(cls):
        cls.registry = register_all_formulas(reset=True)
    
    def test_three_heavily_fit_formulas(self):
        """Powinny być co najmniej 3 formuły z ≥2 wejściami FIT."""
        heavy = self.registry.heavily_fit_formulas()
        self.assertGreaterEqual(len(heavy), 3,
                               f"Oczekiwano ≥3 formuł z ≥2 FIT, mam {len(heavy)}")
    
    def test_pure_derivations_exist(self):
        """Powinno być formuły z derivation_purity = 1.0."""
        pure = self.registry.pure_derivations()
        self.assertGreaterEqual(len(pure), 5,
                               f"Oczekiwano ≥5 czystych wyprowadzeń, mam {len(pure)}")


if __name__ == '__main__':
    unittest.main(verbosity=2)
