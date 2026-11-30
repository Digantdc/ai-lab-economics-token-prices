"""model_labs.py — token prices (past/now/outlook), price per capability, plans, lab economics -> data/labs.json (labs-v1).

Inputs: research/prices_us_a.json, prices_us_b.json, prices_china.json (price schema), cost_curve.json (L6), plans.json (L4),
labs_fin.json (L5), ant_s1.json (filing). Tolerant to missing lanes: whatever exists is modelled; gaps are listed.
Run: python3 model_labs.py
"""
import json, math, os, re, datetime as dt
from collections import defaultdict

H = os.path.dirname(os.path.abspath(__file__))
RS = os.path.join(H, 'research')
TODAY = '2026-11-30'


def load(name):
    p = os.path.join(RS, name)
    if not os.path.exists(p):
        return None
    try:
        return json.load(open(p))
    except Exception as e:
        print('BAD JSON', name, e)
        return None


def num(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def d2y(s):
    """'2024-03-04' | '2024-03' | '2024' -> fractional year"""
    if not s:
        return None
    m = re.match(r'(\d{4})(?:-(\d{1,2}))?(?:-(\d{1,2}))?', str(s))
    if not m:
        return None
    y, mo, d = int(m.group(1)), int(m.group(2) or 7), int(m.group(3) or 15)
    try:
        return y + (dt.date(y, mo, min(d, 28)).timetuple().tm_yday - 1) / 365.25
    except ValueError:
        return y + (mo - 1) / 12.0


def blend(p):
    """Artificial Analysis convention: 3 parts input, 1 part output, USD per 1M tokens."""
    i, o = num(p.get('in')), num(p.get('out'))
    if i is None or o is None:
        return None
    return round((3 * i + o) / 4.0, 4)


LAB_ID = {'anthropic': 'anthropic', 'openai': 'openai', 'google': 'google', 'meta': 'meta', 'xai': 'spacexai', 'spacexai': 'spacexai',
          'spacex.ai': 'spacexai', 'deepseek': 'deepseek', 'alibaba': 'alibaba', 'qwen': 'alibaba', 'moonshot': 'moonshot', 'kimi': 'moonshot',
          'zhipu': 'zhipu', 'z.ai': 'zhipu', 'minimax': 'minimax', 'bytedance': 'bytedance', 'baidu': 'baidu', 'tencent': 'tencent'}


def lab_id(name):
    n = (name or '').lower()
    for k, v in LAB_ID.items():
        if k in n:
            return v
    return re.sub(r'[^a-z0-9]+', '', n) or 'other'


def norm_models(doc, lane):
    out, srcmap = [], {}
    if not doc:
        return out, srcmap
    for s in doc.get('sources', []) or []:
        srcmap[f"{lane}:{s.get('id')}"] = s
    for m in doc.get('models', []) or []:
        prices = []
        for p in m.get('prices') or []:
            b = blend(p)
            if b is None:
                continue
            prices.append({'from': p.get('from') or m.get('released'), 'in': num(p.get('in')), 'out': num(p.get('out')),
                           'cr': num(p.get('cache_read')), 'cw': num(p.get('cache_write')), 'batch': num(p.get('batch')),
                           'blend': b, 'tag': p.get('tag') or m.get('tag') or 'R', 'native': p.get('native'),
                           'src': [f'{lane}:{x}' for x in (p.get('src') or m.get('src') or [])], 'note': p.get('note') or ''})
        prices.sort(key=lambda p: d2y(p['from']) or 0)
        if not prices or d2y(m.get('released') or prices[0]['from']) is None:
            if prices: print('  no date, skipped:', m.get('lab'), m.get('model'), m.get('released'))
            continue
        lid = lab_id(m.get('lab'))
        out.append({'id': f"{lid}/{re.sub(r'[^a-z0-9]+', '-', (m.get('model') or '').lower()).strip('-')}", 'lab': lid, 'lab_name': m.get('lab'),
                    'model': m.get('model'), 'api_id': m.get('api_id'), 'tier': (m.get('tier') or 'workhorse').lower(), 'kind': m.get('kind'),
                    'open': bool(m.get('open_weight')), 'released': m.get('released') or prices[0]['from'], 'retired': m.get('retired'),
                    'ctx_k': num(m.get('context_k')), 'prices': prices, 'long_ctx': m.get('long_ctx') or [], 'hosted': m.get('hosted') or [],
                    'note': m.get('note') or '', 'lane': lane, 'src': [f'{lane}:{x}' for x in (m.get('src') or [])]})
    return out, srcmap


def price_at(m, y):
    """the model's blended list price in force at fractional year y (None before launch / after retirement)"""
    r0, rt = d2y(m['released']), d2y(m['retired'])
    if r0 is None or y < r0 - 1e-6 or (rt is not None and y > rt):
        return None
    cur = None
    for p in m['prices']:
        py = d2y(p['from']) or r0
        if py <= y + 1e-6:
            cur = p
    return cur or m['prices'][0]


def tier_series(models):
    """per lab and tier: step points of the CURRENT flagship's blended price (newest released, not retired)"""
    by = defaultdict(list)
    for m in models:
        if m['open'] and m['lab'] in ('openai', 'google'):     # gpt-oss / gemma are not the lab's priced tiers
            continue
        by[(m['lab'], m['tier'])].append(m)
    series, gens = {}, []
    for (lab, tier), ms in by.items():
        ms.sort(key=lambda m: d2y(m['released']) or 0)
        events = sorted(x for x in ({d2y(m['released']) for m in ms} | {d2y(p['from']) for m in ms for p in m['prices'] if p['from']}) if x is not None)
        pts, last = [], None
        for y in events:
            live = [m for m in ms if (d2y(m['released']) or 9e9) <= y + 1e-6 and (d2y(m['retired']) is None or d2y(m['retired']) > y)]
            if not live:
                continue
            flag = live[-1]
            p = price_at(flag, y)
            if p and (not pts or pts[-1][1] != p['blend'] or pts[-1][2] != flag['model']):
                pts.append([round(y, 3), p['blend'], flag['model'], p['in'], p['out']])
        series.setdefault(lab, {})[tier] = pts
        for a, b in zip(ms, ms[1:]):
            pa, pb = a['prices'][0]['blend'], b['prices'][0]['blend']
            pa_now = price_at(a, d2y(b['released']) or 0)
            gens.append({'lab': lab, 'tier': tier, 'from': a['model'], 'to': b['model'], 'date': b['released'],
                         'pct_vs_launch': round((pb / pa - 1) * 100, 1) if pa else None,
                         'pct_vs_then': round((pb / pa_now['blend'] - 1) * 100, 1) if pa_now and pa_now['blend'] else None})
    return series, gens


def loglin(points):
    """annual % change of a log-linear fit through (year, price) points"""
    pts = [(x, math.log(y)) for x, y in points if y and y > 0]
    if len(pts) < 3:
        return None
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts)
    if sxx <= 0:
        return None
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sxx
    return round((math.exp(slope) - 1) * 100, 1)


def main():
    docs = {'L2a': load('prices_us_a.json'), 'L2b': load('prices_us_b.json'), 'L3': load('prices_china.json')}
    models, srcs, gaps = [], {}, []
    for lane, d in docs.items():
        ms, sm = norm_models(d, lane)
        models += ms; srcs.update(sm)
        if not d:
            gaps.append(f'{lane} missing')
        else:
            gaps += [f'{lane}: {g}' for g in (d.get('gaps') or [])][:12]
    series, gens = tier_series(models)
    decline = []
    for lab, tiers in series.items():
        for tier, pts in tiers.items():
            v = loglin([(p[0], p[1]) for p in pts])
            if v is not None:
                decline.append({'lab': lab, 'tier': tier, 'pct_per_year': v, 'n': len(pts), 'span': [pts[0][0], pts[-1][0]]})
    now_y = d2y(TODAY)
    lineup = []
    for m in models:
        p = price_at(m, now_y)
        if p:
            lineup.append({'id': m['id'], 'lab': m['lab'], 'model': m['model'], 'tier': m['tier'], 'open': m['open'], 'released': m['released'],
                           'in': p['in'], 'out': p['out'], 'cr': p['cr'], 'batch': p['batch'], 'blend': p['blend'], 'ctx_k': m['ctx_k'],
                           'launch_blend': m['prices'][0]['blend']})
    out = {'schema': 'labs-v1', 'as_of': TODAY, 'models': models, 'series': series, 'gen_changes': gens, 'decline': decline,
           'lineup_now': lineup, 'sources': srcs, 'gaps': gaps}
    os.makedirs(os.path.join(H, 'data'), exist_ok=True)
    json.dump(out, open(os.path.join(H, 'data/labs_prices.json'), 'w'), indent=1)
    print('models', len(models), 'labs', sorted(series), 'gens', len(gens), 'live now', len(lineup))
    for d in sorted(decline, key=lambda d: (d['lab'], d['tier'])):
        print('  decline', d)


if __name__ == '__main__':
    main()


# =============================================================== FULL BUILD (labs-v1) — prices + capability + outlook + plans + fin
PREMIUM = {'openai': r'\bpro\b|gpt-4\.5', 'anthropic': r'mythos', 'spacexai': r'heavy', 'google': r'deep ?think'}
SKIP_SERIES = r'codex|latest|alias|highspeed|thinking turbo|vision|\b16k\b|\b32k\b|k2 turbo'
LABS = [
    {'id': 'anthropic', 'name': 'Anthropic', 'tickers': ['ANT'], 'status': 'public', 'note': 'Claude; listed 2026-11-19 (Nasdaq: ANT)'},
    {'id': 'openai', 'name': 'OpenAI', 'tickers': [], 'status': 'private', 'note': 'GPT; Microsoft owns ~24-27%'},
    {'id': 'google', 'name': 'Google', 'tickers': ['GOOGL', 'GOOG'], 'status': 'segment', 'note': 'Gemini (Google DeepMind, Alphabet)'},
    {'id': 'meta', 'name': 'Meta', 'tickers': ['META'], 'status': 'segment', 'note': 'Llama (open) and Muse (2026, closed)'},
    {'id': 'spacexai', 'name': 'SpaceXAI', 'tickers': ['SPCX'], 'status': 'segment', 'note': 'Grok; formerly xAI, a SpaceX segment'},
    {'id': 'alibaba', 'name': 'Alibaba Qwen', 'tickers': ['BABA', '9988.HK'], 'status': 'segment', 'note': 'Qwen (open weights + API)'},
    {'id': 'deepseek', 'name': 'DeepSeek', 'tickers': [], 'status': 'private', 'note': 'open weights; first outside round Jul-2026'},
    {'id': 'moonshot', 'name': 'Moonshot (Kimi)', 'tickers': [], 'status': 'private', 'note': 'Kimi; HK IPO expected'},
    {'id': 'zhipu', 'name': 'Zhipu (Z.ai)', 'tickers': ['2513.HK'], 'status': 'public', 'note': 'GLM; listed in Hong Kong 2026-01-08'},
    {'id': 'minimax', 'name': 'MiniMax', 'tickers': ['0100.HK'], 'status': 'public', 'note': 'listed in Hong Kong 2026-01-09'},
]
COVERED = {'ANT': 'anthropic', 'GOOGL': 'google', 'GOOG': 'google', 'META': 'meta', 'SPCX': 'spacexai', 'MSFT': 'openai', 'AMZN': 'anthropic',
           'BABA': 'alibaba', '9988.HK': 'alibaba', '2513.HK': 'zhipu', '0100.HK': 'minimax'}
COVER_NOTE = {'MSFT': 'OpenAI models: Microsoft owns ~24-27% of OpenAI', 'AMZN': 'Anthropic models: Amazon owns 14.6% of Anthropic (23.6% if its notes convert)'}


def curate(models):
    for m in models:
        nm = (m['model'] or '').lower()
        pat = PREMIUM.get(m['lab'])
        if pat and re.search(pat, nm):
            m['tier'] = 'premium'
        m['series_ok'] = not re.search(SKIP_SERIES, nm)
        m['prices'] = [p for p in m['prices'] if p['blend'] and p['blend'] > 0] or m['prices']
    return models


def vs_ago(series):
    out = []
    now = d2y(TODAY)
    for lab, tiers in series.items():
        for tier, pts in tiers.items():
            if not pts:
                continue
            row = {'lab': lab, 'tier': tier, 'now': {'model': pts[-1][2], 'blend': pts[-1][1], 'in': pts[-1][3], 'out': pts[-1][4]}}
            for k, yrs in (('y1', 1), ('y2', 2), ('y3', 3)):
                past = [p for p in pts if p[0] <= now - yrs + 1e-6]
                if past:
                    p = past[-1]
                    row[k] = {'model': p[2], 'blend': p[1], 'in': p[3], 'out': p[4], 'pct': round((pts[-1][1] / p[1] - 1) * 100, 0)}
            out.append(row)
    return out


# Plan value ranges, from the formulas in research/plans.json (agent-hours or tokens a week x 4.33 weeks x unit price).
PRO_RANGE = (50 * 4.33 * 0.98, 100 * 4.33 * 0.98)            # Claude Pro: 50-100 agent-hours a week at Sonnet 5.5 API prices
PLUS_RANGE = (3.67 * 44, 3.89 * 44)                          # ChatGPT Plus: $3.67-3.89 a 5-hour window x 44 windows a month
PLAN_MULT = {('anthropic', 'Pro'): (PRO_RANGE, 1), ('anthropic', 'Max (formerly Max 5x)'): (PRO_RANGE, 5), ('anthropic', 'Ultra'): (PRO_RANGE, 10),
             ('anthropic', 'Team Standard seat'): (PRO_RANGE, 1.25), ('anthropic', 'Team Premium seat'): (PRO_RANGE, 6.25),
             ('openai', 'ChatGPT Plus'): (PLUS_RANGE, 1), ('openai', 'ChatGPT Business (formerly Team)'): (PLUS_RANGE, 1), ('openai', 'ChatGPT Pro 100'): (PLUS_RANGE, 10),
             ('openai', 'ChatGPT Pro 200 (Pro)'): (PLUS_RANGE, 20), ('openai', 'ChatGPT Pro 500'): (PLUS_RANGE, 50)}


def plan_value(p):
    """(lo, hi, included API credits, note). Included credits and 'reference only' rows are NOT usage estimates; 2025-price rows give way to current ones."""
    rows = [a for a in (p.get('api_equiv') or []) if num(a.get('usd_mo'))]
    basis = lambda a: str(a.get('basis') or '')
    credit = [a for a in rows if re.search(r'included monthly|pooled credits', basis(a), re.I)]
    use = [a for a in rows if a not in credit and not re.search(r'reference only', basis(a), re.I)]
    use = [a for a in use if not re.search(r'Sonnet 4\b', basis(a))] or use
    credits = sum(num(a['usd_mo']) for a in credit) or None
    if not use:
        return None, None, credits, ''
    mid = num(use[0]['usd_mo']); note = str(use[0].get('note') or use[0].get('basis') or '')
    key = (lab_id(p.get('lab')), p.get('plan'))
    m = re.match(r'\s*([\d.]+)\s*\.\.\s*([\d.]+)\s*(?:h|M)?\s*x\s*4\.33\s*x\s*\$([\d.]+)', note)
    if key in PLAN_MULT:
        (lo, hi), k = PLAN_MULT[key]; lo, hi = lo * k, hi * k
    elif m:
        a_, b_, c_ = (float(x) for x in m.groups()); lo, hi = a_ * 4.33 * c_, b_ * 4.33 * c_
    else:
        lo = hi = mid
    assert abs((lo + hi) / 2 / mid - 1) < 0.02, (key, lo, hi, mid, 'range does not centre on the researched figure')
    return round(lo), round(hi), credits, note


def build_full():
    docs = {'L2a': load('prices_us_a.json'), 'L2b': load('prices_us_b.json'), 'L3': load('prices_china.json')}
    models, srcs = [], {}
    for lane, d in docs.items():
        ms, sm = norm_models(d, lane); models += ms; srcs.update(sm)
    models = curate(models)
    series, gens = tier_series([m for m in models if m['series_ok']])
    decl = []
    for lab, tiers in series.items():
        for tier, pts in tiers.items():
            if len(pts) >= 4 and pts[-1][0] - pts[0][0] >= 1.5:
                v = loglin([(p[0], p[1]) for p in pts])
                if v is not None:
                    decl.append({'lab': lab, 'tier': tier, 'pct_per_year': v, 'n': len(pts), 'span': [pts[0][0], pts[-1][0]]})
    now_y = d2y(TODAY)
    lineup = []
    for m in models:
        p = price_at(m, now_y)
        if p:
            lineup.append({'id': m['id'], 'lab': m['lab'], 'model': m['model'], 'tier': m['tier'], 'open': m['open'], 'released': m['released'],
                           'in': p['in'], 'out': p['out'], 'cr': p['cr'], 'batch': p['batch'], 'blend': p['blend'], 'ctx_k': m['ctx_k'],
                           'launch_blend': m['prices'][0]['blend'], 'tag': p['tag']})
    # ---- capability per $ (AA v5.x; cost per task as published) joined to list prices by name
    cc = load('cost_curve.json') or {}
    aa = cc.get('aa') or {}
    for s_ in cc.get('sources', []):
        srcs[f"L6:{s_.get('id')}"] = s_
    def key(s): return re.sub(r'[^a-z0-9.]+', '', re.sub(r'\(.*?\)', '', (s or '').lower()))
    lk = {key(x['model']): x for x in lineup}
    caprows = []
    for r in aa.get('rows', []):
        k = key(r.get('model'))
        hit = lk.get(k) or next((v for kk, v in lk.items() if kk and (kk.startswith(k) or k.startswith(kk))), None)
        caprows.append({'lab': lab_id(r.get('lab')), 'model': r.get('model'), 'score': r.get('score'), 'version': r.get('version'),
                        'cost_per_task': r.get('cost_per_task_usd'), 'open': bool(r.get('open_weight')), 'src': r.get('src') or [],
                        'in': hit and hit['in'], 'out': hit and hit['out'], 'blend': hit and hit['blend'], 'note': r.get('note', '')})
    capability = {'version': aa.get('version'), 'date': aa.get('date'), 'note': aa.get('version_note'), 'rows': caprows, 'gap_series': aa.get('gap_series', [])}
    # ---- outlook (E): bands from the cost-decline studies; frontier list price from the labs' own history
    st = cc.get('studies', [])
    years = [2026, 2027, 2028, 2029, 2030]
    top_now = max((x for x in lineup if x['tier'] in ('frontier', 'premium') and x['lab'] in ('anthropic', 'openai', 'google')), key=lambda x: x['blend'] or 0, default=None)
    ref_blend = 16.0   # Fable 5.2 and GPT-6.2 Astra both list at $8/$40 -> blend $16 per 1M
    def path(start, factor): return [round(start / factor ** i, 4) for i in range(5)]
    outlook = {
        'years': years, 'ref_blend': ref_blend,
        'fixed_capability': {'lo': path(ref_blend, 4.7), 'base': path(ref_blend, 13.0), 'hi': path(ref_blend, 20.7),
                             'note': "Price of TODAY's frontier capability level, if it falls 4.7x / 13x / 20.7x a year (Epoch 2026-09: ~13x a year, 9.5-21x by benchmark; a level is ~75x cheaper in its first year, ~4.7x two years on)"},
        'frontier_list': {'lo': [round(ref_blend * 0.75 ** i, 2) for i in range(5)], 'base': [round(ref_blend * 0.92 ** i, 2) for i in range(5)],
                          'hi': [round(ref_blend * 1.10 ** i, 2) for i in range(5)],
                          'note': 'List price of the BEST model each year: 2023-26 history shows new top tiers launching at $8-15 input / $40-75 output while older tiers are cut; base assumes -8% a year, range -25% to +10%'},
        'per_task': {'note': 'Spend per frontier task is rising, not falling: AA median output tokens per task 35k -> 59k at the v5 switch; max-effort runs cost ~10x low effort for +23 points; MIT finds the cost to run frontier benchmarks rising 3-18x a year',
                     'tokens_per_task_growth_x': [1.0, 1.7, 2.6, 3.6, 4.5]},
        'studies': st, 'hardware': cc.get('hardware', []), 'demand': cc.get('demand', []),
        'method': 'Bands are our arithmetic on published studies (tag E). Hardware rows are vendor claims (R for the vendor, not independently verified unless marked).',
    }
    # ---- plans (L4): official multiple + derived API value per $1 of plan
    pl = load('plans.json') or {}
    plans = []
    for p in pl.get('plans', []):
        lo, hi, credits, vnote = plan_value(p)
        usd = num(p.get('usd_mo'))
        mo = p.get('multiple_of') or {}
        plans.append({'lab': lab_id(p.get('lab')), 'lab_name': p.get('lab'), 'plan': p.get('plan'), 'usd_mo': usd, 'usd_mo_annual': num(p.get('usd_mo_annual')),
                      'mult': num(mo.get('x')), 'base_plan': mo.get('plan'), 'api_lo': lo, 'api_hi': hi,
                      'value_lo': round(lo / usd, 1) if lo and usd else None, 'value_hi': round(hi / usd, 1) if hi and usd else None,
                      'limits': p.get('limits') or [], 'history': p.get('history') or [], 'launched': p.get('launched'), 'retired': p.get('retired'),
                      'models': p.get('models') or [], 'note': p.get('note') or '', 'api_note': (vnote + (f' Also includes ${credits:.0f} a month of API credits, not counted in this value.' if credits else ''))[:400], 'credits_usd_mo': credits,
                      'tag': ('E' if lo else None), 'src': [f"L4:{x}" for x in (p.get('src') or [])]})
    for s in pl.get('sources', []):
        srcs[f"L4:{s.get('id')}"] = s
    # ---- lab economics (L5 + L3 context + filing)
    fin = json.load(open(os.path.join(H, 'research/labs_fin.json'))) if os.path.exists(os.path.join(H, 'research/labs_fin.json')) else {}
    for s in fin.get('sources', []):
        srcs[f"L5:{s.get('id')}"] = s
    fin_rows = [
        {'lab': 'anthropic', 'run_rate': [81, '2026-10-31', 'R'], 'q_rev': [16.956, 'Q3-2026', 'R'], 'growth': ['+1,206% (9M y/y)', 'R'], 'margin': ['85.5% gross, 12% adj. op. (9M-26); GAAP -4%', 'R'],
         'cash_flow': ['+$6.6B op. cash flow (9M-26)', 'R'], 'cash': [244.6, 'pro forma, with the greenshoe', 'E'], 'commit': ['$900.9B (+$150-175B unfixed)', 'R'],
         'value': ['market (live)', 'R'], 'users': ['11,900 customers at $100k+', 'R'], 'share': [55, 'Menlo 2026', 'P'], 'note': '424B4 2026-11-18'},
        {'lab': 'openai', 'run_rate': [50, '2026-09', 'P'], 'q_rev': [6.7, 'Q2-2026', 'P'], 'growth': ['~3x y/y (Q1-26)', 'P'], 'margin': ['39% gross (Q1-26); op. loss $9.3B on $5.7B', 'P'],
         'cash_flow': ['-$3.7B burn (Q1-26); -$278B planned 2026-30', 'P'], 'cash': [73, '2026-03-31', 'P'], 'commit': ['~$856B compute + infra 2026-30 (was $1.4T)', 'P'],
         'value': [1250, '2026-11-06', 'P'], 'users': ['~1B weekly users; 50M+ paid', 'P'], 'share': [31, 'Menlo 2026', 'P'], 'note': 'private: own statements + press'},
        {'lab': 'spacexai', 'run_rate': [30.2, 'Q3-2026 x4', 'E'], 'q_rev': [7.56, 'Q3-2026', 'R'], 'growth': ['+830% y/y (Q3-26)', 'R'], 'margin': ['first op. profit $0.43B (Q3-26)', 'R'],
         'cash_flow': ['AI capex $40.0B (9M-26)', 'R'], 'cash': [None, '', ''], 'commit': ['renter: Anthropic (424B4: ~$3.1B/mo at full delivery), Google $0.92B/mo', 'R'],
         'value': ['inside SPCX', ''], 'users': ['~550M Grok + X MAU', 'R'], 'share': [None, '', ''], 'note': 'SpaceX filings; compute 1.7 GW'},
        {'lab': 'google', 'run_rate': [None, '', ''], 'q_rev': [None, '', ''], 'growth': ['API tokens 7 -> 32bn/min (Q3-25 -> Q3-26)', 'R'], 'margin': ['serving unit cost -78% in 2025', 'R'],
         'cash_flow': ['2026 capex $195-205B (Alphabet)', 'R'], 'cash': [None, '', ''], 'commit': ['Cloud backlog $561B (Q3-26)', 'R'], 'value': ['inside GOOGL', ''],
         'users': ['Gemini app 1B+ MAU', 'R'], 'share': [9, 'Menlo 2026', 'P'], 'note': 'Alphabet filings and posts'},
        {'lab': 'meta', 'run_rate': [None, '', ''], 'q_rev': [None, '', ''], 'growth': ['Muse models (2026, closed) after Llama 4', 'R'], 'margin': [None, ''], 'cash_flow': ['2026 capex $135-145B', 'R'],
         'cash': [None, '', ''], 'commit': [None, ''], 'value': ['inside META', ''], 'users': [None, ''], 'share': [None, '', ''], 'note': 'Meta filings'},
        {'lab': 'zhipu', 'run_rate': [None, '', ''], 'q_rev': [0.134, 'H1-2026 (CNY 954M)', 'R'], 'growth': ['+400% y/y (H1-26)', 'R'], 'margin': ['26% gross (H1-26)', 'R'],
         'cash_flow': [None, ''], 'cash': [None, '', ''], 'commit': [None, ''], 'value': ['2513.HK (live)', 'R'], 'users': [None, ''], 'share': [None, '', ''], 'note': 'HKEX interim results'},
        {'lab': 'minimax', 'run_rate': [None, '', ''], 'q_rev': [0.117, 'H1-2026', 'R'], 'growth': ['+283% y/y (H1-26)', 'R'], 'margin': ['18% gross; loss $358M (H1-26)', 'R'],
         'cash_flow': [None, ''], 'cash': [None, '', ''], 'commit': [None, ''], 'value': ['0100.HK (live)', 'R'], 'users': [None, ''], 'share': [None, '', ''], 'note': 'HKEX interim results'},
        {'lab': 'moonshot', 'run_rate': [0.3, '2026-06', 'P'], 'q_rev': [None, '', ''], 'growth': [None, ''], 'margin': [None, ''], 'cash_flow': [None, ''], 'cash': [None, '', ''],
         'commit': [None, ''], 'value': [50, '2026-07 (pre-money)', 'P'], 'users': [None, ''], 'share': [None, '', ''], 'note': 'press (Caixin); HK IPO expected'},
        {'lab': 'deepseek', 'run_rate': [None, '', ''], 'q_rev': [None, '', ''], 'growth': [None, ''], 'margin': [None, ''], 'cash_flow': ['first outside round ~$7.4B (Jul-26)', 'P'], 'cash': [None, '', ''],
         'commit': [None, ''], 'value': [52, '2026-07 (post-money, >CNY 350B)', 'P'], 'users': [None, ''], 'share': [None, '', ''], 'note': "per a listed investor's filing (Caixin)"},
    ]
    # ---- verdicts (computed)
    va = vs_ago(series)
    verdicts = {}
    for L in LABS:
        lid = L['id']
        fr = next((r for r in va if r['lab'] == lid and r['tier'] == 'frontier'), None)
        cap = sorted([c for c in caprows if c['lab'] == lid and c['score'] is not None], key=lambda c: -c['score'])
        cheap = sorted([x for x in lineup if x['lab'] == lid and x['blend']], key=lambda x: x['blend'])
        bits = []
        if fr:
            n = fr['now']; s = f"{L['name']}'s flagship {n['model']} lists at ${n['in']:g}/${n['out']:g} per 1M tokens"
            if fr.get('y1'):
                s += f" ({fr['y1']['pct']:+.0f}% vs {fr['y1']['model']} a year ago)"
            bits.append(s)
        if cap:
            c = cap[0]; bits.append(f"its best Artificial Analysis v5 score is {c['score']} ({c['model'].split(' (')[0]})" + (f" at ${c['cost_per_task']:g} per task" if c['cost_per_task'] else ''))
        if cheap:
            bits.append(f"its cheapest live model is {cheap[0]['model']} at ${cheap[0]['in']:g}/${cheap[0]['out']:g}")
        verdicts[lid] = '; '.join(bits) + '.' if bits else ''
    out = {'schema': 'labs-v1', 'as_of': TODAY, 'labs': LABS, 'covered': COVERED, 'cover_note': COVER_NOTE,
           'models': models, 'lineup_now': lineup, 'series': series, 'gen_changes': gens, 'vs_ago': va, 'decline': decl,
           'capability': capability, 'outlook': outlook, 'plans': plans, 'plan_events': pl.get('lab_events', []), 'plan_method': pl.get('method'),
           'plan_assumptions': pl.get('assumptions'), 'fin': {'rows': fin_rows, 'usage_share': fin.get('usage_share', []), 'token_statements': fin.get('token_statements', [])},
           'verdicts': verdicts, 'sources': srcs,
           'gaps': ['web.archive.org was blocked to the research lanes: past prices come from launch posts, docs and press',
                    'AA v5 publishes cost per task, not blended price; list prices are joined by model name',
                    'Plan API-equivalents are estimates (tokens per hour/prompt assumptions shown per plan)']}
    json.dump(out, open(os.path.join(H, 'data/labs.json'), 'w'), indent=1)
    print('labs.json:', len(models), 'models,', len(lineup), 'live,', len(plans), 'plans,', len(caprows), 'AA rows,', len(fin_rows), 'fin rows')
    for k, v in verdicts.items():
        print(' ', k, '|', v[:230])
    for r in va:
        if r['tier'] in ('frontier', 'small') and r['lab'] in ('anthropic', 'openai', 'google', 'spacexai', 'deepseek'):
            print('  vs_ago', r['lab'], r['tier'], r['now']['model'], r['now']['blend'], {k: (r[k]['model'], r[k]['pct']) for k in ('y1', 'y2', 'y3') if k in r})
    print('  decline', [(d['lab'], d['tier'], d['pct_per_year']) for d in decl])


if __name__ == '__main__':
    build_full()
