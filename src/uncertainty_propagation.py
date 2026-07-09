"""
uncertainty_propagation.py
=============================
Moduł propagacji niepewności dla formuł predykcyjnych Spin(10) ToE.

Dwie metody propagacji niepewności:

1. **Propagacja liniowa (first-order Taylor)**: σ(y) = sqrt(sum_i (∂y/∂x_i)² σ(x_i)²)
   - Szybka, analityczna
   - Dobra dla formuł słabo nieliniowych w otoczeniu centralnym
   - Domyślna metoda dla standardowych raportów

2. **Propagacja Monte Carlo**: losowe próbkowanie wejść z ich rozkładów,
   - Wolniejsza (10⁴-10⁵ próbek)
   - Dokładna dla silnie nieliniowych formuł
   - Pozwala uchwycić skośność i ogony rozkładu

Każdy element formuły ma:
  - value: wartość centralna
  - uncertainty: niepewność bezwzględna (σ) lub względna (fraction)
  - distribution: 'normal' (Gauss), 'uniform' (płaski w granicach), 'log_normal'
  - source: skąd pochodzi wartość i σ (eksperyment, fit, model, MC)

Rekomendacja Priorytet 1 (punkt 2) z docs/RECENZJA-NAUKOWA.md.

Autor: SHZSpin10QuantumEngine Team
Wersja: 9.8 (Uncertainty Propagation Suite)
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Tuple, Union
from enum import Enum


class DistributionType(Enum):
    """Typ rozkładu dla propagacji Monte Carlo."""
    NORMAL = "normal"           # Gauss: x = μ ± σ
    UNIFORM = "uniform"         # Płaski: x ∈ [μ - σ, μ + σ]
    LOG_NORMAL = "log_normal"   # log(x) ~ normal; przydatne dla mas, scales
    FIXED = "fixed"             # brak niepewności


@dataclass
class UncertainValue:
    """
    Wartość z niepewnością i rozkładem.
    
    Attributes:
        value: wartość centralna
        uncertainty: niepewność (1σ dla normal, half-range dla uniform)
        relative_uncertainty: σ/value (opcjonalnie, do szybkich obliczeń)
        distribution: typ rozkładu
        name: nazwa zmiennej (do raportowania)
    """
    value: float
    uncertainty: float = 0.0
    distribution: DistributionType = DistributionType.NORMAL
    name: str = ""
    
    def __post_init__(self):
        if self.value != 0 and self.uncertainty != 0:
            self.relative_uncertainty = abs(self.uncertainty / self.value)
        else:
            self.relative_uncertainty = 0.0
    
    def sample(self, n: int = 1, rng: Optional[np.random.Generator] = None) -> np.ndarray:
        """
        Losuje n próbek z rozkładu.
        
        Returns:
            array of shape (n,)
        """
        if rng is None:
            rng = np.random.default_rng(42)
        
        if self.distribution == DistributionType.FIXED or self.uncertainty == 0:
            return np.full(n, self.value)
        
        elif self.distribution == DistributionType.NORMAL:
            return rng.normal(self.value, self.uncertainty, n)
        
        elif self.distribution == DistributionType.UNIFORM:
            return rng.uniform(
                self.value - self.uncertainty,
                self.value + self.uncertainty,
                n
            )
        
        elif self.distribution == DistributionType.LOG_NORMAL:
            # x = value * exp(N(0, σ_rel))
            sigma_log = self.relative_uncertainty
            return self.value * np.exp(rng.normal(0, sigma_log, n))
        
        else:
            raise ValueError(f"Unknown distribution: {self.distribution}")
    
    def __repr__(self):
        if self.uncertainty == 0:
            return f"{self.value:.4e}"
        rel = self.relative_uncertainty * 100
        return f"{self.value:.4e} ± {self.uncertainty:.4e} ({rel:.1f}%)"


# ============================================================================
# PROPAGACJA LINIOWA (FIRST-ORDER TAYLOR)
# ============================================================================

def linear_propagate(
    func: Callable[..., float],
    inputs: Dict[str, UncertainValue],
    eps_rel: float = 1e-5
) -> Tuple[float, float, Dict[str, float]]:
    """
    Propagacja niepewności pierwszego rzędu (Taylor linearization).
    
    σ(y)² = Σ_i (∂y/∂x_i)² σ(x_i)²
    
    Args:
        func: funkcja y = f(x_1, x_2, ..., x_n)
        inputs: dict {nazwa: UncertainValue}
        eps_rel: względna wielkość kroku dla numerycznej pochodnej
    
    Returns:
        (value, uncertainty, jacobian_dict)
        - value: y(x_central)
        - uncertainty: σ(y)
        - jacobian_dict: {nazwa_x: ∂y/∂x_i}
    """
    # Central values
    x_central = {name: uv.value for name, uv in inputs.items()}
    
    # Function value at central point
    y_central = float(func(**x_central))
    
    # Compute Jacobian numerically
    jacobian = {}
    sigma_sq = 0.0
    
    for name, uv in inputs.items():
        if uv.uncertainty == 0:
            jacobian[name] = 0.0
            continue
        
        # Forward difference
        h = max(abs(uv.value) * eps_rel, 1e-12)
        x_plus = dict(x_central)
        x_plus[name] = uv.value + h
        y_plus = float(func(**x_plus))
        
        # Backward difference
        x_minus = dict(x_central)
        x_minus[name] = uv.value - h
        y_minus = float(func(**x_minus))
        
        # Central difference
        dy_dx = (y_plus - y_minus) / (2 * h)
        jacobian[name] = dy_dx
        
        # Contribution to variance
        sigma_sq += (dy_dx * uv.uncertainty) ** 2
    
    sigma_y = float(np.sqrt(sigma_sq))
    
    return y_central, sigma_y, jacobian


# ============================================================================
# PROPAGACJA MONTE CARLO
# ============================================================================

def monte_carlo_propagate(
    func: Callable[..., float],
    inputs: Dict[str, UncertainValue],
    n_samples: int = 10000,
    seed: int = 42
) -> Tuple[float, float, np.ndarray]:
    """
    Propagacja niepewności metodą Monte Carlo.
    
    Losuje N próbek z rozkładów wejść, oblicza y dla każdej,
    raportuje średnią i odchylenie standardowe wyniku.
    
    Args:
        func: funkcja y = f(x_1, ..., x_n)
        inputs: dict {nazwa: UncertainValue}
        n_samples: liczba próbek MC
        seed: ziarno losowości
    
    Returns:
        (mean, std, samples_array)
        - mean: <y>
        - std: σ(y)
        - samples_array: wszystkie próbki y (do dalszej analizy)
    """
    rng = np.random.default_rng(seed)
    
    # Sample all inputs
    sampled_inputs = {
        name: uv.sample(n_samples, rng)
        for name, uv in inputs.items()
    }
    
    # Vectorized function evaluation
    # We need to call func with arrays - this requires func to support it
    try:
        samples = func(**sampled_inputs)
    except (TypeError, ValueError) as e:
        # Fallback: scalar evaluation in loop
        samples = np.zeros(n_samples)
        for i in range(n_samples):
            x_i = {name: arr[i] for name, arr in sampled_inputs.items()}
            try:
                samples[i] = float(func(**x_i))
            except (TypeError, ValueError):
                samples[i] = np.nan
    
    # Filter NaN
    valid = ~np.isnan(samples)
    if valid.sum() < n_samples * 0.5:
        raise ValueError(
            f"MC propagation failed: {(~valid).sum()}/{n_samples} NaN samples"
        )
    
    samples_valid = samples[valid]
    mean_y = float(np.mean(samples_valid))
    std_y = float(np.std(samples_valid))
    
    return mean_y, std_y, samples


# ============================================================================
# ŁĄCZENIE PROPAGACJI
# ============================================================================

def propagate(
    func: Callable[..., float],
    inputs: Dict[str, UncertainValue],
    method: str = "linear",
    n_samples: int = 10000,
    seed: int = 42
) -> Dict[str, float]:
    """
    Propagacja niepewności (linear lub MC).
    
    Returns:
        dict z:
            - value: wartość centralna
            - uncertainty_linear: σ z propagacji liniowej
            - uncertainty_mc: σ z propagacji MC (jeśli method='both' lub 'mc')
            - relative_uncertainty: σ/value
            - jacobian: dict {nazwa: ∂y/∂x_i}
            - dominant_input: nazwa wejścia z największym wkładem
    """
    result = {}
    
    if method in ("linear", "both"):
        y, sigma_y, jac = linear_propagate(func, inputs)
        result["value"] = y
        result["uncertainty_linear"] = sigma_y
        result["jacobian"] = jac
        
        # Dominujące wejście
        if jac:
            contributions = {
                name: abs(jac[name]) * uv.uncertainty 
                for name, uv in inputs.items()
                if name in jac
            }
            if contributions:
                result["dominant_input"] = max(
                    contributions, key=contributions.get
                )
    
    if method in ("mc", "both"):
        y_mc, sigma_mc, samples = monte_carlo_propagate(
            func, inputs, n_samples=n_samples, seed=seed
        )
        result["value_mc"] = y_mc
        result["uncertainty_mc"] = sigma_mc
        result["mc_samples"] = samples
        result["mc_median"] = float(np.median(samples))
        result["mc_p16"] = float(np.percentile(samples, 16))
        result["mc_p84"] = float(np.percentile(samples, 84))
    
    # Relative uncertainty (prefer MC if available, else linear)
    if "uncertainty_mc" in result and result["value_mc"] != 0:
        result["relative_uncertainty"] = abs(
            result["uncertainty_mc"] / result["value_mc"]
        )
    elif "uncertainty_linear" in result and result["value"] != 0:
        result["relative_uncertainty"] = abs(
            result["uncertainty_linear"] / result["value"]
        )
    else:
        result["relative_uncertainty"] = 0.0
    
    return result


# ============================================================================
# CONVENIENCE FUNCTIONS FOR SPECIFIC FORMULAS
# ============================================================================

def propagate_arithmetic(
    values: Dict[str, UncertainValue],
    operations: List[Tuple[str, str, str]]  # [(result_name, op, operand)]
) -> Dict[str, UncertainValue]:
    """
    Propagacja niepewności dla sekwencji operacji arytmetycznych.
    
    Args:
        values: dict bieżących wartości
        operations: lista operacji ('add', 'sub', 'mul', 'div')
    
    Example:
        operations = [
            ('Lambda_Euc', 'add', 'Lambda_YM'),
            ('Lambda_Euc', 'add', 'Lambda_top'),
        ]
    """
    result = dict(values)
    
    for result_name, op, operand_name in operations:
        if result_name not in result:
            continue
        if operand_name not in result:
            continue
        
        a = result[result_name]
        b = result[operand_name]
        
        if op == 'add':
            # σ²(a+b) = σ²(a) + σ²(b)
            new_val = a.value + b.value
            new_unc = np.sqrt(a.uncertainty**2 + b.uncertainty**2)
        elif op == 'sub':
            new_val = a.value - b.value
            new_unc = np.sqrt(a.uncertainty**2 + b.uncertainty**2)
        elif op == 'mul':
            # (σ(a*b)/(a*b))² = (σ(a)/a)² + (σ(b)/b)²
            new_val = a.value * b.value
            rel_sq = 0
            if a.value != 0:
                rel_sq += (a.uncertainty / a.value) ** 2
            if b.value != 0:
                rel_sq += (b.uncertainty / b.value) ** 2
            new_unc = abs(new_val) * np.sqrt(rel_sq)
        elif op == 'div':
            if b.value == 0:
                new_val = np.inf
                new_unc = np.inf
            else:
                new_val = a.value / b.value
                rel_sq = 0
                if a.value != 0:
                    rel_sq += (a.uncertainty / a.value) ** 2
                if b.value != 0:
                    rel_sq += (b.uncertainty / b.value) ** 2
                new_unc = abs(new_val) * np.sqrt(rel_sq)
        else:
            raise ValueError(f"Unknown operation: {op}")
        
        result[result_name] = UncertainValue(
            value=float(new_val),
            uncertainty=float(new_unc),
            distribution=DistributionType.NORMAL,
            name=result_name,
        )
    
    return result


# ============================================================================
# RAPORTOWANIE
# ============================================================================

def format_uncertainty(value: float, uncertainty: float, digits: int = 3) -> str:
    """
    Formatuj wartość z niepewnością do czytelnej postaci.
    
    Przykłady:
        0.0125 ± 0.0021
        (4.0 ± 1.5) × 10^36
        14.5 ± 0.7
    """
    if value == 0:
        return f"0 ± {uncertainty:.{digits}g}"
    
    rel_unc = abs(uncertainty / value) if value != 0 else 0
    
    if rel_unc < 1e-3:
        # Very precise
        return f"{value:.{digits}g} ± {uncertainty:.{digits}g}"
    
    # Use 2 significant digits for uncertainty (standard physics convention)
    # Find order of magnitude
    import math
    unc_order = math.floor(math.log10(abs(uncertainty))) if uncertainty != 0 else 0
    val_order = math.floor(math.log10(abs(value))) if value != 0 else 0
    
    # Round to same order
    unc_rounded = round(uncertainty, -unc_order + 1) if unc_order < val_order else uncertainty
    val_rounded = round(value, -unc_order + 1) if unc_order < val_order else value
    
    if abs(value) >= 1e3 or abs(value) <= 1e-3:
        # Use scientific notation with shared exponent
        base = 10**val_order
        return f"({val_rounded/base:.{max(1, -val_order+1)}f} ± {unc_rounded/base:.{max(1, -val_order+1)}f}) × 10^{val_order}"
    else:
        return f"{val_rounded:.{digits}g} ± {unc_rounded:.{digits}g}"
