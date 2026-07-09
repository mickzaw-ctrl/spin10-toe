"""
derivation_registry.py
======================
Systematyczny audyt wyprowadzeń (DERIVED) vs dopasowań fenomenologicznych (FIT)
dla każdej formuły predykcyjnej w Spin(10) ToE.

Każdy element formuły (parametr, stała, warunek początkowy) jest opatrzony
znacznikiem DerivationTag, który informuje, skąd dany element pochodzi:

    DERIVED          — wyprowadzone z pierwszych zasad
                        (np. z RGE, slow-roll, instanton potential, anomalia)
    FIT              — dopasowane do danych eksperymentalnych
                        (np. phi_rms = 0.32, g* = 0.83)
    IDENTIFICATION   — identyfikacja modelu (postulat)
                        (np. alpha = dim Spin(10) / 12)
    MC_RESULT        — wynik symulacji Monte Carlo
                        (np. CF_eq = 0.738 z symulacji N=150)
    EXPERIMENTAL     — stała fizyczna zmierzona eksperymentalnie
                        (np. g(M_Z), M_Z)
    METHODOLOGICAL   — wybór metody numerycznej / kryterium
                        (np. "minimal variance" jako kryterium unification)
    TAUTOLOGY        — definicja (= tautologia w sensie logicznym)
                        (np. N_gen = k_target - 1 przy zadanym k_target)
    STANDARD         — standardowa formuła z literatury przyjęta bez dowodu
                        (np. wzór Kim-Shifman-Vainshtein-Zakharov na m_a)

Moduł zawiera:
  - DerivationTag (Enum): klasyfikacja pochodzenia
  - Derivation (dataclass): pojedynczy element (parametr/stała) formuły
  - Formula (dataclass): pełna formuła z jej wejściami i tagiem wyniku
  - DerivationRegistry (klasa globalna): singleton rejestrujący wszystkie formuły
  - generate_audit_report(): eksport audytu do Markdown

Cel: po audycie każdy recenzent/współpracownik może natychmiast zobaczyć,
które formuły są wyprowadzone z pierwszych zasad, a które zawierają
dopasowane parametry. Wzór przeglądu zgodny z rekomendacją Priorytet 1
z dokumentu docs/RECENZJA-NAUKOWA.md.

Autor: SHZSpin10QuantumEngine Team
Wersja: 9.8 (Derivation Audit Suite)
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Dict, List, Optional, Tuple, Any, Union
import json


# ============================================================================
# KLASYFIKACJA POCHODZENIA
# ============================================================================

class DerivationTag(Enum):
    """Klasyfikacja pochodzenia każdego elementu formuły."""
    DERIVED = "DERIVED"
    FIT = "FIT"
    IDENTIFICATION = "IDENT"
    MC_RESULT = "MC"
    EXPERIMENTAL = "EXP"
    METHODOLOGICAL = "METH"
    TAUTOLOGY = "TAUTOLOGY"
    STANDARD = "STD"


# Krótki opis każdego znacznika (do dokumentacji)
TAG_DESCRIPTIONS = {
    DerivationTag.DERIVED:
        "Wyprowadzone z pierwszych zasad (RGE, slow-roll, anomalia, instanton)",
    DerivationTag.FIT:
        "Dopasowane ręcznie do danych eksperymentalnych",
    DerivationTag.IDENTIFICATION:
        "Identyfikacja modelu (postulat: stała modelu = funkcja parametrów teorii)",
    DerivationTag.MC_RESULT:
        "Wynik symulacji Monte Carlo Metropolis-Hastings",
    DerivationTag.EXPERIMENTAL:
        "Stała fizyczna zmierzona eksperymentalnie",
    DerivationTag.METHODOLOGICAL:
        "Wybór metody numerycznej / kryterium",
    DerivationTag.TAUTOLOGY:
        "Definicja (wartość wynika z definicji, nie z wyprowadzenia)",
    DerivationTag.STANDARD:
        "Standardowa formuła z literatury przyjęta bez dowodu",
}


# ============================================================================
# POJEDYNCZY ELEMENT FORMUŁY
# ============================================================================

@dataclass
class Derivation:
    """
    Pojedynczy element (parametr, stała, warunek początkowy) formuły.
    
    Attributes:
        name: Nazwa elementu (np. "alpha_attractor", "M_SUSY", "phi_rms")
        value: Wartość (może być liczbą, formułą lub callable)
        tag: Pochodzenie elementu
        source: Referencja (np. "Publ. III", "Planck PR4", "Pilaftsis 2004")
        derivation: Krótki opis wyprowadzenia (jak otrzymano wartość)
        uncertainty: Niepewność 1σ w tych samych jednostkach co value (None = brak)
        relative_uncertainty: σ/|value| (fraction; auto-kompute jeśli value ≠ 0)
        distribution: 'normal', 'uniform', 'log_normal', 'fixed' (domyślnie normal)
        notes: Dodatkowe uwagi
    """
    name: str
    value: Any
    tag: DerivationTag
    source: str
    derivation: str = ""
    uncertainty: Optional[float] = None
    distribution: str = "normal"
    notes: str = ""

    def __post_init__(self):
        # Auto-compute relative uncertainty
        if (self.value is not None 
            and isinstance(self.value, (int, float)) 
            and self.value != 0 
            and self.uncertainty is not None):
            self.relative_uncertainty = abs(self.uncertainty / self.value)
        else:
            self.relative_uncertainty = None

    def short_tag(self) -> str:
        """Zwraca skrócony znacznik do tabel."""
        mapping = {
            DerivationTag.DERIVED: "[DERIVED]",
            DerivationTag.FIT: "[FIT]",
            DerivationTag.IDENTIFICATION: "[IDENT]",
            DerivationTag.MC_RESULT: "[MC]",
            DerivationTag.EXPERIMENTAL: "[EXP]",
            DerivationTag.METHODOLOGICAL: "[METH]",
            DerivationTag.TAUTOLOGY: "[TAUT]",
            DerivationTag.STANDARD: "[STD]",
        }
        return mapping[self.tag]

    def has_uncertainty(self) -> bool:
        """Czy element ma określoną niepewność?"""
        return self.uncertainty is not None and self.uncertainty > 0


# ============================================================================
# FORMUŁA
# ============================================================================

@dataclass
class Formula:
    """
    Kompletna formuła predykcyjna wraz z jej wejściami i tagiem wyniku.
    
    Attributes:
        name: Nazwa predykcji (np. "n_s (spectral index)")
        module: Moduł, w którym formuła się znajduje
        expression: Wyrażenie w czytelnej formie (np. "n_s = 1 - 2/N")
        inputs: Lista elementów wejściowych z tagami
        output_tag: Tag wyniku (zwykle DERIVED, jeśli wszystkie wejścia są DERIVED/IDENT)
        output_value: Wyliczona wartość (opcjonalnie)
        output_uncertainty: Niepewność wyniku (1σ; opcjonalnie)
        output_relative_uncertainty: σ/|value| (auto-kompute)
        uncertainty_method: 'linear', 'mc', 'both', 'arithmetic' (jak policzono σ)
        dominant_input: Nazwa wejścia z największym wkładem do σ (z propagacji)
        notes: Dodatkowe uwagi
    """
    name: str
    module: str
    expression: str
    inputs: List[Derivation] = field(default_factory=list)
    output_tag: DerivationTag = DerivationTag.DERIVED
    output_value: Optional[float] = None
    output_uncertainty: Optional[float] = None
    uncertainty_method: Optional[str] = None
    dominant_input: Optional[str] = None
    notes: str = ""

    def __post_init__(self):
        if (self.output_value is not None 
            and isinstance(self.output_value, (int, float))
            and self.output_value != 0
            and self.output_uncertainty is not None):
            self.output_relative_uncertainty = abs(
                self.output_uncertainty / self.output_value
            )
        else:
            self.output_relative_uncertainty = None

    def n_fit_inputs(self) -> int:
        """Liczba wejść typu FIT (dopasowanych)."""
        return sum(1 for d in self.inputs if d.tag == DerivationTag.FIT)

    def n_derived_inputs(self) -> int:
        """Liczba wejść typu DERIVED."""
        return sum(1 for d in self.inputs if d.tag == DerivationTag.DERIVED)

    def n_uncertain_inputs(self) -> int:
        """Liczba wejść z określoną niepewnością (dla propagacji)."""
        return sum(1 for d in self.inputs if d.has_uncertainty())

    def n_total_inputs(self) -> int:
        return len(self.inputs)

    def derivation_purity(self) -> float:
        """
        Stosunek wejść DERIVED/IDENT do wszystkich wejść.
        1.0 = czyste wyprowadzenie, 0.0 = czysty fit.
        """
        if not self.inputs:
            return 1.0
        legitimate = sum(1 for d in self.inputs 
                        if d.tag in (DerivationTag.DERIVED,
                                     DerivationTag.IDENTIFICATION,
                                     DerivationTag.STANDARD,
                                     DerivationTag.MC_RESULT,
                                     DerivationTag.EXPERIMENTAL,
                                     DerivationTag.METHODOLOGICAL))
        return legitimate / len(self.inputs)


# ============================================================================
# REJESTR GLOBALNY (SINGLETON)
# ============================================================================

class DerivationRegistry:
    """
    Globalny rejestr wszystkich formuł w Spin(10) ToE.
    Używany jako singleton — wywołuje się przez DerivationRegistry.instance().
    """
    
    _instance: Optional["DerivationRegistry"] = None
    
    def __init__(self):
        self._formulas: Dict[str, Formula] = {}
    
    @classmethod
    def instance(cls) -> "DerivationRegistry":
        """Lazy singleton — tworzy instancję przy pierwszym użyciu."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    @classmethod
    def reset(cls) -> None:
        """Resetuje singleton (do testów)."""
        cls._instance = None
    
    def register(self, formula: Formula) -> None:
        """Dodaje formułę do rejestru."""
        if formula.name in self._formulas:
            raise ValueError(f"Formula '{formula.name}' already registered")
        self._formulas[formula.name] = formula
    
    def get(self, name: str) -> Optional[Formula]:
        return self._formulas.get(name)
    
    def all_formulas(self) -> List[Formula]:
        return list(self._formulas.values())
    
    def by_module(self, module: str) -> List[Formula]:
        return [f for f in self._formulas.values() if f.module == module]
    
    def by_tag(self, tag: DerivationTag) -> List[Formula]:
        """Zwraca formuły, których wynik ma dany tag."""
        return [f for f in self._formulas.values() if f.output_tag == tag]
    
    def pure_derivations(self) -> List[Formula]:
        """Formuły z derivation_purity == 1.0 (czyste wyprowadzenie)."""
        return [f for f in self._formulas.values()
                if f.derivation_purity() == 1.0 and f.output_tag == DerivationTag.DERIVED]
    
    def heavily_fit_formulas(self) -> List[Formula]:
        """Formuły z ≥2 wejściami typu FIT — wymagają uwagi recenzenta."""
        return [f for f in self._formulas.values() if f.n_fit_inputs() >= 2]


# ============================================================================
# GENEROWANIE AUDYTU MARKDOWN
# ============================================================================

def generate_audit_markdown(registry: Optional[DerivationRegistry] = None) -> str:
    """
    Generuje raport audytu wyprowadzeń w formacie Markdown.
    
    Każda formuła jest opatrzona:
    - nazwą i wyrażeniem
    - tabelą wejść (nazwa, wartość, tag, źródło)
    - tagiem wyniku
    - miarą 'derivation_purity' (stosunek wejść wyprowadzonych do wszystkich)
    """
    if registry is None:
        registry = DerivationRegistry.instance()
    
    lines = []
    lines.append("# Audyt wyprowadzeń — Spin(10) ToE\n")
    lines.append("**Cel:** systematyczna klasyfikacja każdego elementu formuł predykcyjnych jako\n")
    lines.append("wyprowadzonego (DERIVED), dopasowanego (FIT), z symulacji MC, eksperymentalnego itp.\n")
    lines.append("\n")
    lines.append("## Legenda znaczników\n\n")
    lines.append("| Znacznik | Znaczenie |\n")
    lines.append("|---|---|\n")
    for tag, desc in TAG_DESCRIPTIONS.items():
        lines.append(f"| `{tag.value}` | {desc} |\n")
    lines.append("\n")
    
    # Statystyki ogólne
    lines.append("## Statystyki ogólne\n\n")
    formulas = registry.all_formulas()
    n_total = len(formulas)
    n_pure = len(registry.pure_derivations())
    n_heavy_fit = len(registry.heavily_fit_formulas())
    
    lines.append(f"- **Łącznie zarejestrowanych formuł:** {n_total}\n")
    lines.append(f"- **Czyste wyprowadzenia** (derivation_purity = 1.0): {n_pure}\n")
    lines.append(f"- **Wymagające uwagi recenzenta** (≥2 wejścia FIT): {n_heavy_fit}\n")
    lines.append("\n")
    
    # Grupowanie po module
    modules = sorted(set(f.module for f in formulas))
    
    for module in modules:
        module_formulas = registry.by_module(module)
        if not module_formulas:
            continue
        lines.append(f"## Moduł: `{module}`\n\n")
        for f in module_formulas:
            lines.append(f"### {f.name}\n\n")
            lines.append(f"**Wyrażenie:** `{f.expression}`\n\n")
            lines.append(f"**Tag wyniku:** `{f.output_tag.value}` ")
            lines.append(f"(purity: {f.derivation_purity():.2f}, ")
            lines.append(f"n_fit={f.n_fit_inputs()}/{f.n_total_inputs()})\n\n")
            
            if f.output_value is not None:
                val_str = f"{f.output_value:.4e}" if isinstance(f.output_value, float) else str(f.output_value)
                if f.output_uncertainty is not None:
                    val_str += f" ± {f.output_uncertainty:.4e}"
                lines.append(f"**Wartość:** {val_str}\n\n")
            
            if f.inputs:
                lines.append("**Wejścia:**\n\n")
                lines.append("| Nazwa | Wartość | Tag | Źródło | Wyprowadzenie |\n")
                lines.append("|---|---|---|---|---|\n")
                for d in f.inputs:
                    val = d.value
                    if isinstance(val, float):
                        val_str = f"{val:.4e}"
                    elif isinstance(val, str):
                        val_str = f"`{val}`"
                    else:
                        val_str = str(val)
                    lines.append(f"| {d.name} | {val_str} | {d.short_tag()} | {d.source} | {d.derivation} |\n")
                lines.append("\n")
            
            if f.notes:
                lines.append(f"**Uwagi:** {f.notes}\n\n")
    
    # Sekcja podsumowująca
    lines.append("## Podsumowanie dla recenzenta\n\n")
    lines.append("Formuły oznaczone jako `[FIT]` zawierają parametry dobrane ręcznie ")
    lines.append("do danych. W obecnym stanie modelu są to:\n\n")
    for f in formulas:
        if f.n_fit_inputs() > 0:
            lines.append(f"- **{f.name}** ({f.module}): {f.n_fit_inputs()} wejść typu FIT\n")
    lines.append("\n")
    lines.append("Formuły z derivation_purity = 1.0 (czyste wyprowadzenie):\n\n")
    for f in registry.pure_derivations():
        lines.append(f"- {f.name} ({f.module})\n")
    
    return "".join(lines)


# ============================================================================
# HELPER DO REJESTRACJI W DECORATORZE
# ============================================================================

def register_formula(
    name: str,
    module: str,
    expression: str,
    inputs: List[Derivation],
    output_tag: DerivationTag = DerivationTag.DERIVED,
    output_value: Optional[float] = None,
    output_uncertainty: Optional[float] = None,
    notes: str = "",
) -> None:
    """
    Convenience function do rejestracji formuły w globalnym rejestrze.
    Używane przez poszczególne moduły przy starcie.
    """
    formula = Formula(
        name=name,
        module=module,
        expression=expression,
        inputs=inputs,
        output_tag=output_tag,
        output_value=output_value,
        output_uncertainty=output_uncertainty,
        notes=notes,
    )
    DerivationRegistry.instance().register(formula)
