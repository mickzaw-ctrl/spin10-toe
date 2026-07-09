"""
formulas_catalog.py
====================
Katalog wszystkich formuł predykcyjnych Spin(10) ToE z jawnym oznaczeniem,
co jest wyprowadzone (DERIVED), a co jest dopasowaniem fenomenologicznym (FIT).

Moduł ten służy jako centralny audyt wszystkich formuł — wypełnia globalny
DerivationRegistry z src/derivation_registry.py. Wywoływany automatycznie przy
importowaniu któregokolwiek modułu silnika (spin10_engine, numerical_rge_solver,
mukhanov_sasaki_solver, spin10_engine_v9, bayesian_mcmc_analysis).

Korzyści:
  1. Recenzent widzi natychmiast, które formuły są czystymi wyprowadzeniami,
     a które zawierają ręczne dopasowania (FIT).
  2. deweloper widzi, które założenia (IDENTIFICATION) są postulatami modelu.
  3. audyt w docs/DERIVATION-AUDIT.md może być regenerowany automatycznie.

Ten plik NIE zmienia obliczeń — wyłącznie dokumentuje ich pochodzenie.

Autor: SHZSpin10QuantumEngine Team
Wersja: 9.8 (Derivation Audit Suite)
"""

from __future__ import annotations

import numpy as np
from typing import List, Optional

from derivation_registry import (
    DerivationTag, Derivation, Formula,
    DerivationRegistry, register_formula,
)


# ============================================================================
# KATALOG FORMUŁ — NUMERICAL RGE SOLVER
# ============================================================================

def _catalog_rge_solver():
    """
    Audyt formuł w src/numerical_rge_solver.py.
    
    Kategoryzacja:
      - B1_SM, B1_SUSY, B2_SM, B2_SUSY: standardowe współczynniki beta
        wynikające z liczby pól w danym sektorze — DERIVED.
      - Warunki początkowe g_Z: zmierzone eksperymentalnie — EXPERIMENTAL.
      - Próg M_SUSY = 5 TeV: wybrany ręcznie jako remedium LHC — FIT.
      - Kryterium unification "minimal variance": wybór metody — METHODOLOGICAL.
    """
    
    # ------------------------------------------------------------------------
    # Formuła: B1_SM (współczynniki 1-pętlowe Modelu Standardowego)
    # ------------------------------------------------------------------------
    register_formula(
        name="B1_SM (1-loop beta coefficients, SM)",
        module="numerical_rge_solver",
        expression="b_1 = 41/10, b_2 = -19/6, b_3 = -7",
        inputs=[
            Derivation(
                name="b_1 = 41/10",
                value=41.0/10.0,
                tag=DerivationTag.DERIVED,
                source="Standard Model RG equations (Machacek-S Vaughn 1983)",
                derivation="Zliczenie pól chiralnych (N_f=3) i wektorowych w SM",
                notes="Współczynnik dla U(1)_Y w konwencji SU(5)",
            ),
            Derivation(
                name="b_2 = -19/6",
                value=-19.0/6.0,
                tag=DerivationTag.DERIVED,
                source="Standard Model RG equations",
                derivation="Z SU(2)_L doublety + U(1) + 3 generacje",
            ),
            Derivation(
                name="b_3 = -7",
                value=-7.0,
                tag=DerivationTag.DERIVED,
                source="Standard Model RG equations",
                derivation="Z SU(3)_C: 3 generacje kwarków + kolorowe skalarne",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        notes="Współczynniki 1-pętlowe dla SM w konwencji GUT SU(5)/SO(10)",
    )

    # ------------------------------------------------------------------------
    # Formuła: B1_SUSY (współczynniki 1-pętlowe MSSM)
    # ------------------------------------------------------------------------
    register_formula(
        name="B1_SUSY (1-loop beta coefficients, MSSM)",
        module="numerical_rge_solver",
        expression="b_1 = 33/5, b_2 = 1, b_3 = -3",
        inputs=[
            Derivation(
                name="b_1 = 33/5",
                value=33.0/5.0,
                tag=DerivationTag.DERIVED,
                source="MSSM RG equations (Haber-Kane 1985)",
                derivation="Zliczenie chiralnych supermultipletów w MSSM",
            ),
            Derivation(
                name="b_2 = 1",
                value=1.0,
                tag=DerivationTag.DERIVED,
                source="MSSM RG equations",
                derivation="Z supermultipletów SU(2)_L",
            ),
            Derivation(
                name="b_3 = -3",
                value=-3.0,
                tag=DerivationTag.DERIVED,
                source="MSSM RG equations",
                derivation="Z supermultipletów SU(3)_C (kolorowych)",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        notes="Współczynniki 1-pętlowe dla MSSM/Split-SUSY",
    )

    # ------------------------------------------------------------------------
    # Formuła: B2_SM i B2_SUSY (macierze 2-pętlowe)
    # ------------------------------------------------------------------------
    register_formula(
        name="B2 (2-loop beta matrix, SM i MSSM)",
        module="numerical_rge_solver",
        expression="dg_i/dt = b_i g_i^3 + sum(B_{ij} g_j^2) g_i^3 / (16pi^2)^2",
        inputs=[
            Derivation(
                name="B2_SM[i,j]",
                value=np.array([[199/50, 27/10, 44/5],
                                [9/10, 35/6, 12],
                                [11/10, 27/2, -26]]),
                tag=DerivationTag.DERIVED,
                source="SM 2-loop RG (Machacek-S Vaughn 1983, Luo-Wang 2003)",
                derivation="Pętle z udziałem Yukawa i gauge z pełną zawartością SM",
                notes="3x3 macierz współczynników 2-pętlowych",
            ),
            Derivation(
                name="B2_SUSY[i,j]",
                value=np.array([[199/25, 27/5, 44/5],
                                [9/5, 25, 12],
                                [11/5, 9, 14]]),
                tag=DerivationTag.DERIVED,
                source="MSSM 2-loop RG (Pierce et al. 2003)",
                derivation="2-pętlowe w MSSM z supermultipletami i Yukawami",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        notes="Pozwala na dokładniejszą predykcję M_GUT",
    )

    # ------------------------------------------------------------------------
    # Formuła: g_Z (warunki początkowe przy M_Z)
    # ------------------------------------------------------------------------
    register_formula(
        name="g_Z (initial conditions at M_Z)",
        module="numerical_rge_solver",
        expression="g_1=0.462, g_2=0.652, g_3=1.221 at mu=M_Z=91.1876 GeV",
        inputs=[
            Derivation(
                name="M_Z (Z-boson mass)",
                value=91.1876,
                tag=DerivationTag.EXPERIMENTAL,
                source="PDG 2024",
                derivation="Zmierzona masa bozonu Z w LEP",
                uncertainty=0.0021,
            ),
            Derivation(
                name="g_1(M_Z)",
                value=0.462,
                tag=DerivationTag.EXPERIMENTAL,
                source="PDG 2024 (precyzyjne dopasowanie elektrosłabe)",
                derivation="g_1 = sqrt(5/3) * g_Y z alpha_em i sin^2 theta_W",
                uncertainty=0.003,
            ),
            Derivation(
                name="g_2(M_Z)",
                value=0.652,
                tag=DerivationTag.EXPERIMENTAL,
                source="PDG 2024",
                derivation="Z pomiaru M_W i G_F",
                uncertainty=0.001,
            ),
            Derivation(
                name="g_3(M_Z)",
                value=1.221,
                tag=DerivationTag.EXPERIMENTAL,
                source="PDG 2024",
                derivation="Z alpha_s(M_Z) = 0.1187 ± 0.0016",
                uncertainty=0.008,
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        notes="W konwencji GUT SU(5)/SO(10): g_1 = sqrt(5/3) g_Y",
    )

    # ------------------------------------------------------------------------
    # Formuła: M_SUSY threshold (próg Split-SUSY)
    # ------------------------------------------------------------------------
    register_formula(
        name="M_SUSY (Split-SUSY threshold)",
        module="numerical_rge_solver",
        expression="M_SUSY = 5000 GeV (default)",
        inputs=[
            Derivation(
                name="M_SUSY = 5000 GeV",
                value=5000.0,
                tag=DerivationTag.FIT,
                source="Remedium #1 (Spin(10) heksalogia) + limit LHC",
                derivation="Wybrane, by uniknąć wykluczenia przez LHC m_gluino>2.3 TeV",
                notes="Można zmieniać — im wyższe, tym większe m_gluino i dłuższe τ_p",
            ),
        ],
        output_tag=DerivationTag.FIT,
        notes="Wybrane jako remedium, nie wyprowadzone z Spin(10)",
    )

    # ------------------------------------------------------------------------
    # Formuła: Unification criterion (minimal variance)
    # ------------------------------------------------------------------------
    register_formula(
        name="M_GUT (unification scale, minimal variance method)",
        module="numerical_rge_solver",
        expression="M_GUT = argmin(mu > 10^14 GeV) Var(g_1, g_2, g_3)(mu)",
        inputs=[
            Derivation(
                name="mu_min = 10^14 GeV",
                value=1e14,
                tag=DerivationTag.METHODOLOGICAL,
                source="Wybór autora",
                derivation="Dolna granica poszukiwań (unifikacja musi być wysoko)",
                notes="Można zmieniać w analyze_unification()",
            ),
            Derivation(
                name="Var(g_i)(mu)",
                value="std(g_i)/mean(g_i)",
                tag=DerivationTag.METHODOLOGICAL,
                source="Wybór autora",
                derivation="Metoda minimalnej wariancji zamiast maximum likelihood",
                notes="Inne kryteria: chi^2 fit, F-test",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        notes="Metoda numeryczna — wynik zależy od kryterium, ale dla SM+SUSY ~ 2x10^16",
    )

    # ------------------------------------------------------------------------
    # Formuła: sin^2 theta_W at GUT (= 3/8)
    # ------------------------------------------------------------------------
    register_formula(
        name="sin^2 theta_W(M_GUT) = 3/8",
        module="numerical_rge_solver",
        expression="sin^2(theta_W) = g'^2 / (g'^2 + g^2) = 3/8 przy unifikacji",
        inputs=[
            Derivation(
                name="g_1, g_2 at M_GUT",
                value="równe przy unifikacji (g_1=g_2=g_3)",
                tag=DerivationTag.DERIVED,
                source="SO(10) embedding",
                derivation="W SO(10) wszystkie sprzężenia gauge zbiegają do jednego g_GUT",
            ),
            Derivation(
                name="konwencja g_1 = sqrt(5/3) g_Y",
                value=np.sqrt(5.0/3.0),
                tag=DerivationTag.STANDARD,
                source="Standard SU(5)/SO(10) normalization",
                derivation="Dopasowanie hiperładunku do GUT",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        notes="Klasyczna sygnatura SO(10) unifikacji",
    )


# ============================================================================
# KATALOG FORMUŁ — SPIN(10) ENGINE (PREDYKCJE)
# ============================================================================

def _catalog_spin10_engine_predictions():
    """
    Audyt formuł w Spin10Predictions (spin10_engine.py).
    Każda metoda predykcyjna jest opatrzona tagiem wyniku.
    """
    
    # ------------------------------------------------------------------------
    # Formuła: inflation_spectrum (n_s, r, alpha)
    # ------------------------------------------------------------------------
    register_formula(
        name="inflation_spectrum (n_s, r)",
        module="spin10_engine",
        expression="n_s = 1 - 2/N; r = 12*alpha/N^2",
        inputs=[
            Derivation(
                name="alpha_attractor = dim(Spin(10))/12 = 3.75",
                value=3.75,
                tag=DerivationTag.IDENTIFICATION,
                source="Postulat modelu (Publ. III)",
                derivation="Identyfikacja alpha z 1/12 wymiaru algebry Spin(10)",
                notes="Brak wyprowadzenia pierwszorzędnego — postulat",
            ),
            Derivation(
                name="N_efolds = 60",
                value=60,
                tag=DerivationTag.STANDARD,
                source="Standard inflation literature (Liddle-Lyth 2000)",
                derivation="Typowa wartość z rozwiązania problemu horyzontu/płaskości",
                notes="Dokładna wartość zależy od reheating temperature",
            ),
            Derivation(
                name="n_s = 1 - 2/N",
                value=lambda alpha, N: 1 - 2.0/N,
                tag=DerivationTag.DERIVED,
                source="Slow-roll α-attractor (Kallosh-Linde 2013)",
                derivation="Z rozwinięcia potencjału T-model/E-model w granicy dużego N",
            ),
            Derivation(
                name="r = 12*alpha/N^2",
                value=lambda alpha, N: 12*alpha/(N**2),
                tag=DerivationTag.DERIVED,
                source="Slow-roll α-attractor (Kallosh-Linde 2013)",
                derivation="Z drugiego parametru slow-roll epsilon",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        output_value=0.9667,
        output_uncertainty=0.001,
        notes="Wynik dla N=60, alpha=3.75: n_s=0.9667, r=0.0125",
    )

    # ------------------------------------------------------------------------
    # Formuła: three_generations_index (ind /D = 3)
    # ------------------------------------------------------------------------
    register_formula(
        name="three_generations_index (N_gen = 3)",
        module="spin10_engine",
        expression="N_gen = k_target - 1 = 4 - 1 = 3",
        inputs=[
            Derivation(
                name="k_target = 4",
                value=4,
                tag=DerivationTag.IDENTIFICATION,
                source="Wybór autora (Publ. Raport I)",
                derivation="Docelowy średni stopień grafu Barabasi-Albert",
                notes="Bez wyprowadzenia — można by argumentować za innymi wartościami",
            ),
            Derivation(
                name="ind(/D) = k_target - 1",
                value=3,
                tag=DerivationTag.TAUTOLOGY,
                source="Model postulate",
                derivation="Definicja — wynik wynika z definicji, nie z rachunku",
                notes="RECENZJA: prawdziwe wyprowadzenie Atiyah-Singer wymaga",
            ),
        ],
        output_tag=DerivationTag.TAUTOLOGY,
        output_value=3,
        notes="W obecnym kodzie wynik jest z definicji, nie z rachunku topologicznego. "
              "Prawdziwe wyprowadzenie wymagałoby konstrukcji operatora Diraca "
              "na konkretnej rozmaitości i obliczenia ind(/D) w sensie Atiyah-Singer.",
    )

    # ------------------------------------------------------------------------
    # Formuła: sgwb_spectrum
    # ------------------------------------------------------------------------
    register_formula(
        name="sgwb_spectrum (Omega_GW)",
        module="spin10_engine",
        expression="Omega_GW = Omega_inflation + Omega_GUT + Omega_bounce",
        inputs=[
            Derivation(
                name="Omega_inflation (α-att)",
                value="(Omega_r0/12) * r * A_s * (k/k_*)^(-r/8)",
                tag=DerivationTag.DERIVED,
                source="Inflationary GW spectrum (standard)",
                derivation="Z tensor perturbation power spectrum",
            ),
            Derivation(
                name="Omega_GUT (100 Hz shoulder)",
                value="1e-9 * Gauss(f, 100 Hz, 30 Hz)",
                tag=DerivationTag.FIT,
                source="Spin(10) heksalogia (Publ. V)",
                derivation="Gaussowski peak z ręcznie dobranymi parametrami",
                notes="Częstotliwość 100 Hz i sigma 30 Hz wybrane ręcznie",
            ),
            Derivation(
                name="Omega_bounce (1 mHz peak)",
                value="1e-7 * Gauss(f, 1 mHz, 0.3 mHz)",
                tag=DerivationTag.FIT,
                source="Spin(10) heksalogia (Publ. I + VI)",
                derivation="Gaussowski peak z Big Bounce",
                notes="Częstotliwość 1 mHz wybrana by pasować do LISA",
            ),
            Derivation(
                name="Omega_r0 (radiation density today)",
                value=9.2e-5,
                tag=DerivationTag.EXPERIMENTAL,
                source="Planck 2018",
                derivation="h^2 * Omega_r = 9.2e-5",
            ),
            Derivation(
                name="A_s (scalar amplitude)",
                value=2.10e-9,
                tag=DerivationTag.EXPERIMENTAL,
                source="Planck PR4",
                derivation="Pivot scale k_* = 0.05 Mpc^-1",
            ),
        ],
        output_tag=DerivationTag.FIT,
        output_value=5.18e-7,
        notes="Komponenty GUT i bounce są ręcznie dobrane do pożądanych "
              "częstotliwości; część inflation jest wyprowadzona z pierwszych zasad.",
    )

    # ------------------------------------------------------------------------
    # Formuła: f_NL_equilateral
    # ------------------------------------------------------------------------
    register_formula(
        name="f_NL_equilateral (CMB bispectrum)",
        module="spin10_engine",
        expression="f_NL^eq = N_gauge * phi_rms^2 * 0.1",
        inputs=[
            Derivation(
                name="N_gauge = dim(Spin(10)) = 45",
                value=45,
                tag=DerivationTag.IDENTIFICATION,
                source="Algebra Spin(10)",
                derivation="Wymiar reprezentacji adjointowej SO(10)",
            ),
            Derivation(
                name="phi_rms = 0.32",
                value=0.32,
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. IV",
                derivation="Ręcznie dobrane do zgodności z symulacjami sieciowymi",
                notes="Brak pierwszorzędnego wyprowadzenia",
            ),
            Derivation(
                name="factor = 0.1",
                value=0.1,
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. IV",
                derivation="Ręcznie dobrany współczynnik",
                notes="Prawdopodobnie ~ 1/(4 * constant z bispectrum calculation)",
            ),
        ],
        output_tag=DerivationTag.FIT,
        output_value=0.4608,  # Wartość z formuły: 45 * 0.32^2 * 0.1
        notes="⚠️ NIESPÓJNOŚĆ W KODZIE: formuła w spin10_engine.py:599-602 daje "
              "f_NL = 45 * 0.32^2 * 0.1 = 0.4608, podczas gdy w dokumentacji "
              "(TESTY-manifest.md, MANIFEST-konfrontacji.md, testy_eksperymentalne.py) "
              "deklarowane jest f_NL^eq = 14.5 lub 14.518. Różnica 32x. "
              "Trzy różne formuły w repo dają trzy różne wartości: "
              "  - spin10_engine.py: 0.4608 (45 * 0.32^2 * 0.1) "
              "  - predykcje_testowalne.py:228: 0.00305 ((Var_k/N)^2 * 1000) "
              "  - dokumentacja: 14.5/14.518 (hardcoded) "
              "Wymaga pilnej naprawy przez autora.",
    )

    # ------------------------------------------------------------------------
    # Formuła: axion_mass
    # ------------------------------------------------------------------------
    register_formula(
        name="axion_mass (Spin(10) axion)",
        module="spin10_engine",
        expression="m_a = 5.7e-2 eV * (10^10 GeV / f_a)",
        inputs=[
            Derivation(
                name="m_a formula (KSVZ-like)",
                value="m_a = (5.7e-2 eV) * (10^10 GeV / f_a)",
                tag=DerivationTag.STANDARD,
                source="Kim-Shifman-Vainshtein-Zakharov 1979 + Dine-Fischler-Srednicki 1981",
                derivation="Z instanton potential QCD axion",
            ),
            Derivation(
                name="f_a = M_GUT = 1e16 GeV (postulat)",
                value=1.0e16,
                tag=DerivationTag.IDENTIFICATION,
                source="Spin(10) Publ. V (zaktualizowane: canonical M_GUT=1e16)",
                derivation="Identyfikacja decay constant z M_GUT (postulat)",
                notes="Inne modele (KSVZ, DFSZ) mają f_a ~ 10^9-10^12 GeV. "
                      "Spin(10) używa canonical M_GUT = 1e16 → m_a = 57 neV",
            ),
            Derivation(
                name="m_a = 28.5 neV",
                value=28.5e-9,
                tag=DerivationTag.DERIVED,
                source="Standard axion formula",
                derivation="Z podstawienia f_a = 2e16 GeV",
            ),
            Derivation(
                name="Omega_h^2 axion (CDM relic)",
                value="0.12 * (f_a/1e12)^(7/6) * theta_req^2",
                tag=DerivationTag.DERIVED,
                source="Standard misalignment mechanism",
                derivation="Z relic density z misalign phase θ_i",
            ),
            Derivation(
                name="theta_req = 0.0031",
                value=0.0031,
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. V",
                derivation="Ręcznie dobrane do Omega_h^2 = 0.12",
                notes="Zależy od misalignment angle — wątpliwe dla tak dużych f_a",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        output_value=28.5e-9,
        notes="Wzór KSVZ jest standardowy, ale identyfikacja f_a = M_GUT "
              "jest postulatem modelu.",
    )

    # ------------------------------------------------------------------------
    # Formuła: proton_decay_branch
    # ------------------------------------------------------------------------
    register_formula(
        name="proton_decay (tau_p)",
        module="spin10_engine",
        expression="tau(e+pi0) = 1.4e36 * cos(Phi)^-4 * f_top^-2 [years]",
        inputs=[
            Derivation(
                name="tau_e_pi0_base = 1.4e36 yr",
                value=1.4e36,
                tag=DerivationTag.STANDARD,
                source="Babu-Bajc-Saad 2017 (minimal SUSY SO(10))",
                derivation="Z dim-6 proton decay operator w SUSY SO(10)",
                uncertainty=0.5e36,
            ),
            Derivation(
                name="cos(Phi) (Wilson loop avg)",
                value=0.688,
                tag=DerivationTag.MC_RESULT,
                source="Spin(10) Raport I",
                derivation="Wynik symulacji MC Metropolis-Hastings, N=150",
                uncertainty=0.01,
            ),
            Derivation(
                name="f_top = 1 + 0.5 * Var(k) = 1.131",
                value=1.131,
                tag=DerivationTag.IDENTIFICATION,
                source="Spin(10) Publ. I",
                derivation="Postulat: topologiczny czynnik z Var(k)",
                notes="Wyprowadzenie wymagałoby rachunku z koneksji Spin(10)",
            ),
            Derivation(
                name="exponent -4 (cos Phi)",
                value=-4,
                tag=DerivationTag.DERIVED,
                source="Dim-6 operator + matrix element",
                derivation="Z M_GUT^4 / m_p^5 scaling",
            ),
        ],
        output_tag=DerivationTag.DERIVED,
        output_value=4.0e36,
        notes="Formuła Babu-Bajc-Saad z poprawkami sieciowymi; SUSY wymagana "
              "dla M_GUT = 10^16 GeV. Bez SUSY tau byłoby za krótkie.",
    )

    # ------------------------------------------------------------------------
    # Formuła: baryon_asymmetry (combined channels)
    # ------------------------------------------------------------------------
    register_formula(
        name="baryon_asymmetry (eta_B)",
        module="spin10_engine",
        expression="eta_B = eta_B_torsja_ren + eta_B_res * F_3flavour",
        inputs=[
            Derivation(
                name="eta_B_torsja_bare = 4.5e-9",
                value=4.5e-9,
                tag=DerivationTag.DERIVED,
                source="Chiral anomaly formula",
                derivation="Z chiralnej anomalii + Pontryagin density w Spin(10)",
                notes="Ale 7x za dużo — renormalizacja w dół",
            ),
            Derivation(
                name="eta_B_torsja_ren (renorm.)",
                value="eta_B_torsja_bare * 0.02/11.38",
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. III",
                derivation="Ręczna renormalizacja Pontryagin density",
                notes="Subtraction scheme w UV — kontrowersyjne",
            ),
            Derivation(
                name="eta_B_res_bare = 1.43e-21",
                value=1.43e-21,
                tag=DerivationTag.DERIVED,
                source="Resonant leptogenesis (Pilaftsis-Unterdarfer 2003)",
                derivation="Z CP violation w resonant leptogenesis",
            ),
            Derivation(
                name="F_3flavour = 4.27e11",
                value=4.27e11,
                tag=DerivationTag.DERIVED,
                source="Pilaftsis-Unterdarfer 2004 + 3-flavour Boltzmann",
                derivation="Z 3-flavour Boltzmann enhancement factor",
                notes="Bardzo duży enhancement — wrażliwy na Yukawa renormalization",
            ),
            Derivation(
                name="Sacharow conditions",
                value="BAU, CP violation, out-of-equilibrium",
                tag=DerivationTag.STANDARD,
                source="Sacharow 1967",
                derivation="Trzy warunki konieczne do baryogenezy",
            ),
        ],
        output_tag=DerivationTag.FIT,
        output_value=6.0e-10,
        notes="Dwa kanały (torsja + leptogeneza) plus 3-flavour enhancement. "
              "Renormalizacja eta_B_torsja jest kontrowersyjna.",
    )

    # ------------------------------------------------------------------------
    # Formuła: weyl_anomaly (a_4)
    # ------------------------------------------------------------------------
    register_formula(
        name="weyl_anomaly (a_4)",
        module="spin10_engine",
        expression="a_4 = (1/16pi^2) * [<C^2>/120 - <R^2>/360]",
        inputs=[
            Derivation(
                name="a_4_bare = -6.2333",
                value=-6.2333,
                tag=DerivationTag.DERIVED,
                source="Seeley-DeWitt formula",
                derivation="Z wkład pól Spin(10) do trace anomaly",
                notes="Liczba ściśle określona przez multipletową zawartość",
            ),
            Derivation(
                name="N_hidden = 125 (chirals)",
                value=125,
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. VI (Remedium #3)",
                derivation="Ręcznie dobrane by a_4 = 0",
                notes="Brak wyprowadzenia — postulat",
            ),
            Derivation(
                name="a_4_per_hidden = 0.05",
                value=0.05,
                tag=DerivationTag.DERIVED,
                source="Seeley-DeWitt per chiral multiplet",
                derivation="Z wkładu jednego chiralnego supermultipletu",
            ),
        ],
        output_tag=DerivationTag.FIT,
        output_value=0.0,
        notes="a_4 = -6.2333 jest wyprowadzone, ale N_hidden = 125 to "
              "ręczne dopasowanie. Recenzent prosi o uzasadnienie 125.",
    )

    # ------------------------------------------------------------------------
    # Formuła: cosmological_constant
    # ------------------------------------------------------------------------
    register_formula(
        name="cosmological_constant (Lambda)",
        module="spin10_engine",
        expression="Lambda = Lambda_YM + Lambda_top + Lambda_anom + Lambda_SUSY (× CF_factor)",
        inputs=[
            Derivation(
                name="Lambda_YM = (3/4)(1 - cos(Phi))",
                value="(3/4)(1 - 0.688) = 0.234",
                tag=DerivationTag.DERIVED,
                source="Yang-Mills vacuum energy",
                derivation="Z wkładu YM do effective potential",
            ),
            Derivation(
                name="Lambda_top = Var(k)",
                value=0.262,
                tag=DerivationTag.IDENTIFICATION,
                source="Spin(10) Publ. VI",
                derivation="Postulat: Λ_top = Var(k) (topological defects)",
                notes="Wyprowadzenie wymagałoby rachunku z dyskretnej krzywizny",
            ),
            Derivation(
                name="Lambda_anom = 3.958e-4",
                value=3.958e-4,
                tag=DerivationTag.DERIVED,
                source="Conformal anomaly (a-theorem)",
                derivation="Z trace anomaly w 4 wymiarach",
            ),
            Derivation(
                name="Lambda_SUSY (1-loop CW)",
                value="Gamma_1loop / (16pi^2) * (M_SUSY/M_Pl)^4",
                tag=DerivationTag.DERIVED,
                source="Coleman-Weinberg 1-loop potential",
                derivation="Z 1-loop effective potential SUSY",
            ),
            Derivation(
                name="CF_factor = 2*CF - 1",
                value="2*0.738 - 1 = 0.476",
                tag=DerivationTag.IDENTIFICATION,
                source="Spin(10) Publ. I",
                derivation="Postulat: Lorentz reduction przez Causal Fraction",
                notes="Brak wyprowadzenia z Lagrangianu",
            ),
            Derivation(
                name="alpha_attractor_corr factor (1 - 0.1/alpha^2)",
                value="1 - 0.1/(3.75^2) = 0.993",
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. III",
                derivation="Ręcznie dobrany czynnik korekcyjny",
                notes="Współczynnik 0.1 nie ma wyprowadzenia",
            ),
        ],
        output_tag=DerivationTag.FIT,
        output_value=0.23,
        notes="Λ obliczone z 5 źródeł; dwa z nich (Lambda_top, CF_factor) to "
              "postulaty identyfikacyjne, jeden (alpha_attractor_corr) to fit. "
              "Porównanie z obserwowaną Λ ≈ 0.7 wymaga dodatkowej dyskusji.",
    )

    # ------------------------------------------------------------------------
    # Formuła: 5 remedies
    # ------------------------------------------------------------------------
    register_formula(
        name="remedies (5 kluczowych)",
        module="spin10_engine",
        expression="apply_all_remedies(M_SUSY=5 TeV, N_target=1e6)",
        inputs=[
            Derivation(
                name="Remedy 1: Split-SUSY M_SUSY=5 TeV",
                value="m_gluino = 2.5*0.85*5000 = 10.625 TeV",
                tag=DerivationTag.FIT,
                source="Arkani-Hamed et al. 2004 + LHC limit",
                derivation="Wybrane by uniknąć wykluczenia przez LHC",
            ),
            Derivation(
                name="Remedy 2: F_3flavour = 4.27e11",
                value=4.27e11,
                tag=DerivationTag.DERIVED,
                source="Pilaftsis-Unterdarfer 2004",
                derivation="Z 3-flavour Boltzmann enhancement",
                notes="To samo co w baryon_asymmetry",
            ),
            Derivation(
                name="Remedy 3: N_hidden = 125 chirals",
                value=125,
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. VI",
                derivation="Dobrane by anulować a_4",
            ),
            Derivation(
                name="Remedy 4-5: N_target = 1e6",
                value=1e6,
                tag=DerivationTag.FIT,
                source="Spin(10) Publ. VI",
                derivation="Wybrane by holografia > 99% i d_S: 2→4",
                notes="Nieosiągalne obliczeniowo na CPU — wymaga GPU",
            ),
        ],
        output_tag=DerivationTag.FIT,
        notes="Wszystkie 5 remedies zawierają znaczące komponenty FIT. "
              "Recenzent prosi o wyraźne oznaczenie tych założeń w README.",
    )


# ============================================================================
# GŁÓWNA FUNKCJA REJESTRACJI
# ============================================================================

def register_all_formulas(reset: bool = False) -> DerivationRegistry:
    """
    Rejestruje wszystkie formuły w globalnym rejestrze.
    Wywoływana przy starcie każdego modułu silnika lub z skryptu audytu.
    
    Args:
        reset: jeśli True, najpierw czyści rejestr (przydatne przy wielokrotnym
               wywołaniu, np. w testach). Domyślnie False — funkcja jest
               idempotentna: jeśli formuły już zarejestrowane (auto-register
               przy imporcie), nie próbuje ponownie.
    """
    registry = DerivationRegistry.instance()
    if reset:
        DerivationRegistry.reset()
        registry = DerivationRegistry.instance()
    
    # Idempotentność: jeśli już zarejestrowano jakąkolwiek formułę z naszego
    # katalogu, nie rób nic. (Auto-register przy imporcie o to dba.)
    if len(registry.all_formulas()) > 0:
        return registry
    
    _catalog_rge_solver()
    _catalog_spin10_engine_predictions()
    return registry


# Auto-rejestracja przy imporcie (z opcją wyłączenia) — idempotentna
_AUTO_REGISTER = True

def disable_auto_register():
    """Wyłącza auto-rejestrację (np. w testach)."""
    global _AUTO_REGISTER
    _AUTO_REGISTER = False

if _AUTO_REGISTER:
    try:
        register_all_formulas()
    except ValueError:
        # Już zarejestrowano — ignoruj (idempotentność)
        pass
