# PORZĄDKI — status issues GitHub (2026-08-05)

Bot (arena-agent) ma uprawnienia **tylko do tworzenia** issues (POST /repos/{o}/{r}/issues),
bez uprawnień do edycji/zamykania/komentowania (HTTP 403 — "Resource not accessible by integration").
Poniżej status merytoryczny — właściciel repo (mickzaw-ctrl) może domknąć jednym poleceniem:

```bash
# domknięcie rozwiązanych (KOREKTY #7, #6, #2 — w gałęzi arena/019fd192-spin10-toe):
gh issue close 6  -R mickzaw-ctrl/spin10-toe --reason completed   # SGWB GUT peak (#7 → #7b struny)
gh issue close 9  -R mickzaw-ctrl/spin10-toe --reason completed   # η_B (#6 → #6d tekstura 3×N_R)
gh issue close 10 -R mickzaw-ctrl/spin10-toe --reason completed   # a_4 (#2 — anomalia Weyla)
gh issue close 11 -R mickzaw-ctrl/spin10-toe --reason completed   # θ13 (#3/#3b — r = Fano z sieci)
```

## Status merytoryczny

| Issue | Tytuł | Status merytoryczny | Rozwiązane przez |
|---|---|---|---|
| #4 | Test falsyfikacji: status board 2026-2040 (P2) | **ZOSTAJE OTWARTE** (hub) | — |
| #5 | Test 4.1: MEG-II final 2026 — BR(μ→eγ) | **ZOSTAJE OTWARTE** (oczekuje na dane 2026) | — |
| #6 | Test 3.7: LVK O4b/O5 — SGWB GUT peak | ✅ ROZWIĄZANE | KOREKTA #7 (pik GHz) → #7b (struny, test 3.7 → NA GRANICY) |
| #7 | Test 2.3: Hyper-K 2027+ — rozpad protonu | **ZOSTAJE OTWARTE** (oczekuje na dane) | — |
| #8 | Test 4.9: IUPUI — torsja α₅ | **ZOSTAJE OTWARTE** (eksperyment działa) | — |
| #9 | Remedium η_B: uzasadnić F_flavour = 4.3e11 | ✅ ROZWIĄZANE | KOREKTA #6 (ε ≤ y²/16π) → #6b/#6c/#6d (3×N_R, jedno źródło) → #6e (fazy) → #6f (roadmap) |
| #10 | Remedium a_4: obliczyć anulowanie anomalii Weyla | ✅ ROZWIĄZANE | KOREKTA #2 (anomalia Weyla nie wymaga anulowania; SO(10) wolne od anomalii cechowania) |
| #11 | Remedium θ13: formuła ilościowa korekty 'flavon moduli' | ✅ ROZWIĄZANE | KOREKTA #3 (flavon: r≈0.06-0.08) → #3b (r = Fano = Var(k)/⟨k⟩ = 0.0655 z sieci; test 4.3 → ZGODNE) |

## Aktualizacja status boarda (#4)

Treść #4 wymaga odświeżenia o nowe werdykty (42 wiersze / 40 sektorów):
**✅ 10 ZGODNE · ✓ 10 POTWIERDZONE · ⏳ 11 OCZEKUJE · 🟠 5 NA GRANICY · ⚠️ 4 NAPIĘCIE · ❌ 2 WYKLUCZONE**
(FAIL: 4.1 LFV, 7.1 η_B-TeV) — właściciel może zaktualizować opis issue #4 poleceniem
`gh issue edit 4 -R mickzaw-ctrl/spin10-toe --body-file <(cat <<'EOF' ... EOF)`.

## Odnośniki

- Skrypty: `scripts/seesaw_3nr.py` (#6d), `scripts/seesaw_fazy.py` (#6e), `scripts/mbb_roadmap.py` (#6f),
  `scripts/flavon_siec.py` (#3b), `scripts/sgwb_struny_gut.py` (#7b)
- Raporty: `results/SEESAW_3NR_2026.md`, `results/SEESAW_FAZY_2026.md`, `results/MBB_ROADMAP_2026.md`,
  `results/FLAVON_SIEC_2026.md`, `results/SGWB_STRUNY_2026.md`
