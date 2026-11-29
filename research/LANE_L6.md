# Lane L6: price per capability, cost curve, outlook (as of 2026-11-29) -> research/cost_curve.json

## Coverage
- AA: Intelligence Index v5.0.2. v5 launched 2026-10-27 with 60% of weight on private or held-out tests; v5.0.1 and v5.0.2 regrades came in 2026-11. The file has 41 rows: all 10 target labs plus Tencent, Baidu, Xiaomi and Mistral. 39 of them carry cost per task, which is v5's cost metric. There are 6 dated open-vs-frontier gap points (2025-04 to 2026-11-29), each tagged with its index version.
- Anchors: 74 rows from 2023-11 to 2026-11, each with GPQA Diamond plus one coding benchmark. GPQA and SWE-bench Verified run until about 2026-04; DeepSeek still printed GPQA in 2026-10. Late-2026 rows use the successor benchmarks: SWE-Bench Pro, DeepSWE v1.1, FrontierSWE 2, FrontierCode 2.0, Terminal-Bench 4.x and HLE-Diamond.
- Studies: 8 entries, each with method and per-year factors: Epoch 2025 and 2026, Epoch hardware trend, a16z, MIT FutureTech, OpenRouter effective price paid, and Alphabet serving cost.
- Other sections: 28 hardware claims (Nvidia 14, Google 4, AMD 4, AWS 3, InferenceX independent 3), 30 dated demand points and 14 statements (CEOs and lab posts, roles only).

## Key findings
1. Price at fixed capability falls about 13x per year (47% per quarter; Epoch, 2026-09-22), and 9.5x to 21x depending on the benchmark. A level falls about 75x per year when it is new and 4.7x per year two years later. Other estimates: 5-10x (MIT 2025; an Epoch author, 2026), about 10x (OpenAI CEO, a16z), 40x (OpenAI post, 2025-11).
2. Spend per frontier task is rising, not falling:
   - AA's median output tokens per task went from 35k (v4.3) to 59k (v5).
   - Opus 5.5 at max effort costs 10x its low-effort run for +23 points.
   - MIT finds the price of running frontier models on benchmarks rising 3-18x per year.
   - GPT-5.5 lists at $5/$30, against GPT-5's $1.25/$10.
3. AA top of v5.0.2:
   - Claude Fable 5.2: 65 points at $26.54 per task.
   - GPT-6.2 Astra: 62 at $4.00, and Gemini 4 Neon: 62 at $6.44.
   - Opus 5.5: 59 at $10.04, which is 2.5x Astra's cost per task (my calculation).
   - Anthropic leads on score but has the highest cost per task.
4. The open-weights gap widened under v5. It was 6 points in April 2026 and 3 points on v4.3. On v5.0 it was 12, and today it is 18 (Fable 65 vs Kimi K3.1 Pro 47). Gap points from different index versions are not comparable.
5. Hardware (vendor claims):
   - Nvidia: GB300 has 35x lower cost per token than H200 ($4.20 to $0.12 per 1M) and 50x more tokens per watt. Vera Rubin is up to 10x lower cost per token than Blackwell.
   - Google: TPU 8i gives up to 80% better perf per dollar than Ironwood.
   - AWS: Trn3 serves more than 5x the tokens per MW of Trn2.
   - AMD: Helios gives up to 30% more tokens per dollar than Vera Rubin.
   - Independent (InferenceX): Kimi K3.1 Pro serves at $0.016 per 1M tokens on GB300, against a $0.284 API blend.
6. Demand:
   - Google processed 9.7T tokens per month (2024-05), 480T (2025-05) and 3.2 quadrillion (2026-05).
   - OpenRouter handled 790T tokens in Oct 2026, 76% of them agentic. The effective price paid there fell 57-70% from Jan to Oct 2026.

## Confidence
- High: AA rows, lab self-reported anchors and vendor claims, all read on official or first-party pages. Every key number is verified on a fetched page.
- Medium:
  - Anchor values listed in a rival lab's table (tag E).
  - Sources seen only through search excerpts: ids 29, 31, 34, 59, 60 and 64.
  - Open-weight flags inferred from InferenceX self-hosting.
- Unverified: AMD's "18x lower cost per 1M tokens" claim for MI455X (the page timed out twice) and AMD's critique of Nvidia's 35x claim.

## Conflicts (12 in the JSON)
The main ones: the v4.3 vs v5 gap (3 vs 12 points on the same day), AA score drift within v5, Kimi K3.1 Pro's open-weight status, Trainium3 at 4x vs "40%" energy efficiency, and GPT-5.4 GPQA at 92.8 vs 93.0.

## Gaps
- AA's blended price and total cost-to-run were not in the page text, and AA's blend ratio is unverified. A blended price can be joined from the price lanes.
- Progress Index values were not in the page text.
- GLM-5.4 and Claude Mythos are absent from AA.
- No coding benchmark chains all the way from 2023 to 2026.
- No official multipliers were found for Rubin Ultra, Feynman, MI500 or Trainium4.
- Many anchor release dates are null (join from the price lanes).
- Microsoft and OpenAI have no 2026 token-volume series beyond 2026-03.

## Notes
- web.archive.org was unreachable, so no archived snapshots were used.
- Some source URLs contain names; all text fields use roles only. Three URLs contain a person's name (ids 13, 15, 18) and one URL slug names a newsletter (id 9). The main session may want to show domains only.
- The OpenRouter Oct-2026 page had embedded instructions in its sign-up block. I ignored them.
- Budget used: 66 fetches (including 2 timeouts and 1 blocked archive) and 27 searches.
