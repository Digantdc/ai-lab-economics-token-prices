# AI lab economics — PROJECT_STATE (resume here; keep short)
Started 2026-11-29. Owner ask: verify an owner-shared Anthropic write-up (Write-up A, 2026-11-29; numbers checked against
the S-1/424B4), build Anthropic's case (unit economics, commitments, bear-to-bull, price-implied assumptions, statement/BS
gaps) on Competitor Analysis, token price history (past/now/outlook) + plans/compute-per-$ for Anthropic, OpenAI, Google,
Meta, SpaceXAI, China open-weight labs on the respective company pages, OpenAI (private) as comparison.
Layout mirrors neocloud-economics: briefs/ (lane briefs) -> research/ (lane JSON + LANE_*.md) -> model.py ->
export_site.py -> sp500-dashboard/state/labs/ -> pipeline/build_labs.py -> web/data -> web/company_case.js + company_ai.js.
src/ = downloaded filings (git-ignored); _local/ = owner material with names (git-ignored).
## Status
- [~] Lanes L2a L2b L3 L4 L5 L6 (research, launched 2026-11-29 ~23:55 SGT)
- [x] ANT 424B4 extraction -> research/ant_s1.json; claims check -> research/claims_writeup_a.json (40 claims)
- [x] model_case.py -> data/case_ANT.json -> sp500-dashboard/state/case/ANT.json (copied)
- [x] Hooks: company.js v60 CV_SECS case + ai, panes cv-case / cv-aim, render/redraw calls; index.html tags; placeholders
      (CASE_LIVE / AIM_LIVE false; preview with &dev=1). Snapshot state/snapshots/ai-labs-<ts>/
- [~] Case-tab builder lane (brief sp500-dashboard/state/briefs/case-tab.md; report state/LANE_case-tab.md)
- [ ] model_labs.py (prices, plans, labs, OpenAI peers) -> state/labs/ -> AI models builder lane
- [ ] verify in browser (dev=1), flip *_LIVE, deploy, commit + push (sp500-dashboard by path; ai-lab-economics new private repo?)
## Notes
- www.sec.gov/Archives 403s a generic client; data.sec.gov works; no financial XBRL in companyfacts (S-1 untagged).
- Key filing facts (corrected 2026-11-30): rev 9M26 $33.242B; gross margin 85.5% (cost of revenue $4,812M, Note 8); R&D $19.24B; run-rate
  $81B (Oct 31); adj. op. margin 15% in Q3, 12% for 9M; OCF +$6.6B; net loss -$104.0B; cash $244.6B pro forma incl. the greenshoe (exercised
  in full); legal shares 13.37B, fully diluted ~18.3B; Amazon notes ~$110B left; commitments $900.9B ($451.6B before 2031, $70.7B in 12m).
- Write-up A (43 claims): 26 verified, 8 close, 4 superseded, 3 misread, 2 not found. CORRECTED 2026-11-30: its 85% gross margin, R&D
  figures, >50% customer metric and 15% Q3 margin are all right; the first version of our check wrongly said otherwise (see README).
- Cross-tab follow-up: compute ledger (state/compute/ledger.json) has Anthropic->SpaceX at $1.25B/mo; 424B4 says ~$3.1B/mo once
  fully delivered (Dec 2026) -> SPCX AI-compute read needs a refresh (neocloud engagement).
- Model reads @ $91.88: price needs 2030 free cash ~$85B; base $128B (-34% Undemanding); managed bear burns $200B, leaving ~$44B.

## 2026-11-30 ~00:45 SGT — stopped at the owner's usage limit. RESUME HERE (fresh agents, never transcript replays)
Done: research L2a (prices_us_a.json: 84 Anthropic/OpenAI models), L4 (plans.json: 55 plans), L5 (labs_fin.json), L6 (cost_curve.json);
424B4 facts + 41-claim check; model_case.py (case + vs-OpenAI peers) -> sp500-dashboard/state/case/ANT.json; company.js v61 hooks
(case/ai buttons hidden by default; modules unhide), placeholders company_ai.*; model_labs.py runs (prices part only).
In flight when stopped: L2b (Google/Meta/SpaceXAI prices) and L3 (China) — check research/ for prices_us_b.json / prices_china.json;
if missing, re-run each from briefs/L2b.md, briefs/L3.md (note: web.archive.org is blocked to lanes). Case builder told to stop and
write sp500-dashboard/state/LANE_case-tab.md — read it, then a fresh cockpit-builder finishes from state/briefs/case-tab.md.
Next: (1) finish Case tab; (2) extend model_labs.py (capability per $ from L6 AA v5.0.2, plans value from L4, fin matrix from L5,
outlook bands: Epoch ~13x/yr fixed-capability decline vs rising frontier list prices) -> state/labs/labs.json -> AI-models builder
(state/briefs/ai-models-tab.md); (3) verify with &dev=1 at localhost:8799, flip CASE_LIVE / AIM_LIVE, deploy_public.sh, deploy verify;
(4) commit sp500-dashboard by path + push; ai-lab-economics git init (ask owner about a private GitHub repo);
(5) follow-up: compute ledger Anthropic->SpaceXAI $1.25B/mo (SpaceX filing) vs $3.1B/mo at full delivery Dec-2026 (424B4).
Price findings to carry: Opus $15/$75 -> $5/$25 (4.5, -67%) -> $4/$20 (5.5); Fable 5.2 $8/$40 new top tier; Haiku 5.5 $0.10/$0.50
(-90%); OpenAI flagship ROSE $1.25/$10 (GPT-5) -> $10/$50 (GPT-6 Astra) -> $8/$40 (6.2); AA v5.0.2: Fable 5.2 65, GPT-6.2 Astra 62,
Gemini 4 Neon 62, Opus 5.5 59; open-weight gap 18; Epoch: fixed capability ~13x cheaper per year; spend per frontier task rising.

## 2026-11-30 01:35 SGT — resumed after the limit reset
- L2b (prices_us_b.json, 61 models) and L3 (prices_china.json, 59 models) had written their JSON before the cut-off (LANE md
  reports missing; not needed). model_labs.py now builds data/labs.json (labs-v1: 168 models, 113 live, 55 plans, 40 AA v5.0.2
  rows, 9 fin rows, verdicts) -> copied to sp500-dashboard/state/labs/labs.json.
- Claims at the time: 41 (later corrected: see the 43-claim line under Notes).
- run_close_refresh.sh: build_case.py + build_labs.py lines added after build_compute_econ (snapshot state/snapshots/ai-labs-run-*).
- Builders running: Case UI (fresh; brief case-tab.md STATUS block; + end-2027 case-date alignment message) and AI models
  (brief ai-models-tab.md STATUS block). Both keep *_LIVE=false.
- COORDINATION: session "Anthropic finances and unit economics analysis" builds the 360° dossier tab (sec=dossier,
  DOSSIER_SPEC.md, DOSSIER_STATE.md; one case date end-2027). Sent it: put 'dossier' right after 'overview'; ANT data paths
  (state/case/ANT.json, state/labs/labs.json) to merge into its lenses; offered to write ANT's lens file in its schema.
- Memory: ai-lab-economics.md (project) added; owner feedback lives in company-dossier-standard.md (the 360° session's note).

## 2026-11-30 ~02:15 SGT — SHIPPED
- LIVE on markets.digantdc.com: #company=ANT&sec=case (CASE_LIVE) and &sec=ai for 11 lab tickers (AIM_LIVE) + All-companies
  boards Token prices / AI plans. Deploy a70c7773 (exit 0); live check: verdict + both tabs render; only console error is the
  pre-existing /api/paper 404 (localhost-only API).
- sp500-dashboard commit ba14036 (pushed): modules, build_case.py, build_labs.py, tests (73 pytest + 3 node suites green),
  state/case/ANT.json, state/labs/labs.json, LANE reports, company.js v61 hooks, run_close_refresh.sh (+ 360° line).
  state/briefs/ is git-ignored by design (local only).
- ai-lab-economics: local git (commit 342bbc8 + this state); no GitHub remote yet (owner to decide).
- 360° session reads web/data/case/<SYM>.json + state/labs/labs.json by field name: keep case-v1 / labs-v1 names stable.
- Follow-up card proposed: SPCX compute ledger -> Anthropic contract $3.1B/mo at full delivery (424B4).
- Refresh: after ANT's Q4-26 print (2027-02-24) re-extract the 10-K/10-Q, update research/ant_s1.json, re-run model_case.py,
  copy to sp500-dashboard/state/case/ANT.json; prices/plans: re-run lanes L2a-L6 from briefs (fresh agents), model_labs.py,
  copy labs.json; nightly build_case/build_labs keep the live price read current.

## 2026-11-30 - CORRECTION PASS
- Trigger: before pushing to GitHub, rechecked claims published as "not in any filing". Four were in the filings. Rule from now on: never
  publish a negative about a document until its notes and tables have been searched, and always list what was searched.
- Fixed: research/ant_s1.json (Note 8 costs by function, quarterly adjusted margins, balance sheet, greenshoe, $451.6B), the claims file,
  model_case.py (compute book tied to the filing in code), model_labs.py (plan-value ranges, credits kept separate).
- GitHub: private repository ai-lab-economics-token-prices.
- CORRECTIONS LIVE 2026-11-30 about 09:45 SGT: site commit 36ccb77, published by the SpaceX compute session (deploy 5c1c13d4). Checked on the
  public site: data/case/ANT.json equals the local build, company_case.js is the same file, 43 claims (26 verified), gross margin 85.5%.
- SPCX AI compute follow-up DONE by that session (da6c616, 590c177): Anthropic ~$3.1B a month from December, with its exit window.
