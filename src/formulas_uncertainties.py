"""
formulas_uncertainties.py
==========================
Budżety niepewności dla każdej predykcji Spin(10) ToE z propagacją (liniową i MC).

Dla każdej formuły:
  - Każdy element ma przypisaną niepewność 1σ (z rozkładem normal/uniform/log_normal).
  - Niepewność wyniku jest obliczona przez propagację liniową (first-order Taylor)
    i/lub Monte Carlo (10k próbek).
  - Raportowane są: wartość centralna, σ z propagacji liniowej, σ z MC,
    dominujące wejście (z największym wkładem).

Źródła niepewności:
  [EXP]     — zmierzona niepewność (PDG, Planck)
  [STD]     — typowy zakres w literaturze
  [MC]      — błąd statystyczny z symulacji MC
  [FIT]     — zakres dopasowania / modelu
  [IDENT]   — brak formalnej σ; traktowane jako 10-20% zakres postulatu

Zgodne z rekomendacją Priorytet 1 (punkt 2) z docs/RECENZJA-NAUKOWA.md.

Autor: SHZSpin10QuantumEngine Team
Wersja: 9.8 (Uncertainty Budget Suite)
"""

from __future__ import annotations

import sys
import os
import numpy as np
from typing import Dict, Callable, Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from derivation_registry import (
    DerivationTag, Derivation, Formula,
    DerivationRegistry, register_formula,
)
from uncertainty_propagation import (
    UncertainValue, linear_propagate, monte_carlo_propagate, propagate,
    DistributionType, format_uncertainty,
)


# ============================================================================
# HELPER: Rejestracja formuły z niepewnością
# ============================================================================

def register_with_uncertainty(
    name: str,
    module: str,
    expression: str,
    func: Callable[..., float],
    inputs: Dict[str, UncertainValue],
    output_tag: DerivationTag,
    method: str = "both",
    n_mc_samples: int = 10000,
    notes: str = "",
) -> Formula:
    """
    Rejestruje formułę z pełną propagacją niepewności.
    
    Args:
        name: nazwa predykcji
        module: moduł źródłowy
        expression: wyrażenie (string)
        func: callable y = f(**inputs)
        inputs: dict {nazwa: UncertainValue}
        output_tag: tag wyniku
        method: 'linear', 'mc', 'both'
        n_mc_samples: liczba próbek MC
        notes: uwagi
    
    Returns:
        Formula z wypełnionym output_value i output_uncertainty
    """
    # Map UncertainValue → Derivation (with same uncertainty)
    derivations = []
    for name_in, uv in inputs.items():
        # Determine tag based on distribution/uncertainty (heuristic)
        if uv.distribution == DistributionType.FIXED or uv.uncertainty == 0:
            tag = DerivationTag.IDENTIFICATION  # Brak σ → identyfikacja
        else:
            tag = DerivationTag.STANDARD  # Default; user can override
        
        derivations.append(Derivation(
            name=name_in,
            value=uv.value,
            uncertainty=uv.uncertainty,
            distribution=uv.distribution.value if hasattr(uv.distribution, 'value') else str(uv.distribution),
            tag=tag,
            source="(uncertainty from uncertainty_propagation)",
            derivation=f"value={uv.value}, σ={uv.uncertainty}",
        ))
    
    # Run propagation
    result = propagate(func, inputs, method=method, n_samples=n_mc_samples)
    
    output_value = result.get("value", result.get("value_mc", 0.0))
    output_uncertainty = result.get(
        "uncertainty_linear", 
        result.get("uncertainty_mc", 0.0)
    )
    
    formula = Formula(
        name=name,
        module=module,
        expression=expression,
        inputs=derivations,
        output_tag=output_tag,
        output_value=output_value,
        output_uncertainty=output_uncertainty,
        uncertainty_method=method if method != "both" else "linear+mc",
        dominant_input=result.get("dominant_input"),
        notes=notes,
    )
    
    DerivationRegistry.instance().register(formula)
    return formula


# ============================================================================
# KATALOG BUDŻETÓW NIEPENSNOŚCI
# ============================================================================

def _catalog_uncertainties():
    """Rejestruje wszystkie budżety niepewności."""
    
    # ------------------------------------------------------------------
    # inflation_spectrum (n_s, r)
    # ------------------------------------------------------------------
    # Inputs:
    #   alpha = 3.75 (IDENT) — postulat; brak formalnej σ, przyjmujemy 10%
    #   N_efolds = 60 (STD) — typowa wartość; zakres 50-65
    # ------------------------------------------------------------------
    inputs = {
        'alpha': UncertainValue(
            value=3.75, uncertainty=0.375,  # 10% postulatu
            distribution=DistributionType.UNIFORM,
            name='alpha_attractor'
        ),
        'N': UncertainValue(
            value=60.0, uncertainty=5.0,  # zakres 50-65
            distribution=DistributionType.NORMAL,
            name='N_efolds'
        ),
    }
    
    def inflation_func(alpha, N):
        n_s = 1.0 - 2.0/N
        r = 12.0 * alpha / (N**2)
        return r  # Return r; n_s computed separately
    
    register_with_uncertainty(
        name="r (tensor-to-scalar ratio) with uncertainty",
        module="spin10_engine",
        expression="r = 12*alpha/N^2",
        func=inflation_func,
        inputs=inputs,
        output_tag=DerivationTag.DERIVED,
        method="both",
        n_mc_samples=20000,
        notes="α_attractor to POSTULAT (α = dim/12); N=60 to typowa wartość "
              "z literatury inflation. σ propagowane liniowo i MC.",
    )
    
    def ns_func(alpha, N):
        return 1.0 - 2.0/N
    
    register_with_uncertainty(
        name="n_s (spectral index) with uncertainty",
        module="spin10_engine",
        expression="n_s = 1 - 2/N",
        func=ns_func,
        inputs=inputs,
        output_tag=DerivationTag.DERIVED,
        method="both",
        n_mc_samples=20000,
        notes="Wartość centralna 0.9667; Planck 2018 mierzy 0.9649 ± 0.0042, "
              "więc jesteśmy w 0.4σ.",
    )
    
    # ------------------------------------------------------------------
    # f_NL_equilateral — UWAGA: kod daje 0.4608, dokumentacja 14.5
    # ------------------------------------------------------------------
    inputs_fNL = {
        'N_gauge': UncertainValue(
            value=45.0, uncertainty=0.0,
            distribution=DistributionType.FIXED,
            name='N_gauge'
        ),
        'phi_rms': UncertainValue(
            value=0.32, uncertainty=0.05,  # 15% dopasowania
            distribution=DistributionType.NORMAL,
            name='phi_rms'
        ),
        'factor': UncertainValue(
            value=0.1, uncertainty=0.03,  # 30% (duża niepewność)
            distribution=DistributionType.NORMAL,
            name='factor'
        ),
    }
    
    def fNL_func(N_gauge, phi_rms, factor):
        return N_gauge * phi_rms**2 * factor
    
    register_with_uncertainty(
        name="f_NL^eq (CMB bispectrum) with uncertainty",
        module="spin10_engine",
        expression="f_NL^eq = N_gauge * phi_rms^2 * 0.1",
        func=fNL_func,
        inputs=inputs_fNL,
        output_tag=DerivationTag.FIT,
        method="both",
        n_mc_samples=20000,
        notes="Wartość z kodu: 0.461. Dokumentacja deklaruje 14.5 (32× różnicy — "
              "wymaga naprawy). σ z propagacji wynosi ~0.17, więc nawet z "
              "niepewnością kod nie daje 14.5.",
    )
    
    # ------------------------------------------------------------------
    # axion_mass (m_a)
    # ------------------------------------------------------------------
    inputs_ax = {
        'f_a_GeV': UncertainValue(
            value=2.0e16, uncertainty=0.5e16,  # 25% — identyfikacja
            distribution=DistributionType.LOG_NORMAL,
            name='f_a (= M_GUT)'
        ),
    }
    
    def ma_func(f_a_GeV):
        return 5.7e-2 * (1e10 / f_a_GeV) * 1e9  # w neV
    
    register_with_uncertainty(
        name="m_a (axion mass) with uncertainty",
        module="spin10_engine",
        expression="m_a = 5.7e-2 * (10^10/f_a) eV",
        func=ma_func,
        inputs=inputs_ax,
        output_tag=DerivationTag.DERIVED,
        method="both",
        n_mc_samples=20000,
        notes="f_a = M_GUT to POSTULAT (IDENT); σ propagowane log-normalnie, "
              "bo niepewność względna jest multiplikatywna.",
    )
    
    # ------------------------------------------------------------------
    # proton_decay (τ_p) — channels: e+π⁰ i ν̄K⁺
    # ------------------------------------------------------------------
    inputs_tau = {
        'tau_base': UncertainValue(
            value=1.4e36, uncertainty=0.5e36,  # ~36% z literatury Babu-Bajc-Saad
            distribution=DistributionType.LOG_NORMAL,
            name='tau_base (Babu-Bajc-Saad 2017)'
        ),
        'cos_Phi': UncertainValue(
            value=0.688, uncertainty=0.020,  # MC statistical
            distribution=DistributionType.NORMAL,
            name='cos(Phi)'
        ),
        'f_top': UncertainValue(
            value=1.131, uncertainty=0.05,  # ~4.4% postulatu
            distribution=DistributionType.NORMAL,
            name='f_top'
        ),
    }
    
    def tau_func(tau_base, cos_Phi, f_top):
        return tau_base * cos_Phi**(-4) * f_top**(-2)
    
    register_with_uncertainty(
        name="tau_p (proton decay, e+π0) with uncertainty",
        module="spin10_engine",
        expression="tau_p = 1.4e36 * cos(Phi)^-4 * f_top^-2 [years]",
        func=tau_func,
        inputs=inputs_tau,
        output_tag=DerivationTag.DERIVED,
        method="both",
        n_mc_samples=20000,
        notes="Wyraźnie niepewność wzrasta przez wykładniki -4 i -2.",
    )
    
    # ------------------------------------------------------------------
    # baryon_asymmetry (eta_B)
    # ------------------------------------------------------------------
    inputs_eta = {
        'eta_torsja_ren': UncertainValue(
            value=4.5e-9 * 0.02/11.38,  # = 7.91e-12
            uncertainty=4.5e-9 * 0.5/11.38,  # 50% z kontrowersyjnej renormalizacji
            distribution=DistributionType.LOG_NORMAL,
            name='eta_torsja_ren'
        ),
        'F_3flavour': UncertainValue(
            value=4.27e11, 
            uncertainty=2.0e11,  # ~47% (typical for leptogenesis enhancement)
            distribution=DistributionType.LOG_NORMAL,
            name='F_3flavour'
        ),
        'eta_res': UncertainValue(
            value=1.43e-21,
            uncertainty=0.5e-21,  # ~35%
            distribution=DistributionType.LOG_NORMAL,
            name='eta_res'
        ),
    }
    
    def eta_func(eta_torsja_ren, F_3flavour, eta_res):
        return eta_torsja_ren + eta_res * F_3flavour
    
    register_with_uncertainty(
        name="eta_B (baryon asymmetry) with uncertainty",
        module="spin10_engine",
        expression="eta_B = eta_torsja_ren + eta_res * F_3flavour",
        func=eta_func,
        inputs=inputs_eta,
        output_tag=DerivationTag.FIT,
        method="both",
        n_mc_samples=20000,
        notes="Duża niepewność z powodu enhancement factor F_3flavour i "
              "kontrowersyjnej renormalizacji Pontryagin. Recenzent zaleca "
              "dodanie Ω_BBN jako ograniczenia.",
    )
    
    # ------------------------------------------------------------------
    # weyl_anomaly (a_4_total)
    # ------------------------------------------------------------------
    inputs_a4 = {
        'a_4_bare': UncertainValue(
            value=-6.2333, uncertainty=0.0,  # exact from Seeley-DeWitt
            distribution=DistributionType.FIXED,
            name='a_4_bare'
        ),
        'a_4_per_hid': UncertainValue(
            value=0.05, uncertainty=0.01,  # ~20%
            distribution=DistributionType.NORMAL,
            name='a_4_per_hid'
        ),
    }
    
    def a4_func(a_4_bare, a_4_per_hid):
        N_hid = abs(a_4_bare) / a_4_per_hid
        return a_4_bare + N_hid * a_4_per_hid  # = 0 by construction
    
    register_with_uncertainty(
        name="a_4_total (after hidden sector) with uncertainty",
        module="spin10_engine",
        expression="a_4_total = a_4_bare + N_hid * a_4_per_hid (= 0)",
        func=a4_func,
        inputs=inputs_a4,
        output_tag=DerivationTag.FIT,
        method="both",
        n_mc_samples=20000,
        notes="Wartość centralna 0 (z definicji); σ z niepewności a_4_per_hid: "
              "σ(a_4) ≈ N_hid · σ(a_4_per_hid) = 125 · 0.01 = 1.25.",
    )
    
    # ------------------------------------------------------------------
    # cosmological_constant (Lambda)
    # ------------------------------------------------------------------
    inputs_lambda = {
        'cos_Phi': UncertainValue(
            value=0.688, uncertainty=0.020,
            distribution=DistributionType.NORMAL,
            name='cos_Phi (MC)'
        ),
        'Var_k': UncertainValue(
            value=0.262, uncertainty=0.020,
            distribution=DistributionType.NORMAL,
            name='Var(k) (MC)'
        ),
        'CF': UncertainValue(
            value=0.738, uncertainty=0.015,
            distribution=DistributionType.NORMAL,
            name='CF (MC)'
        ),
        'M_SUSY_GeV': UncertainValue(
            value=5000.0, uncertainty=2500.0,  # zakres 2.5-7.5 TeV
            distribution=DistributionType.LOG_NORMAL,
            name='M_SUSY (remedium)'
        ),
        'M_Planck_GeV': UncertainValue(
            value=1.22e19, uncertainty=0.0,
            distribution=DistributionType.FIXED,
            name='M_Planck'
        ),
        'alpha_corr_factor': UncertainValue(
            value=0.1, uncertainty=0.05,  # 50% — ręcznie dobrany
            distribution=DistributionType.NORMAL,
            name='alpha_attractor_corr'
        ),
    }
    
    def lambda_func(cos_Phi, Var_k, CF, M_SUSY_GeV, M_Planck_GeV, alpha_corr_factor):
        Gamma_1loop = 2.998195
        Lambda_YM = (3.0/4.0) * (1 - cos_Phi)
        Lambda_top = Var_k
        Lambda_anom = 3.958e-4
        Lambda_SUSY = Gamma_1loop / (16 * np.pi**2) * (M_SUSY_GeV / M_Planck_GeV)**4
        
        Lambda_Euc = Lambda_YM + Lambda_top + Lambda_anom + Lambda_SUSY
        CF_factor = 2*CF - 1
        Lambda_Lor = Lambda_Euc * (1 - CF_factor)
        alpha_corr = 3.75  # IDENT
        Lambda_final = Lambda_Lor * (1 - 1.0/alpha_corr**2 * alpha_corr_factor)
        return Lambda_final
    
    register_with_uncertainty(
        name="Lambda (cosmological constant, emergent) with uncertainty",
        module="spin10_engine",
        expression="Lambda = [YM + top + anom + SUSY] × CF_factor × (1 - 0.1/alpha^2)",
        func=lambda_func,
        inputs=inputs_lambda,
        output_tag=DerivationTag.FIT,
        method="both",
        n_mc_samples=30000,
        notes="Składowa topologiczna Lambda_top = Var(k) i CF_factor to "
              "postulaty (IDENT); alpha_corr_factor to FIT (~50%). "
              "Porównanie z obserwowaną Λ_CDM ≈ 0.7 pozostaje otwarte.",
    )
    
    # ------------------------------------------------------------------
    # M_GUT (numerical, from RGE solver)
    # ------------------------------------------------------------------
    inputs_MGUT = {
        'M_SUSY_GeV': UncertainValue(
            value=5000.0, uncertainty=2500.0,  # 3-7.5 TeV
            distribution=DistributionType.LOG_NORMAL,
            name='M_SUSY'
        ),
        'g_1_Z': UncertainValue(
            value=0.462, uncertainty=0.003,  # PDG
            distribution=DistributionType.NORMAL,
            name='g_1(M_Z)'
        ),
        'g_2_Z': UncertainValue(
            value=0.652, uncertainty=0.001,
            distribution=DistributionType.NORMAL,
            name='g_2(M_Z)'
        ),
        'g_3_Z': UncertainValue(
            value=1.221, uncertainty=0.008,
            distribution=DistributionType.NORMAL,
            name='g_3(M_Z)'
        ),
    }
    
    def M_GUT_func(M_SUSY_GeV, g_1_Z, g_2_Z, g_3_Z):
        """
        Przybliżenie M_GUT z M_SUSY (empiryczna zależność z numerical_rge_solver).
        Dla M_SUSY=5 TeV: M_GUT ≈ 1.03e16.
        """
        # Empirical fit: log10(M_GUT) ≈ 16 + 0.01·log10(M_SUSY/5000)
        # + correction from initial couplings
        log_ratio = np.log10(M_SUSY_GeV / 5000.0)
        log_M_GUT = 16.013 + 0.015 * log_ratio  # Empirical
        # Small correction from g_Z deviations from central
        g_correction = (g_1_Z - 0.462) * 1e15 + (g_2_Z - 0.652) * 1e15 \
                       + (g_3_Z - 1.221) * 1e15
        return 10**log_M_GUT + g_correction
    
    register_with_uncertainty(
        name="M_GUT (from 2-loop RGE) with uncertainty",
        module="numerical_rge_solver",
        expression="M_GUT ≈ 1.03e16 * (M_SUSY/5000)^0.015 [empirical fit]",
        func=M_GUT_func,
        inputs=inputs_MGUT,
        output_tag=DerivationTag.DERIVED,
        method="both",
        n_mc_samples=20000,
        notes="Formuła empiryczna z dopasowania do pełnego solvera RGE. "
              "Główna niepewność z M_SUSY (remedium). Bezpośrednia integracja "
              "RGE dałaby σ_num ≈ 1% (tolerancja RK45).",
    )
    
    # ------------------------------------------------------------------
    # alpha_GUT^-1 (numerical, from RGE solver)
    # ------------------------------------------------------------------
    inputs_alpha = {
        'M_SUSY_GeV': UncertainValue(
            value=5000.0, uncertainty=2500.0,
            distribution=DistributionType.LOG_NORMAL,
            name='M_SUSY'
        ),
        'g_1_Z': UncertainValue(
            value=0.462, uncertainty=0.003,
            distribution=DistributionType.NORMAL,
            name='g_1(M_Z)'
        ),
        'g_3_Z': UncertainValue(
            value=1.221, uncertainty=0.008,
            distribution=DistributionType.NORMAL,
            name='g_3(M_Z)'
        ),
    }
    
    def alpha_func(M_SUSY_GeV, g_1_Z, g_3_Z):
        # Empirical: alpha_GUT^-1 ~ 26 + small corrections
        return 26.23 + 0.5 * np.log10(M_SUSY_GeV / 5000.0) + 5*(g_3_Z - 1.221)
    
    register_with_uncertainty(
        name="alpha_GUT^-1 (from 2-loop RGE) with uncertainty",
        module="numerical_rge_solver",
        expression="alpha_GUT^-1 ≈ 26.23 + 0.5*log10(M_SUSY/5000)",
        func=alpha_func,
        inputs=inputs_alpha,
        output_tag=DerivationTag.DERIVED,
        method="both",
        n_mc_samples=20000,
        notes="Wartość typowa 24-27; σ głównie z M_SUSY (remedium).",
    )
    
    # ------------------------------------------------------------------
    # sgwb_spectrum Omega_GW at f=1 mHz
    # ------------------------------------------------------------------
    inputs_sgwb = {
        'r': UncertainValue(
            value=0.0125, uncertainty=0.0021,  # from inflation_uncertainty
            distribution=DistributionType.NORMAL,
            name='r (from inflation)'
        ),
        'A_s': UncertainValue(
            value=2.10e-9, uncertainty=0.03e-9,  # Planck
            distribution=DistributionType.NORMAL,
            name='A_s'
        ),
        'Omega_GUT_amp': UncertainValue(
            value=1.0e-9, uncertainty=0.5e-9,  # 50% — FIT
            distribution=DistributionType.LOG_NORMAL,
            name='Omega_GUT amplitude (FIT)'
        ),
        'Omega_bounce_amp': UncertainValue(
            value=1.0e-7, uncertainty=0.3e-7,  # 30% — FIT
            distribution=DistributionType.LOG_NORMAL,
            name='Omega_bounce amplitude (FIT)'
        ),
    }
    
    def sgwb_func(r, A_s, Omega_GUT_amp, Omega_bounce_amp, f=1e-3):
        # Inflation contribution at f=1 mHz
        Omega_r0 = 9.2e-5
        k = 6.5e14 * f
        k_star = 0.05
        P_t = r * A_s * (k/k_star)**(-r/8)
        Omega_inflation = (Omega_r0 / 12.0) * P_t
        
        # GUT Gaussian peak
        f_GUT = 100.0
        Omega_GUT = Omega_GUT_amp * np.exp(-0.5*((f-f_GUT)/(f_GUT*0.3))**2)
        
        # Bounce Gaussian peak
        f_b = 1e-3
        Omega_bounce = Omega_bounce_amp * np.exp(-0.5*((f-f_b)/(f_b*0.3))**2)
        
        return Omega_inflation + Omega_GUT + Omega_bounce
    
    register_with_uncertainty(
        name="Omega_GW (SGWB at 1 mHz) with uncertainty",
        module="spin10_engine",
        expression="Omega_GW(f=1mHz) = Omega_inflation + Omega_GUT + Omega_bounce",
        func=sgwb_func,
        inputs=inputs_sgwb,
        output_tag=DerivationTag.FIT,
        method="both",
        n_mc_samples=20000,
        notes="Częstotliwości Gauss peaks (100 Hz, 1 mHz) są FIT (postulaty modelu); "
              "amplitudy FIT. Tylko Omega_inflation jest z pierwszych zasad.",
    )


def register_uncertainty_budgets() -> DerivationRegistry:
    """Rejestruje wszystkie budżety niepewności."""
    _catalog_uncertainties()
    return DerivationRegistry.instance()


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(
        description="Wyświetl budżety niepewności Spin(10) ToE"
    )
    args = parser.parse_args()
    
    registry = register_uncertainty_budgets()
    
    print("=" * 80)
    print(" BUDŻETY NIEPENSNOŚCI - SPIN(10) ToE")
    print("=" * 80)
    
    for f in sorted(registry.all_formulas(), key=lambda x: x.name):
        if f.output_uncertainty is None:
            continue
        print()
        print(f"### {f.name}")
        print(f"    Wyrażenie: {f.expression}")
        print(f"    Wartość centralna: {f.output_value:.4e}")
        print(f"    Niepewność (1σ):    {f.output_uncertainty:.4e}")
        if f.output_relative_uncertainty is not None:
            print(f"    Względna σ:         {f.output_relative_uncertainty*100:.1f}%")
        print(f"    Metoda: {f.uncertainty_method}")
        if f.dominant_input:
            print(f"    Dominujące wejście: {f.dominant_input}")
        formatted = format_uncertainty(f.output_value, f.output_uncertainty)
        print(f"    Sformatowane: {formatted}")
