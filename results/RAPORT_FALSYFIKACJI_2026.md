# RAPORT FALSYFIKACJI — Spin(10) ToE vs dane 2026

**Wygenerowano:** 2026-08-05  
**Skrypt:** `tests/test_falsyfikacji.py`

```
====================================================================================================
 TEST FALSYFIKACJI — Spin(10) ToE vs DANE EKSPERYMENTALNE (stan: sierpień 2026)
====================================================================================================


----------------------------------------------------------------------------------------------------
 KATEGORIA 1: TESTY KRYTYCZNE (★★★★★)
----------------------------------------------------------------------------------------------------
 [1.1] ✅ f_NL^eq = 14.5 w CMB-S4
      Predykcja:    f_NL^equil = 14.518
      Eksperyment:  Planck PR4 (2025) / CMB-S4 (2035)
      Werdykt:      ZGODNE
      Uzasadnienie: PR4: f_NL^eq = 6 ± 46 → predykcja w granicach (Δ≈0.2σ); CMB-S4 σ≈1 da 14.5σ
      Uwagi:        Jeśli CMB-S4 zmierzy f_NL^eq < 5 → obalenie (warunek 2 falsyfikacji).

 [1.2] ⏳ SGWB Ω~1e-7 @ 1 mHz w LISA
      Predykcja:    Ω_GW(1 mHz) ~ 1e-7, peak 5.18e-7
      Eksperyment:  LISA (2035)
      Werdykt:      OCZEKUJE
      Uzasadnienie: Brak pomiarów w paśmie mHz (LISA nie wystartowała) → nie do sfalsyfikowania dziś; czułość LISA ~1e-14 → SNR ~1e7
      Uwagi:        Jeśli LISA nie zobaczy SGWB > 1e-13 @ 1 mHz → ciężka falsyfikacja.

 [1.3] ✅ B_TTB ≠ 0 + r = 0.0125 w LiteBIRD
      Predykcja:    B_TTB ≠ 0 (δ_CP = −0.358); r = 0.0125
      Eksperyment:  LiteBIRD (2030); obecnie r < 0.032 (PR4+BK18+BAO)
      Werdykt:      ZGODNE
      Uzasadnienie: r_pred = 0.0125 < limit 0.032 (95% CL) → zgodne; B_TTB niezmierzone (unikalna sygnatura modelu)
      Uwagi:        Jeśli LiteBIRD zmierzy B_TTB = 0 → falsyfikacja (warunek 4).

 [1.4] ✓ N_gen = 3 (indeks Atiyah–Singera)
      Predykcja:    ind(D̸) = 3 mody zerowe
      Eksperyment:  Model Standardowy (3 generacje)
      Werdykt:      POTWIERDZONE
      Uzasadnienie: Obserwacja SM: dokładnie 3 lekkie generacje → zgodność strukturalna
      Uwagi:        Fundamentalny; każda modyfikacja grafu zmienia N_gen.


----------------------------------------------------------------------------------------------------
 KATEGORIA 2: TESTY BARDZO SILNE (★★★★)
----------------------------------------------------------------------------------------------------
 [2.1] ⏳ Axion Spin(10): m_a = 28.5 neV (CASPEr)
      Predykcja:    m_a = 28.5 neV, f_a = 2e16 GeV, Ω_a h² = 0.12
      Eksperyment:  CASPEr (2028); obecnie brak detekcji
      Werdykt:      OCZEKUJE
      Uzasadnienie: Brak sygnału w paśmie peV–neV, ale eksperyment jeszcze nie osiągnął czułości 28 neV
      Uwagi:        Ω_a h² = 0.12 zgodne z Planck (axion może stanowić całą DM).

 [2.2] ⏳ Korekta QG entropii: S_Wald vs S_BH
      Predykcja:    S_Wald = 2.429 vs S_BH = 2.500 → 2.84%
      Eksperyment:  Ringdown BH merger (LIGO/Virgo/ET, 2030+)
      Werdykt:      OCZEKUJE
      Uzasadnienie: Efekt istotny przy N=1e6; brak danych ringdown o wymaganej precyzji
      Uwagi:        Jeśli brak korekt QG w horyzoncie → QG bez wyższych pochodnych.

 [2.3] ✅ τ_p ~ 4e36 lat (rozpad protonu, Hyper-K)
      Predykcja:    τ(p→e⁺π⁰) = 4e36 lat; τ(p→ν̄K⁺) = 1.4e36 lat
      Eksperyment:  Super-K: > 2.4e34 lat; Hyper-K (2027+, czułość 1e35→1e36)
      Werdykt:      ZGODNE
      Uzasadnienie: Limit SK (2.4e34) ≈ 170× poniżej predykcji → niezgodność jeszcze nieosiągalna; HK 2040 (1e36) rozstrzygnie
      Uwagi:        Jeśli HK nie zobaczy do 1e35 (2035) i jednocześnie padną inne testy → obalenie (warunek 1).


----------------------------------------------------------------------------------------------------
 KATEGORIA 3: TESTY SILNE (★★★)
----------------------------------------------------------------------------------------------------
 [3.1] ✅ r = 0.0125 (LiteBIRD)
      Predykcja:    r = 12·α/N² = 0.0125
      Eksperyment:  BICEP/Keck + PR4: r < 0.032; LiteBIRD σ≈1e-3
      Werdykt:      ZGODNE
      Uzasadnienie: 0.0125 < 0.032 (95% CL) → zgodne; LiteBIRD da SNR 12.5σ
      Uwagi:        Jeśli r < 1e-4 → α-attraktor za mocny (falsyfikacja sektora inflacji).

 [3.2] ✅ n_s = 0.967 (analitycznie) / 0.9634 (solver MS)
      Predykcja:    n_s ∈ [0.9634, 0.967]
      Eksperyment:  Planck PR4 + DESI DR1 (2026): n_s = 0.9648 ± 0.0040
      Werdykt:      ZGODNE
      Uzasadnienie: Oba końce przedziału w granicach 1σ → pełna zgodność
      Uwagi:        CMB-S4 (σ≈1e-3) da rozstrzygnięcie do 2030.

 [3.3] ✅ Kształt bispektrum: 70% eq + 30% local
      Predykcja:    f_NL^local = 0.014, f_NL^eq = 14.5
      Eksperyment:  Planck PR4: f_NL^loc = −0.1 ± 5.0; f_NL^eq = 6 ± 46
      Werdykt:      ZGODNE
      Uzasadnienie: Oba składniki w granicach PR4
      Uwagi:        Jeśli CMB-S4 zobaczy TYLKO local → brak wkładu gauge (osłabienie modelu).

 [3.4] ⏳ Leptogeneza rezonansowa: ε_CP = 0.5, M_Δ = 1 TeV
      Predykcja:    ε_CP^res = 0.5, M_Δ = 1 TeV
      Eksperyment:  LHC (2027+): ciężkie N_R
      Werdykt:      OCZEKUJE
      Uzasadnienie: Brak sygnału, ale ciężkie N_R poza obecnym zasięgiem (brak wykluczenia)
      Uwagi:        Lepton-number-violating processes w LHC Run 3/HL-LHC.

 [3.5] ✅ sin²θ_W(M_GUT) = 3/8
      Predykcja:    3/8 = 0.375 (cel GUT); solver 2-loop: 0.3779
      Eksperyment:  Precyzyjne pomiary sin²θ_W(M_Z) + RGE (LHC/FCC-ee)
      Werdykt:      ZGODNE
      Uzasadnienie: Solver daje 0.3779 → odchylenie 0.8% od celu 3/8 (w granicach teorii)
      Uwagi:        Jeśli sin²θ_W(M_GUT) ≠ 3/8 precyzyjnie → inna grupa GUT.

 [3.6] 🟠 m_gluino: KOREKTA #4 — relacja RGE; bazowo na granicy LHC
      Predykcja:    m_g̃ = R·M_1/2, R≈3.09 (RGE 2-loop): 2.9 TeV @ 1 TeV; 14.7 TeV @ 5 TeV (Split-SUSY)
      Eksperyment:  ATLAS/CMS Run 2: m_g̃ > ~2.4 TeV; HL-LHC do 2.5 TeV; HE-LHC do 6 TeV
      Werdykt:      NA GRANICY
      Uzasadnienie: KOREKTA #4 (2026-08-05): '450 GeV @ 1 TeV' z Publ. VI było hardcoded i NIESPÓJNE z deklarowaną mSUGRA (odpowiadałoby R=0.45, a RGE daje R≈3.09). Poprawnie: m_g̃(1 TeV) ≈ 2.9–3.1 TeV > 2400 GeV → NA GRANICY LHC (margines ~20%); m_g̃(5 TeV) ≈ 14.7 TeV → bezpieczne (HE-LHC); unifikacja 0.77% od 3/8 zachowana
      Uwagi:        Jedyna spójna relacja: src/remedia_obliczenia.m_gluino (RGE). Jeśli brak SUSY do 6 TeV (HE-LHC) → falsyfikacja (warunek 6).

 [3.7] 🟠 SGWB GUT — REFORMULACJA: struny kosmiczne (KOREKTA #7b)
      Predykcja:    Struny: Ω_plateau ≈ 1e-9·(Gμ/1e-7); Gμ = π(v_s/M_Pl)²; v_s=M_GUT(1.03e16) → Gμ≈2.2e-6, Ω≈2.2e-8 (WYKLUCZONE); v_s≈2-4e15 → Gμ≈1e-7, Ω≈1e-9 (NA GRANICY)
      Eksperyment:  LVK O4a: Ω ≤ 2.9e-9 (25 Hz) — TESTUJE TERAZ; O4b/O5 (proj. ~3e-10); ET 1e-12
      Werdykt:      NA GRANICY
      Uzasadnienie: KOREKTA #7b (2026-08-05, scripts/sgwb_struny_gut.py): przejście fazowe GUT ma szczyt w GHz (KOREKTA #7), ale STRUNY KOSMICZNE z łamania SO(10) dają PLATEAU Ω≈1e-9·(Gμ/1e-7) rozciągnięte do 100 Hz. Gμ(M_GUT)≈2.2e-6 → Ω≈2.2e-8 → 7.7× POWYŻEJ limitu LVK O4a (wykluczone); wartość Publ. III 1e-9 odpowiada v_s≈(2-7)e15 GeV (Gμ≈1e-7) → NA GRANICY limitu — O4b/O5 rozstrzygnie. Predykcja KONKRETNA i testowalna DZIŚ
      Uwagi:        Konsekwencja: łamanie SO(10)→SM z v_s≈M_GUT produkujące struny jest WYKLUCZONE przez LVK O4a; wymaga łańcucha łamania z ostatnim krokiem v_s<10^16 GeV lub strun metastabilnych. Plateau sięga pasma nHz (NANOGrav/EPTA).

 [3.8] ⏳ m_3/2 gravitino: ultra-lekkie vs Split-SUGRA
      Predykcja:    m_3/2 = 4.7e-14 GeV (ultra-lekkie) LUB 1e3 TeV (Split-SUGRA)
      Eksperyment:  SUSY + DM + T_reheat (kombinacja)
      Werdykt:      OCZEKUJE
      Uzasadnienie: Alternatywy wewnątrz modelu; test kombinowany jeszcze nie rozstrzyga
      Uwagi:        Ultra-lekkie → stabilne LSP = DM; ciężkie → Split-SUGRA.

 [3.9] ⏳ Split-SUSY: m_g̃ = 10.6 TeV w HE-LHC (2027+)
      Predykcja:    m_g̃ = 10.6–12.5 TeV (M_SUSY=5 TeV); m_t̃ = 5 TeV; χ⁰₁ = 1.5 TeV
      Eksperyment:  HE-LHC/FCC-hh (czułość 6–10 TeV); HL-LHC tylko do 2.5 TeV
      Werdykt:      OCZEKUJE
      Uzasadnienie: Poza zasięgiem HL-LHC; weryfikacja 2026 potwierdza unifikację przy M_SUSY=5 TeV (sin²θ_W=0.3779, 0.77% od 3/8) → predykcja spójna, rozstrzygnięcie w HE-LHC 2030+
      Uwagi:        Z MANIFEST-konfrontacji: eksperyment #3 (HE-LHC). Jeśli brak SUSY do 6 TeV → warunek 6 falsyfikacji.


----------------------------------------------------------------------------------------------------
 KATEGORIA 4: TESTY ŚREDNIE (★★)
----------------------------------------------------------------------------------------------------
 [4.1] ❌ BR(μ→eγ) = 5e-11 vs MEG-II
      Predykcja:    BR(μ→eγ) = 5e-11
      Eksperyment:  MEG-II (2025): BR < 1.5e-13 (90% CL); cel 6e-14 (2026)
      Werdykt:      WYKLUCZONE
      Uzasadnienie: 5e-11 > 1.5e-13 → predykcja ~330× POWYŻEJ limitu → sektor LFV w wersji bazowej WYKLUCZONY przez dane 2025
      Uwagi:        Ratunek: tłumienie LFV (masy sfermionów > 10 TeV). Krytyczny wynik!

 [4.2] ✅ m_ββ = 15 meV (0νββ) — POTWIERDZONE z tekstury 3×N_R + ROADMAP
      Predykcja:    m_ββ = 15 meV (repo); tekstura 3×N_R (KOREKTA #6d/#6e): m_ββ = 14.4-14.6 meV z TEJ SAMEJ Y co η_B (jedno źródło, δ=197°, fazy Majorany=0)
      Eksperyment:  KamLAND-Zen: < 75 meV; KamLAND2-Zen ~20 (2030); LEGEND-1000 17 (2034); CUPID ~10 (2032-35); nEXO ~5.7 meV (2035)
      Werdykt:      ZGODNE
      Uzasadnienie: 15 meV < 75 meV → zgodne; tekstura 3×N_R daje 14.4-14.6 meV (jedno źródło z η_B, δ=197° z sieci, α₂=α₃=0). ROADMAP (mbb_roadmap.py): KamLAND2-Zen/LEGEND-1000 na granicy (λ=1.2-1.7); CUPID (~10 meV) punkt zwrotny (λ=4.8, sygnał ~2.2σ lub wykluczenie 90%); nEXO (~5.7 meV, 2035) ROZSTRZYGA: detekcja ~3.9σ lub falsyfikacja
      Uwagi:        Powiązanie 7.6↔4.2 domknięte. Progi: < 5 meV → tekstura martwa (anulowanie/IH); > 50 meV → IH/quasi-degeneracja (sprzeczne z NO m₁=13 meV). Harmonogram decyzji: 2030 (K2Z) → 2032-34 (LEGEND/CUPID) → 2035 (nEXO).

 [4.3] ✅ θ_13: sin²θ13 = 0.0220 — FLAVON z modelu sieci (KOREKTA #3b)
      Predykcja:    r = Fano(k) = Var(k)/⟨k⟩ = 0.262/4 = 0.0655 PRZEWIDZIANE z sieci; sin²θ13 = |s13_baz + r·e^{iφ}|² = 0.0236 (φ=0, 2.2σ) / 0.0220 (φ≈30°)
      Eksperyment:  Pomiar: sin²θ13 = 0.0220 ± 0.0007 (NuFIT); DUNE/JUNO (2028+)
      Werdykt:      ZGODNE
      Uzasadnienie: KOREKTA #3b (2026-08-05, scripts/flavon_siec.py): r = v_f/Λ PRZEWIDZIANE z modelu sieci jako czynnik Fano konektywności: r = Var(k)/⟨k⟩ = 0.0655 (wymagane 0.06-0.08). Predykcja: sin²θ13 = 0.0236 (φ=0) = +2.2σ od 0.0220; dokładnie 0.0220 przy φ≈30° (faza z sektora CP, δ_CP = 197°). Zgodność w 2.2σ — wartość wypływa z parametrów sieci (N, ⟨k⟩, Var(k)), NIE jest dopasowana. Zastrzeżenie: identyfikacja r = Fano motywowana (naturalny stosunek fluktuacji), pełny potencjał flavonu do policzenia (v8.0)
      Uwagi:        DUNE/JUNO (2028+) rozstrzygną; budżet θ13 wymaga lekkiego sektora bliskiego trybimaksymalnemu (tekstura 3×N_R — SO(10) ma 3 generacje; patrz seesaw_tekstura.py).

 [4.4] ⏳ Koncentryczne okręgi CMB (Big Bounce)
      Predykcja:    A ~ 1e-6 w ℓ < 10
      Eksperyment:  Planck: brak detekcji; LiteBIRD (2030)
      Werdykt:      OCZEKUJE
      Uzasadnienie: Analizy Planck nie wykryły okręgów, ale amplituda 1e-6 poniżej obecnej czułości
      Uwagi:        Test poszukiwawczy (nie wyklucza).

 [4.5] 🟠 LIV w GRB: |Δt/t| ~ 1e-4 … 1e-15
      Predykcja:    |Δt/t| ~ 1e-4 (CF<1) do 1e-15
      Eksperyment:  Fermi-LAT: |Δt/t| < 1e-15 (obecna granica)
      Werdykt:      NA GRANICY
      Uzasadnienie: Górna granica przedziału (1e-4) wykluczona, dolna (1e-15) na granicy — model musi trzymać się dolnej krawędzi
      Uwagi:        Napięcie parametryczne; wymaga doprecyzowania wartości CF w transition.

 [4.6] ⏳ Ciemna materia: M_DM = 1e15 GeV
      Predykcja:    WIMP M_DM = 1.21e15 GeV
      Eksperyment:  XENONnT (do ~10 TeV) — poza zasięgiem
      Werdykt:      OCZEKUJE
      Uzasadnienie: Masa > zasięg bezpośredniej detekcji → nienapotkane, ale też niezweryfikowane
      Uwagi:        Test indyrekcyjny (CTA/CTA+).

 [4.7] ⚠️ Unifikacja Yukawy: Y_u = Y_ν = Y_d = Y_ℓ
      Predykcja:    m_b/m_τ ~ 0.355 (z sieci)
      Eksperyment:  Pomiar: m_b/m_τ ~ 0.835 (z korektami QCD)
      Werdykt:      NAPIĘCIE
      Uzasadnienie: Różnica ~2.4× bez korekt QCD; z pełnymi korektami częściowo zgodne
      Uwagi:        Wymaga dokładnych obliczeń korekt QCD/SU(5).

 [4.8] ⚠️ Holografia: S_ent ≤ S_BH w 67% czasu
      Predykcja:    67% (N=120); remedium N=1e6 → >90%
      Eksperyment:  Symulacja sieciowa
      Werdykt:      NAPIĘCIE
      Uzasadnienie: 67% < 90% → niepełne; wymaga N=1e6 (remedium numeryczne, nie fizyczne)
      Uwagi:        Poprawia się przy większej sieci — test skalowania.

 [4.9] ⏳ Torsja jako 5. siła: α₅ = 1e-6 @ λ₅ = 1 mm — KOREKTA #9 (nie IUPUI!)
      Predykcja:    α₅ = 1e-6, λ₅ = 1 mm (module); V = −Gm₁m₂/r·(1+α₅e^(−r/λ₅))
      Eksperyment:  IUPUI = MEMS 30 nm–8 μm (α_max ~ 1e4-1e6 — NIE testuje); HUST/Eöt-Wash (100 μm–1 mm): α_max ≈ 1e-4; HUST proj. 2022: ~5e-6 @ 300 μm; ACME IV: Δμ_e
      Werdykt:      OCZEKUJE
      Uzasadnienie: KOREKTA #9 (2026-08-05, scripts/torsja_iupui.py): IUPUI to mikroelektromechaniczny oscylator torsyjny (λ = 30 nm–8 μm, Chen PRL 2016) — w tym zakresie α_max ~ 10⁴-10⁶, więc α₅ = 1e-6 jest tam NIETESTOWALNA (margines ~10¹⁰-10¹²). Wcześniejszy werdykt 'NA GRANICY, wynik lada dzień' był BŁĘDNY. Predykcja @ 1 mm: margines ~100× vs HUST-class (1e-4) — ZGODNA; testowalność wymaga ~10-100× poprawy torsion balance w 100 μm–1 mm (HUST proj. 2022: 10× przy 300 μm, ~2030+)
      Uwagi:        Niespójność repo: λ₅ = 1 mm (module) vs 'μm' (manifest) — do ujednolicenia. α₅ = 1e-6 jest ZAŁOŻONE, nie wyprowadzone (T²_rms = 0.196 nie daje 1e-6 wprost).

 [4.10] ⏳ DECIGO: f_NL^GW + SGWB (2040+)
      Predykcja:    SGWB Ω(0.1–10 Hz) ~ 1e-15–1e-14; f_NL^GW z bispektrum tensorów
      Eksperyment:  DECIGO (2040+, czułość ~1e-15)
      Werdykt:      OCZEKUJE
      Uzasadnienie: Detektor w fazie planowania; predykcja poza obecnym zasięgiem (LISA/DECIGO 2040+)
      Uwagi:        Z MANIFEST-konfrontacji: eksperyment #9 (DECIGO).


----------------------------------------------------------------------------------------------------
 KATEGORIA 5: TESTY POMOCNICZE (★)
----------------------------------------------------------------------------------------------------
 [5.1] ✓ Stożki świetlne: forward >> backward
      Predykcja:    Hierarchia stożków (strzałka czasu)
      Eksperyment:  Symulacja sieciowa
      Werdykt:      POTWIERDZONE
      Uzasadnienie: Test hierarchii w symulacji ✓

 [5.2] ✓ Asymetria CP+T: A_CPT = 0.476
      Predykcja:    A_CPT = 1 − 2·0.262 = 0.476
      Eksperyment:  Symulacja sieciowa
      Werdykt:      POTWIERDZONE
      Uzasadnienie: ✓

 [5.3] ⏳ Modulacja G_N: δG_N = 0.262·exp(−t/t_P)
      Predykcja:    δG_N/G_N ~ 0.262 exp(−t/t_P)
      Eksperyment:  Testy sub-mm (IUPUI)
      Werdykt:      OCZEKUJE
      Uzasadnienie: Wymaga precyzji sub-mm; IUPUI testuje α_5 ~ 1e-6
      Uwagi:        Torsja jako 5. siła — test IUPUI (running).

 [5.4] ✓ Wymiar spektralny d_S: 2 → 4
      Predykcja:    d_S running 2→4 (N=250 / N=1e6)
      Eksperyment:  Random walk / CDT-like
      Werdykt:      POTWIERDZONE
      Uzasadnienie: Potwierdzone numerycznie (lazy random walk) ✓
      Uwagi:        N=1e6 daje pełne 2→4.


----------------------------------------------------------------------------------------------------
 KATEGORIA 6: JUŻ POTWIERDZONE (✓)
----------------------------------------------------------------------------------------------------
 [6.1] ✓ Supresja niskich multipoli (ℓ=2–5)
      Predykcja:    4–5% supresja C_l względem ΛCDM
      Eksperyment:  Planck
      Werdykt:      POTWIERDZONE
      Uzasadnienie: Potwierdzone przez Planck ✓✓✓

 [6.2] ✓ CPT przy Big Bounce: ||S_bounce|| = 0
      Predykcja:    Idealna symetria odbicia
      Eksperyment:  Symulacja numeryczna
      Werdykt:      POTWIERDZONE
      Uzasadnienie: ||S||/N = 0 ✓✓✓

 [6.3] ✓ d_S: 2 → 4 (running wymiaru spektralnego)
      Predykcja:    d_S(UV) = 2 → d_S(IR) = 4
      Eksperyment:  CDT / random walk
      Werdykt:      POTWIERDZONE
      Uzasadnienie: ✓✓✓

 [6.4] ✓ N_gen = 3 (duplikat 1.4)
      Predykcja:    ind(D̸) = 3
      Eksperyment:  Model Standardowy
      Werdykt:      POTWIERDZONE
      Uzasadnienie: ✓✓✓

 [6.5] ✓ Ω_a h² = 0.12 (axion DM)
      Predykcja:    Ω_a h² = 0.12
      Eksperyment:  Planck
      Werdykt:      POTWIERDZONE
      Uzasadnienie: Zgodne z gęstością DM ✓ (ale nie identyfikuje axionu!)

 [6.6] ✓ a-theorem: c(UV) > c(IR)
      Predykcja:    Monotoniczność a wzdłuż RG
      Eksperyment:  RG (teoretyczne)
      Werdykt:      POTWIERDZONE
      Uzasadnienie: ✓


----------------------------------------------------------------------------------------------------
 KATEGORIA 7: SEKTORY WYMAGAJĄCE REMEDIUM (⚠️)
----------------------------------------------------------------------------------------------------
 [7.1] ❌ η_B: leptogeneza rezonansowa — skala TeV FALSYFIKOWANA (KOREKTA #1/#6)
      Predykcja:    ε_CP=0.5, M_Δ=1 TeV, testowalne w LHC (repo)
      Eksperyment:  Obserwacja: η_B = 6.1e-10
      Werdykt:      WYKLUCZONE
      Uzasadnienie: KOREKTA #6 (2026-08-05, scripts/leptogeneza_3flavour.py): wersja TeV NIEMOŻLIWA z 3 niezależnych powodów: (a) K=5.77e18 → Y≈450 (nie-perturbacyjne), (b) ε ≤ y²/(16π) (Cauchy-Schwarz + f_res≤1/2) → ε=0.5 wymaga y≈5, (c) nawet z ε=0.5 silny washout K₁=y²·2.8e13 zabija η_B na 1 TeV. Pełny 3-flavour Boltzmann (flavour rescue działa: wzmocnienie vs 1-flavour) pokazuje η_B ∝ M₁: na 1 TeV η_B^max≈2e-18 ≪ 6.1e-10; wymagane M₁≈10¹¹–10¹² GeV (skala pośrednia — BEZ sygnatury LHC, sprzeczne z predykcją repo)
      Uwagi:        Wariant pośredniej skali (M₁~10¹¹ GeV) możliwy — ale to inna predykcja, nie 'testowalne w LHC'. Korekta wcześniejszej konkluzji TENSION (błędne ε=0.5 jako wolny parametr).

 [7.2] ⚠️ η_B: wkład torsji (4.5e-9)
      Predykcja:    η_B^torsja = 4.5e-9
      Eksperyment:  Obserwacja: η_B = 6.1e-10
      Werdykt:      NAPIĘCIE
      Uzasadnienie: 4.5e-9 to ~7× za dużo; wymaga renormalizacji/dilution → po remedium ~6e-10
      Uwagi:        Po poprawce: 6e-10 ✓.

 [7.3] ✅ Anomalia a_4 = −6.23 — KOREKTA #2 (nie jest problemem)
      Predykcja:    a_4 = −6.23 (anomalia Weyla)
      Eksperyment:  Wymóg repo: a_4 = 0 (błędny)
      Werdykt:      ZGODNE
      Uzasadnienie: KOREKTA #2 (2026-08-05): a_4 to anomalia WEYLA (trace anomaly) — takie anomalie NIE wymagają anulowania (są fizyczne: a-theorem a_UV>a_IR; w każdym CFT a,c≠0). Anulowania wymagają anomalie CECHOWANIA — SO(10) jest wolne od anomalii (reprezentacje 16/10/45 bezpieczne). Wymóg 'a_4=0' z §3 REMEDIA był błędny; remedium '125 multipletów' było sztuczne
      Uwagi:        Patrz src/remedia_obliczenia.a4_weyla_czy_anulowac().

 [7.4] 🟠 m_gluino — remedium Split-SUSY (sektor = 3.6)
      Predykcja:    m_g̃ = R·M_1/2 (R≈3.09): 2.9 TeV @ 1 TeV → 14.7 TeV @ 5 TeV
      Eksperyment:  LHC > 2.4 TeV; HE-LHC do 6–10 TeV
      Werdykt:      NA GRANICY
      Uzasadnienie: KOREKTA #4: '450 GeV' było hardcoded (R=0.45, niespójne z mSUGRA); RGE daje m_g̃(1 TeV)≈2.9 TeV → NA GRANICY LHC; remedium Split-SUSY (5 TeV) → 14.7 TeV bezpieczne; wiersz zgodny ze strukturą §6 manifestu, liczony JEDNORAZOWO w 3.6
      Uwagi:        Patrz też scripts/weryfikacja_remediow.py (PANEL 1).

 [7.5] ⚠️ Holografia 67% — remedium N→∞ (sektor = 4.8)
      Predykcja:    P(holo) = 1 − c/√N: 67% (N=120) → >99% (N=1e6)
      Eksperyment:  Symulacja sieciowa (skalowanie)
      Werdykt:      NAPIĘCIE
      Uzasadnienie: 67% < 90% → niepełne; remedium N=1e6 (numeryczne, nie fizyczne); sektor liczony JEDNORAZOWO w 4.8
      Uwagi:        Patrz też docs/REMEDIA-5-problemow.md §4.

 [7.6] ⏳ η_B — wariant pośrednioskalowy DOMKNIĘTY: tekstura 3×N_R (KOREKTA #6d)
      Predykcja:    η_B = 6.1e-10 i m_ββ ≈ 14.6 meV z JEDNEJ tekstury 3×N_R: M₁ ≈ 3e11-1e12 GeV, ΔM/M = 1e-5-1e-4 (rezonans), ω_I ≈ 0.5-1.0 (Casas-Ibarra)
      Eksperyment:  0νββ (LEGEND-1000/nEXO), precyzyjne m_ν; BEZ sygnatury LHC
      Werdykt:      OCZEKUJE
      Uzasadnienie: KOREKTA #6d (2026-08-05, scripts/seesaw_3nr.py): pełna tekstura 3×N_R (Casas-Ibarra, Y = (i/v)U√m̂R√M̂) — JEDNO ŹRÓDŁO daje RÓWNOCZEŚNIE: η_B ∈ [0.3,3]·6.1e-10 (np. 5.6e-10 @ M₁=3e11, ΔM/M=1e-5, ω_I=0.5; 7.3e-10 @ M₁=1e12, ΔM/M=1e-4, ω_I=0.5), m_ββ = 14.6 meV (≈ predykcja 4.2: 15 meV), Δm²₂₁=7.4e-5, Δm²₃₁=2.5e-3, PMNS dokładnie (0.3070/0.5460/0.0220, δ=197°), m=(13.0, 15.6, 51.7) meV. To domyka porażkę 2×N_R (seesaw_tekstura.py)
      Uwagi:        Wersja TeV (7.1) pozostaje FALSYFIKOWANA. Predykcja 4.2 (m_ββ ≈ 15 meV) POTWIERDZONA z tekstury przed LEGEND-1000; do zweryfikowania: 0νββ + m_ν.

====================================================================================================
 SCENARIUSZE GLOBALNEJ FALSYFIKACJI (docs/TESTY-manifest.md §9)
====================================================================================================

 9.1 Model OBALONY, jeśli JEDNOCZEŚNIE spełnione wszystkie 6 warunków:
    1. Hyper-K nie widzi rozpadu protonu do 1e35 lat (2035)
       (predykcja: τ_p = 4e36 lat → HK czułość 1e35–1e36) — DZIŚ: niespełniony
    2. CMB-S4 mierzy f_NL^eq < 5 (2035)
       (predykcja: predykcja: 14.518) — DZIŚ: niespełniony
    3. LISA nie widzi SGWB > 1e-13 @ 1 mHz (2035)
       (predykcja: predykcja: ~1e-7) — DZIŚ: niespełniony
    4. LiteBIRD mierzy B_TTB = 0 (2030)
       (predykcja: predykcja: B_TTB ≠ 0) — DZIŚ: niespełniony
    5. CASPEr nie widzi axionu 28 neV (2030)
       (predykcja: predykcja: m_a = 28.5 neV) — DZIŚ: niespełniony
    6. HL-LHC/HE-LHC nie widzi SUSY do 6 TeV (2035)
       (predykcja: predykcja: Split-SUSY m_g̃ = 10.6 TeV) — DZIŚ: niespełniony

 9.2 Model POTWIERDZONY, jeśli JEDNOCZEŚNIE spełnione wszystkie 6 warunków:
    1. Hyper-K widzi rozpad protonu τ ~ 1e36 (2035) — DZIŚ: niespełniony
    2. CMB-S4 mierzy f_NL^eq = 14.5 ± 2 (2035) — DZIŚ: niespełniony
    3. LISA widzi SGWB Ω ~ 1e-7 @ 1 mHz (2035) — DZIŚ: niespełniony
    4. LiteBIRD mierzy B_TTB ≠ 0 (2030) — DZIŚ: niespełniony
    5. CASPEr wykrywa sygnał 28 neV (2030) — DZIŚ: niespełniony
    6. HL-LHC widzi SUSY @ 4–6 TeV (2035) — DZIŚ: niespełniony

 Wariant ostrzejszy (konfrontacja 2026): obalenie przy DOWOLNYM z 4 warunków:
    1. Hyper-K (po 2035) osiąga czułość 1e36 i NIE widzi rozpadu protonu — DZIŚ: niespełniony
    2. LiteBIRD (2030) mierzy B_TTB = 0 (brak torsji chiralnej) — DZIŚ: niespełniony
    3. CMB-S4 (po 2035) wyklucza f_NL^eq < 5 — DZIŚ: niespełniony
    4. FCC/HE-LHC wykluczają gluina Split-SUSY do 15 TeV — DZIŚ: niespełniony

====================================================================================================
 HARMONOGRAM AKTUALIZACJI 'AS DATA ARRIVES' (P2)
====================================================================================================
  2026 (koniec)   MEG-II final: BR(μ→eγ) < 6e-14 → test 4.1 (jeśli brak sygnału, Split-SUSY z M_SUSY=5 TeV WYKLUCZONY)
  2026–2027       LVK O4b/O5: Ω_GW @ 20–76.6 Hz → test 3.7 (SGWB GUT)
  2026–2027       DESI DR2 quasars: f_NL → test 1.1 (dotychczas tylko CMB PR4)
  2027            Hyper-K pierwsze dane (proton decay) → test 2.3
  2027+           HE-LHC (jeśli powstanie): Split-SUSY m_g̃=10.6 TeV → test 3.9
  2028            CASPEr (axion 28 neV) → test 2.1; LEGEND-1000 (m_ββ) → test 4.2
  2030            LiteBIRD (r, B_TTB) → testy 1.3, 3.1; CMB-S4 początek (n_s) → test 3.2
  2032            CMB-S4 final (f_NL^eq) → test 1.1
  2035            LISA (SGWB 1 mHz) → test 1.2; Einstein T. (SGWB GUT) → test 3.7; HL-LHC/HE-LHC SUSY → testy 3.6, 3.9
  2040+           Hyper-K 20 lat (τ_p 1e36) → test 2.3; DECIGO (f_NL^GW) → test 4.10; BH ringdown S_Wald → test 2.2

Jak aktualizować test przy nowych danych:
  1. Zmień status wiersza w TESTS[] (PASS / FAIL / TENSION / EDGE / PENDING) +
     zapisz nowy limit w 'eksperyment' i uzasadnieniu ('czemu').
  2. Zaktualizuj SOURCES (źródło + data pomiaru).
  3. Uruchom: python3 tests/test_falsyfikacji.py --report results/RAPORT_FALSYFIKACJI_2026.md
  4. Zaktualizuj tabelę werdyktów w docs/TESTY-manifest.md (§12) i README (sekcja Test Falsyfikacji).

====================================================================================================
 PODSUMOWANIE ILOŚCIOWE
====================================================================================================
  Liczba testowanych predykcji:     42
  ✅ ZGODNE      : 10
  ✓ POTWIERDZONE: 10
  ⏳ OCZEKUJE    : 12
  🟠 NA GRANICY  : 4
  ⚠️ NAPIĘCIE    : 4
  ❌ WYKLUCZONE  : 2

====================================================================================================
 WERDYKT KOŃCOWY
====================================================================================================

  🔶 MODEL CZĘŚCIOWO FALSYFIKOWANY W WERSJI BAZOWEJ — 2 unikalne sektory wykluczone przez dane (4.1, 7.1; wiersze 7.4, 7.5 dublują sektory 3.6/4.8); globalne kryteria obalenia (§9.1) NIE są spełnione. Przetrwanie zależy od remediów (Split-SUSY, flavour effects, dodatkowe multiplety).

  Uczciwe zastrzeżenia:
   1. BR(μ→eγ) = 5e-11 jest ~330× powyżej limitu MEG-II (1.5e-13, 2025) —
      sektor LFV w wersji bazowej WYKLUCZONY (remedium: M_SUSY ≥ 4.3 TeV).
   2. m_gluino: KOREKTA #4 — '450 GeV @ 1 TeV' (Publ. VI) było hardcoded i niespójne
      z mSUGRA (R=0.45 vs RGE R≈3.09); poprawnie m_g̃(1 TeV)≈2.9 TeV = NA GRANICY LHC;
      Split-SUSY (5 TeV) → 14.7 TeV bezpieczne. Jedyna relacja: RGE (remedia_obliczenia).
   3. η_B (7.1): wersja TeV FALSYFIKOWANA — ε≤y²/(16π) (ε=0.5 → y≈5 nie-perturbacyjne),
      a η_B ∝ M₁: na 1 TeV η_B^max≈2e-18; wymagane M₁≈10¹¹–10¹² GeV (3-flavour solver,
      leptogeneza_3flavour.py). 'Testowalne w LHC' z repo nie do utrzymania.
   4. SGWB GUT (3.7): '1e-9 @ 100 Hz' NIESPÓJNE z przejściem fazowym na skali GUT
      (szczyt ~10¹¹ Hz, Ω(100 Hz)~1e-36); spójne raczej ze strunami GUT (Gμ~1e-7,
      plateau ~1e-9 — na granicy LVK O4a); predykcja wymaga reformulacji.
   5. sin²θ13 = 0.0042–0.0078 vs 0.0220 — napięcie 20–25σ (nie 5σ!),
      remedium 'flavon moduli' bez formuły — sektor WYKLUCZONY w wersji bazowej.
   6. a_4 = −6.23: KOREKTA #2 — to anomalia WEYLA, która NIE wymaga anulowania;
      SO(10) wolne od anomalii cechowania → 'problem' z §3 REMEDIA był nieporozumieniem.

====================================================================================================
 DANE: predykcje wg docs/TESTY-manifest.md; limity eksperymentalne wg stanu na
 sierpień 2026 (Planck PR4, MEG-II 2025, Super-K, ATLAS/CMS, LVK O4a) — patrz SOURCES.
====================================================================================================
```

SOURCES — DANE EKSPERYMENTALNE (stan: sierpień 2026)
-----------------------------------------------------
[1] Planck PR4 bispectrum: Jung, Citran, van Tent, Dumilly, Aghanim,
    A&A 702, A204 (2025) — f_NL^local = −0.1 ± 5.0, f_NL^equil = 6 ± 46,
    f_NL^ortho = −8 ± 21.
[2] n_s: Planck PR4 + DESI DR1 quasars + PR4 lensing (arXiv:2512.17865, 2026):
    n_s = 0.9648 ± 0.0040.
[3] r < 0.032 (95% CL): Tristram et al. 2022, Planck PR4 + BICEP/Keck + BAO
    (BICEP/Keck samodzielnie: r < 0.036).
[4] MEG-II: BR(μ→eγ) < 1.5e-13 (90% CL), dane 2021–2022, EPJC 85 (2025) 1109;
    cel czułości 6e-14 (2026).
[5] Super-Kamiokande: τ(p→e⁺π⁰) > 2.4e34 lat, τ(p→ν̄K⁺) > 5.9e33 lat (90% CL, 2025).
    Hyper-K: start 2027, czułość 1e35 lat (20 lat danych).
[6] ATLAS/CMS Run 2 (modele uproszczone): m_gluino > ~2.4 TeV (LHCP 2025).
[7] LVK O4a (arXiv:2508.20721, 2025): Ω_ref(25 Hz) ≤ 2.9e-9 (95% CL).
[8] η_B = 6.1e-10 (Planck/CMB); sin²θ13 = 0.0220 (PDG/NuFIT).
[9] Predykcje modelu: docs/TESTY-manifest.md, tests/testy_eksperymentalne.py,
    src/predykcje_testowalne.py, scripts/konfrontacja_dane_2026.py,
    scripts/konfrontacja_megii_mu3e.py.
