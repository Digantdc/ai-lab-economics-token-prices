# Lane L2a: token price history, Anthropic and OpenAI (as of 2026-11-29)

Output: `research/prices_us_a.json` (schema per briefs/_common.md). Budget used: 70/70 fetches, ~30/35 searches.

## Coverage
- 84 API text models: Anthropic 33 (Claude 1 / Instant 1.x to Fable 5.2, incl. limited-access Mythos Preview, 5, 5.1, 5.2); OpenAI 51 (gpt-3.5-turbo to GPT-6.2 Astra/Sol, incl. codex and pro variants, gpt-oss-120b/20b hosted).
- 68 dated price events with % change (every cut/raise and each new flagship vs its predecessor); 28 dated statements; 73 sources.
- Every 2026 model found on live pages: Anthropic Opus 4.6, Sonnet 4.6, Mythos Preview, Opus 4.7, 4.8, Fable 5 / Mythos 5, Sonnet 5, Opus 5, Fable 5.1 / Mythos 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 / Mythos 5.2. OpenAI gpt-5.2-codex, 5.3-codex, 5.4 (+pro/mini/nano), 5.5 (+pro), 5.6 Sol/Terra/Luna, GPT-6 Astra, 6 Sol, 6 Luna, 6.1 Sol, 6.1 Terra, 6.2 Astra, 6.2 Sol.
- Dated cross-checks. Anthropic: price sheet 2023-07, captures 2024-05-18, 2025-03-08, 2025-10-28, 2025-12-22, official list-price PDFs 2026-05-12 and 2026-06-29, live. OpenAI: captures 2023-05-25, 2023-07-25, 2026-03-16, live.

## Headline numbers
- Anthropic flagship list price went $15/$75 (Opus 3, 4, 4.1) -> $5/$25 (Opus 4.5, 2025-11-24, -67%) -> $4/$20 (Opus 5.5, 2026-09-22, -20%). A new top class above Opus launched 2026-06-09: Fable 5 at $10/$50, then Fable 5.2 at $8/$40 (2026-11-09).
- Haiku 5.5 (2026-10-07) $0.10/$0.50 vs Haiku 4.5 $1/$5 (-90%). Prompts over 100K tokens pay 5x ($0.50/$2.50).
- OpenAI flagship prices rose from GPT-5 $1.25/$10 -> 5.2 $1.75/$14 (+40%) -> 5.4 $2.50/$15 -> 5.5 $5/$30 (+100%) -> GPT-6 Astra $10/$50. Then cut to 6.2 Astra $8/$40 (-20%). Meanwhile mid and small tiers collapsed: GPT-6 Sol $2/$10, GPT-6 Luna $0.10/$0.50.
- Long-context: OpenAI charges 2x input / 1.5x output above 272K on 5.4 and later. Anthropic dropped its 200K premium for 4.6+ on 2026-03-13 (Opus 4.6 had $10/$37.50 above 200K).
- Speed tiers are now a price lever. Anthropic fast mode went from 6x (Opus 4.6, $30/$150) to 2x (Opus 5.5 $8/$40; Fable 5.2 $16/$80). OpenAI renamed Priority to Fast (2x) on 2026-07-30 and added Ultrafast (6x).

## Confidence
- High: list prices read from official pricing pages, release notes, changelog, model pages and the 2023/2026 price-list PDFs (tag R).
- Medium (tag E, formula in note): GPT-4o $5/$15 at launch (from the 50%/33% savings statement); Nov-2023 Claude 2.x/Instant cut date; Sonnet 5.5 launch cache read $0.20; o1-mini cut dated 2025-02.
- Lower: items marked "search excerpt only" in sources (2023 launch dates, codex model prices, 3.5 Haiku cut post, GPT-6 Sol/Luna claims, press items). Plus o1-mini $3/$12 launch price (press outside the tier-1 list).

## Conflicts (detail in JSON)
- o1-mini $3/$12 at launch vs $1.10/$4.40 final official (sequential; cut date unknown).
- 2026-05-12 Anthropic PDF lists 1M SKUs for retired models (Opus 4/4.1 $30/$300, 3.x Sonnet $6/$60). Treated as limited-access, not list.
- GPT-5.6 Sol $4/$20 is promotional ("at least through 2026-11-21"); list $5/$30.
- GPT-5.5 announced 04-23, API 04-24. Groq repriced gpt-oss after launch.

## Gaps
- Could not get OpenAI archive pages for ~2024-06, ~2025-01, ~2025-09: web.archive.org and archive.ph are blocked to the tool, and arquivo.pt gave 403/timeouts. Launch posts and per-model pages filled in.
- Missing: Claude 1 price before 2023-07; 3.5 Haiku launch cache prices; Sonnet 4.6 beta long-context rate; Opus 4.8 fast price during its preview; context windows for several 2026 OpenAI models.
- Also missing: chat-latest aliases, gpt-3.5-turbo-instruct, cyber/Rosalind limited models (only gpt-rosalind-research $5/$25 noted).
- No direct Anthropic-executive pricing quotes found: Reuters, FT, WSJ and The Verge are blocked to the tool.
- House rules: no market data used; no per-use-billed API called.
