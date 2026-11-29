# Lane L4: subscription plans, limits and compute per plan (as of 2026-11-29)
Output: research/plans.json. It has 55 plan rows across 11 labs/products, 10 lab events and 59 sources: 50 fetched, plus 9 search-only leads marked verified=false. Budget used: 70 of 70 fetches, 31 of 35 searches.

## Coverage and confidence
| Lab | Plans covered | Official multiple | API-equivalent (E unless noted) | Confidence |
|---|---|---|---|---|
| Anthropic | Free, Pro, Max, Max 20x (retired), Ultra, Team Std/Premium, Enterprise | R: 1/5/10 (weekly)/1.25/6.25 x Pro | Pro $212-424/mo; Max $1.1-2.1k; Ultra $2.1-4.2k; plus R API credits $100/$200 | High on prices and multiples; low on absolute volume |
| OpenAI | Free, Go, Plus, Pro 100/200/500, Business, Enterprise | R/E: 1/10/20/50 x Plus | Plus Codex $3.7-3.9 per 5h window, about $160-170/mo; Pro = multiple x Plus | High on prices; multiples after the Nov doubling are E |
| Google | Free, AI Plus, AI Pro, Ultra $100 (5x), Ultra $200 (20x), Antigravity Business | R: 2/4 x Free; 5/20 x Pro | tokens only (2025 daily caps); no absolute 2026 figures | High on multiples; medium on USD (Pro and Plus prices from press) |
| SpaceXAI (xAI) | X Subscription Free/Plus/Premium/Super/Ultra; legacy SuperGrok, Heavy, Lite, X Premium+ | R: 1/4/15/50 x Plus | none published | High (new tiers); low (legacy) |
| Meta | Meta AI free, Meta One Core $7.99, Premium $19.99 | none | none | High on prices; no limits published |
| China | Kimi intl and CN; Z.ai Lite/Pro/Max; MiniMax Go/Explore/Build; Alibaba Coding Plan; Qwen app; DeepSeek | R: Kimi 2/5/10x; MiniMax 3/7.5x; E: Z.ai 6/14x | Z.ai $124-3,501/mo from official token estimates; Alibaba Pro about $1.3k | Medium overall |

## Key findings
1. Anthropic prices compute in a straight line. Every plan gives 1.0x usage per dollar against Pro: Max is 5x for 5x the price, Ultra 10x weekly for 10x, Team seats 1.25x and 6.25x. Since 2026-10-30, Ultra also has no 5-hour cap for verified accounts. The 2025 official hour ranges implied only about 3.5x (Max 5x) and about 6x (Max 20x) per week.
2. Anthropic added compute for the same price several times in 2026. Claude Code 5-hour limits doubled on 2026-05-06 (SpaceX Colossus 1: more than 300 MW and more than 220k GPUs). Weekly limits rose 50% for a promotion, then stayed 25% higher from 2026-09-14. The Team price cut on 2026-01-28 also raised value per dollar.
3. OpenAI now gives 2x per dollar at the top. Pro 500 launched at 25x Plus on 2026-09-29. In 2026-11 the Pro 100 and Pro 500 allowances were doubled (giving 10x and 50x, E) and the announced Pro 200 cut was cancelled (20x). Pro plans have no 5-hour limit.
4. Google moved to compute-based limits on 2026-05-19: they refresh every 5 hours, up to a weekly cap. The top Ultra plan fell from $249.99 to $200 (20x Pro), a new $100 Ultra gives 5x Pro, and AI Plus fell from $7.99 to $4.99. Ultra $200 and Plus both give 2x usage per dollar against AI Pro.
5. SpaceXAI launched The X Subscription on 2026-10-12 at $8/$30/$100/$200 for 1x/4x/15x/50x usage; Ultra gives 2x per dollar. Kimi is linear (about 0.95-1.0x), MiniMax gives 1.2-1.25x and Z.ai 1.5-1.6x. Z.ai's official token estimates put plan value at 7-22x the price at API list.

## Conflicts (detail in the JSON)
- The end date of Anthropic's weekly-limit promotion changed (2026-09-13 is current).
- It is unclear whether Ultra's 10x weekly limit is more than the old Max 20x weekly cap.
- Pro 200: 20x, then a cut announced, then the cut cancelled.
- Z.ai prices: the official notice ($72/$160) disagrees with trackers ($80/$168).
- Kimi's international and mainland multiples use different bases.
- The Grok lab's own page brands it "SpaceXSI".

## Gaps
- No archive access. web.archive.org is blocked for this tool, so past prices come from live launch posts and press.
- No lab publishes absolute weekly volumes except Z.ai (tokens) and Alibaba (requests). The Anthropic, OpenAI and Google API-equivalent figures rest on stated per-hour or per-prompt token assumptions (formulas in the JSON).
- Unverified (search only): the Ultra rename date, the 2026-03-26 peak-hour cut, old Team prices, legacy SuperGrok ($30) and Lite ($10) prices, the Go India price, the Pro 200 cut figures, MiniMax and Alibaba Token Plan annual prices.
- Missing outright: the Gemini 2.5 Pro and GLM-5.4 API prices (proxies or the price lane are needed), and Meta One limits.

## House rules
- No market data was used. The CNY to USD rate (7.10) is a placeholder; replace it with the TradingView USDCNY close.
- No per-use-billed APIs were used, and there are no broker sources.
- One independent research write-up is withheld by name (Research firm A) and listed under gaps.
- Personal names and local paths were checked and none appear in either file.
