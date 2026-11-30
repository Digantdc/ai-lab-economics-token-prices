# Data manifest (as of 2026-11-30)

## In git
| File | Contents | Main sources |
|---|---|---|
| `research/ant_s1.json` | Anthropic statements, shares, commitments, costs by function | Form 424B4 (2026-11-19), S-1 and amendments, 8-K (2026-11-25), roadshow free writing prospectus |
| `research/claims_writeup_a.json` | 43 short claims from a shared write-up, each checked | The filings above, plus the research lanes |
| `research/prices_us_a.json` | Anthropic and OpenAI API prices, 2023 to 2026 | Official price pages, docs and launch posts |
| `research/prices_us_b.json` | Google, Meta and SpaceXAI prices | Official price pages, docs and launch posts |
| `research/prices_china.json` | DeepSeek, Qwen, Kimi, GLM and MiniMax prices, with context | Official price pages, model cards, company results |
| `research/plans.json` | Subscription plans, limits and API-value estimates | Official plan and help pages; estimates show their formula |
| `research/labs_fin.json` | OpenAI and other lab financials, commitments and usage share | Filings, company posts, press |
| `research/cost_curve.json` | Capability scores, cost-decline studies, hardware claims | Artificial Analysis, Epoch AI, vendor pages, others listed in the file |
| `data/*.json` | Model outputs | Built by the two scripts |

## Not in git
- `src/`: downloaded filing data. Every filing link is in the `sources` list of `research/ant_s1.json`. SEC document pages refuse
  undeclared scripts, so open them in a browser.
- `_local/`: private source material.

## Known limits
- Archived web pages could not be opened, so some past prices come from launch posts and press.
- OpenAI is private. Its figures come from its own statements, press reports and other companies' filings.
- Plan API values depend on usage assumptions, which are shown with each estimate.
- The prospectus does not say how much of the SpaceXAI total sits inside the $900.9B. The model treats only its minimum payments
  as inside, and labels that as an inference.
