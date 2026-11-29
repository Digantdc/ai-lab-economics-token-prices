# Lane L2a — token price history: Anthropic and OpenAI -> research/prices_us_a.json
Read briefs/_common.md first (rules + price-file schema).
Cover every generally available API text model from 2023-03 to today:
- Anthropic: Claude Instant 1.x, Claude 1.x, 2.0, 2.1; Claude 3 Haiku/Sonnet/Opus; 3.5 Sonnet (both), 3.5 Haiku; 3.7 Sonnet;
  Sonnet 4, Opus 4, Opus 4.1; Sonnet 4.5, Haiku 4.5, Opus 4.5; and EVERY 2026 model through today (find the real list on
  platform.claude.com/docs models overview, the pricing page, model deprecations page, anthropic.com/news).
- OpenAI: GPT-3.5 Turbo, GPT-4 (8k/32k), GPT-4 Turbo, GPT-4o (each price step), GPT-4o mini, o1-preview/o1/o1-mini/o1-pro,
  o3-mini, o3 (incl. the 2025 cut), o3-pro, o4-mini, GPT-4.1/mini/nano, GPT-4.5 preview, GPT-5/mini/nano/pro, 5.1, 5.2 and
  EVERY 2026 model through today; gpt-oss open weights (hosted price on two hosts). Skip audio, realtime, image generation.
For each model: launch and retirement dates, tier, kind, every price change (input, output, cached input, cache write,
batch), long-context tiers, context window; priority/flex/regional-endpoint premiums as notes.
Also fill:
- events: every cut or raise with % change, and every new flagship's launch price vs its predecessor (e.g. Opus 4.5 vs 4.1).
- statements: official claims on cost or price trends (cost per task, "N x cheaper per year", price-per-intelligence claims
  in launch posts, pricing-strategy remarks by executives), dated.
- Cross-check each lab's full list on at least five archived dates (about 2023-06, 2024-06, 2025-01, 2025-09, 2026-03) plus
  today's live page; record the snapshot URLs in sources.
