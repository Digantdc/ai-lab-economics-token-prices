# AI lab economics and token prices

Research and models behind two tabs on markets.digantdc.com:

- **Case** (Anthropic, Nasdaq: ANT): unit economics, compute commitments, bear-to-bull scenarios, what the share price needs,
  balance-sheet gaps, a claim-by-claim check of a shared write-up against the filings, and a comparison with OpenAI.
- **AI models**: token price history, today's prices and outlook, price per unit of capability, subscription plans and the
  API value they include, and lab economics for Anthropic, OpenAI, Google, Meta, SpaceXAI and the main China labs.

## Layout
| Path | What it holds |
|---|---|
| `briefs/` | One research brief per lane, plus the shared rules and file formats |
| `research/` | Sourced results: `ant_s1.json` (prospectus facts), `claims_writeup_a.json`, `prices_*.json`, `plans.json`, `labs_fin.json`, `cost_curve.json` |
| `model_case.py` | Builds `data/case_ANT.json` (format `case-v1`) |
| `model_labs.py` | Builds `data/labs.json` (format `labs-v1`) |
| `PROJECT_STATE.md` | Current state, decisions and how to refresh |

## Rebuild
Python 3, standard library only:

    python3 model_case.py
    python3 model_labs.py

The outputs are copied to the site repository, where nightly jobs refresh the share price and market values. Keep the field
names stable: other pages read them by name.

## Rules
- Tags: **R** reported, **P** press, **E** our estimate (with the arithmetic). No fair values, price targets or consensus.
- The case model stops with an error if its compute book no longer matches the prospectus ($451.6B due before 2031, $70.7B in
  12 months), or if Q3 costs by function do not add up to reported costs.
- "Not found" always lists the documents searched. It never means "not in any filing".

## Corrections
**2026-11-30.** The first version of the case, live for a few hours, made these mistakes:
- It said Anthropic's 85% gross margin, its R&D figures and one customer metric were not in any filing. All three are in the
  prospectus (the first two in Note 8), and the 15% Q3 adjusted margin is in a quarterly table. The searches had stopped too early.
- It missed that the IPO over-allotment option was exercised in full (8-K, Item 8.01). That understated the share count by
  0.147B and cash by $12.2B.
- It put Amazon's remaining notes at about $126B by treating all remaining liabilities as notes. The balance sheet gives about $110B.
- Its compute book did not match the prospectus total. Cash burned in the bear case went from $164B to $200B.
- Plan values mixed usage estimates with included API credits and 2025 prices.
