# AI lab economics — rules for every research lane (written 2026-11-29)

## What the work is for
A markets research site (a page per listed company) is adding:
1. A case page for Anthropic (Nasdaq: ANT; IPO priced 2026-11-18) built from its S-1/424B4: unit economics, compute
   commitments, bear-to-bull scenarios, what the share price implies, statement and balance-sheet gaps.
   The main session reads the filings itself; lanes do NOT extract the S-1.
2. An "AI models" view for every listed AI-lab parent (ANT; GOOGL; META; SPCX = SpaceX incl. SpaceXAI, ex-xAI; MSFT for
   its OpenAI stake; AMZN for its Anthropic stake; BABA/9988.HK for Qwen): token price history (past, now, outlook), price
   per unit of capability, subscription plans and how much compute each buys, lab financials.
3. OpenAI (private) as the comparison for Anthropic, from verified sources.
Your lane fills ONE research file. A later step models and draws it, so structure and sourcing matter more than prose.

## Dates and what you know
Today is 2026-11-29. Your training data probably ends before mid-2026, so most 2026 facts are things you do NOT know.
Never fill a value from memory: find it on a page, or list it under "gaps". Leads below are claims to verify, not facts:
- Anthropic IPO priced $83 (range $70-78) on 2026-11-18, Nasdaq ANT, first trade 2026-11-19, $91.88 on 2026-11-27.
- Anthropic's current models reportedly include Claude Fable 5.2, Claude Mythos, Opus 5.5, Sonnet 5.5, Haiku 5.5.
- SpaceX is listed as SPCX and owns SpaceXAI (formerly xAI, maker of Grok); it rents compute to Anthropic and Google.
- OpenAI reportedly closed an $11B first tranche at a $1.25T post-money valuation on 2026-11-06.
- Chinese releases reportedly include Kimi K3.1 Pro, DeepSeek V4.1 Flash, GLM-5.3 and GLM-5.4 (2026-11-23).
- Artificial Analysis reportedly rebuilt its Intelligence Index as v5 on 2026-10-27.

## Sources, in this order
1. Official: the lab's pricing page, API docs, model cards, launch posts, help-centre articles, filings (SEC: fetch
   sec.gov/Archives pages with WebFetch; HKEX: hkexnews.hk).
2. Archived official pages on web.archive.org for PAST prices: cite the snapshot URL and its date.
3. Tier-1 press for private-company numbers: Reuters, Bloomberg, FT, WSJ, CNBC, The Information, TechCrunch, The Verge,
   Axios; for China also Caixin, 36Kr, SCMP.
4. Data publishers for benchmarks and usage: Artificial Analysis, Epoch AI, OpenRouter, LMArena.
Never: yahoo, marketbeat, seekingalpha, content farms, SEO "pricing comparison" blogs (use those only to find an official
page). No broker research: if a broker figure is the only source, call it "Broker A" and tag it E. Paywalled pages: use only
what is visible. Never copy more than 15 words from any page; paraphrase.

## How to record values
- Tag every value: R = reported by the company (filing, official page/post); P = press-reported (outlet in the source
  title); E = estimate or derived (formula in "note").
- Dates ISO: YYYY-MM-DD, or YYYY-MM when only the month is known.
- Money in USD. Token prices in USD per 1M tokens. CNY prices: keep the native price and convert at one stated rate.
- Every value cites source ids from your file's "sources" list: {id, t (title), u (url), d (date), kind:
  official|filing|archive|press|data}.
- Conflicts: keep both values, say which you trust and why, in "conflicts".

## Price-file schema (lanes L2a, L2b, L3)
{ "lane": "L2a", "as_of": "2026-11-29",
  "models": [{ "lab": "Anthropic", "model": "Claude 3 Opus", "api_id": "claude-3-opus-20240229",
     "tier": "frontier|workhorse|small",      // frontier = the lab's flagship when launched; workhorse = mid; small = fast/cheap
     "kind": "chat|reasoning|hybrid",          // reasoning = bills hidden thinking tokens as output
     "open_weight": false, "released": "2024-03-04", "retired": null, "context_k": 200,
     "prices": [{"from": "2024-03-04", "in": 15.0, "out": 75.0, "cache_read": 1.5, "cache_write": 18.75, "batch": 0.5,
                 "native": null, "tag": "R", "src": [1], "note": ""}],      // one entry per price change; batch = fraction of list
     "long_ctx": [{"above_k": 200, "in": 6.0, "out": 22.5, "src": [3]}],
     "hosted": [{"host": "Together", "date": "2025-04", "in": 0.27, "out": 0.85, "src": [9]}],   // open weights only
     "note": "", "src": [1] }],
  "events": [{"date": "2025-06-10", "lab": "OpenAI", "what": "o3 cut 80%: $10/$40 -> $2/$8", "pct_in": -80, "pct_out": -80, "src": [7]}],
  "statements": [{"date": "", "who": "role, org", "lab": "", "claim": "paraphrase", "quote": "<=15 words or null", "src": []}],
  "sources": [{"id": 1, "t": "", "u": "", "d": "", "kind": "official"}],
  "conflicts": [], "gaps": [] }
Use null for a field that does not exist. Keep every model's FULL price history (launch price and each change).

## Budget and output
<= 70 page fetches and <= 35 searches. One fetch of a page that lists many models beats one fetch per model.
Write ONLY your lane's JSON file and research/LANE_<id>.md (<= 40 lines: coverage, confidence, conflicts, gaps), both
under the ai-lab-economics/ folder. Final reply <= 12 lines: file paths, the five most important findings
with numbers, the biggest gaps. Edit nothing else. Never write a personal name, a local path, or the name of any newsletter
or write-up into a file.
