# Lane L5: OpenAI in depth, lab financials, token volumes (as of 2026-11-29)
Output: research/labs_fin.json · 60 sources (official/filing 32, press 23, data 5) · budget used: 70 fetches, 35 searches.

## Coverage
- OpenAI: revenue FY2024 3.7 (P), FY2025 13.1 (P), Q1-26 5.7 and Q2-26 6.7 (P), $2B/month in Mar-26 (R). Run rate 2 → 6 → 20+ ARR (R, 2023-25), then 40 (Aug-26), ~50 (end-Sep-26; 68 gross). Weekly users 250 → 500 → 800 → 900 → 1,000m; 50m paid subs.
  Also: gross margin 33% → 39%; Q1-26 operating loss -9.3, net -21.3, SBC 2.3; inference cost 3.8 (2024) and 8.65 (9M-25); burn 8 (2025), 3.7 (Q1-26), 278 cumulative 2026-30; compute 0.2/0.6/1.9 GW.
  Plus 16 commitment rows (incl. 4 reported totals), 9 rounds (157 → 300 → 500 → 852 → 1,250), and ownership (MSFT 32.5 → 27 → 25 → 24%; Foundation 26% E).
- Microsoft: the after-tax OpenAI impact on net income for 9 quarters (2024-Q3 to 2026-Q3), from Microsoft's own pages. OpenAI losses derived from it (E) only for the quarters before the recap.
- SpaceXAI (SPCX filings): segment revenue, operating income, adj. EBITDA and capex for FY25 and Q1-Q3 26; compute 0.6 → 1.7 GW; Grok/X users.
  Compute contracts: Anthropic $1.25B/month (~325k GPUs, 90-day exit); Google $920M/month for 32 months. Deals: xAI raised $20B at ~$230B; merger valued xAI $250B and SpaceX $1T; $20B bridge loan; IPO.
- Google: monthly tokens across all surfaces 9.7T → 1.3 quadrillion; API tokens 7 → 32bn/min; Gemini MAU 400 → 1,000m. Also Cloud revenue, backlog (155 → 561), capex guidance, paid subs, Anthropic TPU disclosures.
- Meta: Q3-26 results, 2026 capex guidance 135-145, Muse model line-up, strategy and user count. Meta AI MAU is not disclosed.
- Amazon: Anthropic gains 9.5 / 16.8 / 53.4 (Q3-25, Q1-26, Q2-26), capex guidance 200 → 220, AWS series, Trainium commitments (Anthropic up to 5 GW; OpenAI ~2 GW).
- Usage: all five Menlo data points (2023, 2024, mid-2025 usage basis, 2025, 2026) plus coding share. From OpenRouter: OpenAI-vs-Anthropic token and spend splits, Chinese-lab token share, top-10 model tokens. Official token statements are in `token_statements`.

## Confidence
- High (R): Microsoft, Alphabet, Meta, Amazon and SpaceX filings and IR pages; OpenAI's own posts (rounds, users, ARR milestones, API >15bn tokens/min).
- Medium (P, tier-1): CNBC and TechCrunch (2025 revenue and burn, run rates, IPO timing, commitments, MSFT stake after the recap).
- Lower (P via a secondary of a paywalled tier-1 report): Q1-26 P&L (The Information via The Decoder); Fortune (Alphabet's Anthropic gain).
- Derived (E): OpenAI losses from Microsoft's line, using the 32.5% / 27% stake on an after-tax basis. Not valid after the Oct-2025 recap, because MSFT's line then nets dilution gains.

## Key conflicts (full list in JSON)
- End-Sep-26 run rate: 50 (trusted, OpenAI to investors) vs 68 (included partners' gross revenue).
- $11B tranche at $1.25T: pre- vs post-money basis not stated.
- Compute plan: 1.4T over ~8 yrs (Nov-25) → ~600B compute by 2030 (Feb-26) → 856B compute plus infrastructure, 2026-30 (Sep-26).
- SpaceX-Anthropic contract: $1.25B/month (SpaceX filing) vs ~$3.1B/month or $84.5B total (search snippets about Anthropic's S-1, unverified). The main session should check the S-1.
- Microsoft's OpenAI line shows small gains after the recap while OpenAI reports large losses; the two Menlo reports define market size differently.

## Gaps (UNVERIFIED leads listed in JSON)
- OpenAI: compute margin (paywalled), FY25 operating/net loss on a tier-1 page, Q2-26 operating loss, Q3-26 revenue, business seats, burn path by year, break-even year, cap table after Mar-26, rounds before 2024.
- Meta AI MAU; Microsoft total tokens; Amazon's and Alphabet's Anthropic stake % (take from the Anthropic S-1); OpenRouter author shares for Google, xAI, Qwen and Meta; Grok paid subscribers.

## Notes for the build step
- Three CNBC source URLs (ids 19, 20, 41) contain public executives' surnames in the slug. Strip or shorten them before any public export.
- Google switched its token metric (monthly across all surfaces → API per minute). Do not join the two series; the API figure converted to monthly is tagged E.
- SpaceX "Customer B" (34.5% of Q3-26 revenue, ~$5.0B E) is not named in the filing. Do not label it Anthropic without a source.
