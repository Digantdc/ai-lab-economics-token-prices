"""model_case.py — Anthropic (ANT) case file from the 424B4 facts -> data/case_ANT.json (schema: case-v1).

Everything here is either R (filing), or E (our estimate, with the method in the text). No fair values: the page
shows what the price implies vs what each scenario delivers (Capital-style read). Run: python3 model_case.py
"""
import json, math, os

H = os.path.dirname(os.path.abspath(__file__))
S1 = json.load(open(os.path.join(H, 'research/ant_s1.json')))
CL = json.load(open(os.path.join(H, 'research/claims_writeup_a.json')))
A, Q, SH, BS, CM = S1['annual'], S1['quarterly'], S1['shares'], S1['bs'], S1['commitments']
bn = lambda m: None if m is None else round(m / 1000.0, 3)
r1 = lambda x, n=1: None if x is None else round(x, n)

# ---------------------------------------------------------------- price basis (build recomputes with the live price)
REF_PRICE, REF_DATE = 91.88, '2026-11-27'
price = {
    'ref_price': REF_PRICE, 'ref_date': REF_DATE, 'ipo_price': 83.0,
    'shares_legal': SH['total_post_shoe'] / 1e9, 'shares_legal_shoe': SH['total_post_shoe'] / 1e9,
    'fd_parts': [   # build: options use the treasury method at the live price
        {'k': 'Shares outstanding after the IPO, greenshoe and placement', 'v': SH['total_post_shoe'] / 1e9, 'tag': 'R'},
        {'k': 'Stock options', 'v': SH['options'] / 1e9, 'strike': SH['options_waep'], 'tsm': True, 'tag': 'R',
         'note': 'treasury method at the live price (average strike $2.91)'},
        {'k': 'Unvested RSUs (incl. grants after Sep 30)', 'v': (SH['rsus_unvested'] + SH['rsus_post_sep30']) / 1e9, 'tag': 'R'},
        {'k': 'Amazon notes not yet converted (12% ownership cap)', 'v': SH['amazon_notes_shares_unconverted'] / 1e9, 'tag': 'R'},
        {'k': 'Donation-matching obligation + November issuance', 'v': (SH['vested_matching_obligation_class_n'] + SH['matching_issuance_post_sep30']) / 1e9, 'tag': 'R'},
    ],
    'shoe_shares': None, 'shoe_cash': None,      # exercised in full (8-K item 8.01): already in the share count and cash
    'net_cash': round(bn(BS['cash_sti'][2]) + 12.2, 2), 'net_cash_note': 'Pro forma as adjusted cash + short-term investments ($232.4B: IPO + placement, after $4.3B RSU tax) plus $12.2B from the greenshoe, exercised in full; '
        'no drawn debt; Amazon notes counted as shares; finance leases ($1.95B) ignored',
    'note': 'Public Benefit Fund shares (0.85B Class N) are legally outstanding but held by a subsidiary; counted here because the plan is to give them away.',
}


def fd_shares(p):
    s = 0.0
    for x in price['fd_parts']:
        s += x['v'] * (1 - x['strike'] / p) if x.get('tsm') else x['v']
    return s


# ---------------------------------------------------------------- unit economics (R)
rev9, co9 = A['revenue'][4], A['compute_infra'][4]
per_dollar = {
    'period': '9M-2026', 'rows': [
        {'k': 'Compute and infrastructure', 'v': co9 / rev9, 'kind': 'cost'},
        {'k': 'Sales, marketing and partners', 'v': A['sales_mkt_partners'][4] / rev9, 'kind': 'cost'},
        {'k': 'Other operating (cash)', 'v': (A['other_opadmin'][4] - A['noncash_charity'][4]) / rev9, 'kind': 'cost'},
        {'k': 'Personnel (cash)', 'v': (A['personnel'][4] - A['sbc'][4]) / rev9, 'kind': 'cost'},
        {'k': 'Stock comp (non-cash)', 'v': A['sbc'][4] / rev9, 'kind': 'noncash'},
        {'k': 'Donation matching in shares (non-cash)', 'v': A['noncash_charity'][4] / rev9, 'kind': 'noncash'},
    ],
    'gaap_op_margin': A['op_income'][4] / rev9, 'adj_op_margin': A['adj_op_income'][4] / rev9,
    'note': 'By type of cost. Compute here covers serving customers, free users, training and internal use. By function (Note 8), cost of revenue is only $0.14 of each $1: an 85.5% gross margin.',
}
qcols = Q['cols']
qser = {k: [bn(v) for v in Q[k]] for k in ('revenue', 'compute_infra', 'personnel', 'sales_mkt_partners', 'other_opadmin', 'op_income', 'net_income', 'sbc', 'fv_change_notes', 'other_income')}
qser['rev_per_compute'] = [r1(a / b, 2) for a, b in zip(Q['revenue'], Q['compute_infra'])]
qser['compute_pct'] = Q['compute_pct_rev']
qser['smp_pct'] = Q['smp_pct_rev']
qser['op_margin_pct'] = Q['op_margin_pct']; qser['adj_op_margin_pct'] = Q['adj_op_margin_pct']
qser['qoq_pct'] = [None] + [r1((b / a - 1) * 100, 0) for a, b in zip(Q['revenue'], Q['revenue'][1:])]
FN = S1['functional']; H1 = FN['h1_26']; QREV = Q['revenue']
gm = lambda rev, cor: r1((1 - cor / rev) * 100, 1)
q3 = {k: FN[k][4] - H1[k] for k in ('cost_of_revenue', 'rnd', 'sales_marketing', 'ga')}
assert sum(q3.values()) == Q['total_opex'][6], 'Q3 by function must equal reported Q3 operating costs'
functional = {'cols': ['2023', '2024', '2025', '9M-2026'], 'rows': [
        {'k': 'Cost of revenue', 'v': [bn(FN['cost_of_revenue'][i]) for i in (0, 1, 2, 4)]}, {'k': 'R&D', 'v': [bn(FN['rnd'][i]) for i in (0, 1, 2, 4)]},
        {'k': 'Sales and marketing', 'v': [bn(FN['sales_marketing'][i]) for i in (0, 1, 2, 4)]}, {'k': 'General and administrative', 'v': [bn(FN['ga'][i]) for i in (0, 1, 2, 4)]}],
    'gross_margin_pct': [gm(A['revenue'][i], FN['cost_of_revenue'][i]) for i in (0, 1, 2, 4)],
    'rnd_share_pct': [r1(FN['rnd'][i] / A['revenue'][i] * 100, 0) for i in (0, 1, 2, 4)],
    'gm_recent': [{'p': 'H1-2026', 'v': gm(QREV[4] + QREV[5], H1['cost_of_revenue'])}, {'p': 'Q3-2026', 'v': gm(QREV[6], q3['cost_of_revenue'])}],
    'per_dollar_9m26': [{'k': k2, 'v': round(FN[k1][4] / rev9, 4)} for k1, k2 in (('cost_of_revenue', 'Cost of revenue'), ('rnd', 'R&D'), ('sales_marketing', 'Sales and marketing'), ('ga', 'General and administrative'))],
    'q3_26': {k: bn(v) for k, v in q3.items()}, 'tag': 'R', 'note': FN['note'], 'src': [1, 6]}
kpis = [
    {'k': 'Gross margin', 'v': gm(rev9, FN['cost_of_revenue'][4]), 'unit': '%', 'd': '9M-2026', 'tag': 'E', 'note': '1 - cost of revenue $4.8B / revenue $33.2B (Note 8). 39.5% in 2025, 85.7% in Q3-2026. Compute for free users is booked in sales and marketing, so serving every user costs more', 'src': [1, 6]},
    {'k': 'R&D as a share of revenue', 'v': r1(FN['rnd'][4] / rev9 * 100, 0), 'unit': '%', 'd': '9M-2026', 'tag': 'E', 'note': '$19.2B, mostly compute for training, research and internal use; $9.5B in Q3 alone', 'src': [1, 6]},
    {'k': 'Run-rate revenue', 'v': 81, 'unit': '$bn', 'd': '2026-10-31', 'tag': 'R', 'note': 'Up $10B in October. Trailing-28-day usage x13 + monthly subscriptions x12; not GAAP', 'src': [1]},
    {'k': '9M-2026 revenue', 'v': 33.242, 'unit': '$bn', 'd': '2026-09-30', 'tag': 'R', 'note': '+1,206% vs 9M-2025 ($2.545B)', 'src': [1]},
    {'k': 'Revenue per $1 of compute', 'v': r1(Q['revenue'][-1] / Q['compute_infra'][-1], 2), 'unit': 'x', 'd': 'Q3-2026', 'tag': 'E', 'note': 'Revenue / compute and infrastructure; was 0.40x in Q1-2025, 2.08x in Q2-2026', 'src': [1]},
    {'k': 'Adjusted operating margin', 'v': 15, 'unit': '%', 'd': 'Q3-2026', 'tag': 'R', 'note': '19% in Q2, -13% in Q1; 12% for 9M-2026 (GAAP: -4%). Excludes stock comp, donation matching and Bartz', 'src': [1]},
    {'k': 'Operating cash flow', 'v': 6.569, 'unit': '$bn', 'd': '9M-2026', 'tag': 'R', 'note': 'First positive period; -$2.6B in 2025', 'src': [1]},
    {'k': 'Net revenue retention', 'v': 900, 'unit': '%', 'd': '2026-09-30', 'tag': 'R', 'note': 'Existing customers spend 9x what they spent a year earlier', 'src': [1]},
    {'k': 'Customers paying $100k+ a year', 'v': 11900, 'unit': '', 'd': '2026-09-30', 'tag': 'R', 'note': '950 a year earlier; 1,900 at $1M+; ~250 at $10M+', 'src': [1]},
    {'k': 'Top-5 customers share', 'v': 25, 'unit': '%', 'd': '9M-2026', 'tag': 'R', 'note': '36% in Q1-2026 -> 21% in Q3-2026; none above 10%', 'src': [1]},
    {'k': 'Sold through cloud marketplaces', 'v': 44, 'unit': '%', 'd': '9M-2026', 'tag': 'R', 'note': '11% (2023) -> 32% -> 47% (2025) -> 44%; 52% of receivables', 'src': [1]},
    {'k': 'Revenue per employee (TTM)', 'v': 6.6, 'unit': '$m', 'd': '2026-09-30', 'tag': 'R', 'note': '$1.4M a year earlier; ~5,300 staff', 'src': [1]},
]
mix = {'cols': ['2024', '2025', '9M-2026'], 'consumption': [0.288, 3.8, 26.3], 'subscription': [0.098, 0.789, 6.9], 'tag': 'R', 'src': [1]}
ladder = [{'d': '2025-03-31', 'k100': 400}, {'d': '2025-09-30', 'k100': 950}, {'d': '2026-09-30', 'k100': 11900, 'k1m': 1900, 'k10m': 250}]

# ---------------------------------------------------------------- commitments
T = CM['table']
named = CM['named']
buckets = [
    {'k': 'Fixed payment schedule (table)', 'v': bn(T['total'][0]), 'tag': 'R', 'note': 'CSP hosting, purchase commitments, leases already started'},
    {'k': 'Signed leases not yet started', 'v': bn(CM['leases_not_commenced_usd_m']), 'tag': 'R', 'note': 'start 2026-2028; up to 20 years, ~10 on average; includes the Broadcom TPU leases'},
    {'k': 'Signed after September 30', 'v': bn(CM['after_sep30_usd_m']), 'tag': 'R', 'note': 'mainly data-centre leases and CSP hosting'},
    {'k': 'Short-term (one year or less)', 'v': bn(CM['short_term_usd_m'] + CM['after_sep30_short_term_usd_m']), 'tag': 'R', 'note': '$17.4B at Sep 30 + $6.6B signed after'},
]
agg_check = sum(b['v'] for b in buckets)
unfixed = {'lo': 150, 'hi': 175, 'tag': 'R', 'note': 'Arrangements with no fixed dollar amount (e.g. further Google TPUs 2028-2031, AMD MI450 racks), excluded from $900.9B'}
# Annual minimum compute obligation, E: each row states its basis; totals are what the scenarios must carry.
YRS = [2027, 2028, 2029, 2030]
oblig_rows = [
    {'k': 'Fixed schedule (filing table)', 'tag': 'R', 'v': [29.2, 44.4, 47.8, 45.1]},
    {'k': 'Short-term contracts, incl. SpaceXAI minimums', 'tag': 'E', 'v': [12.0, 0.0, 0.0, 0.0], 'note': 'half of the $24.0B short-term line; the other half falls in Q4-2026'},
    {'k': 'Broadcom TPU finance leases ($161.2B over 5 years)', 'tag': 'E', 'v': [12.0, 28.0, 32.2, 32.2], 'note': 'ramp as racks go live 2026-2028'},
    {'k': 'Other signed leases not yet started (~$290B)', 'tag': 'E', 'v': [12.5, 20.0, 25.0, 27.8], 'note': 'start 2026-2028, long terms'},
    {'k': 'Signed after Sep 30 ($105.7B)', 'tag': 'E', 'v': [12.3, 15.6, 18.0, 20.0], 'note': 'data-centre leases and hosting'},
    {'k': 'Optional: SpaceXAI beyond its minimums ($3.1B/month)', 'tag': 'E', 'v': [25.2, 37.2, 33.0, 0.0], 'exit': True, 'outside': True,
     'note': 'Cancellable by either side on 90 days\' notice after Jan/Mar 2027. Our reading: outside the $900.9B, which counts contracts cancellable within a year only at minimum payments. The filing does not say so outright.'},
    {'k': 'No fixed price: Google TPUs, AMD racks', 'tag': 'E', 'v': [3.0, 11.0, 26.0, 33.0], 'outside': True, 'note': 'part of the $150-175B the filing leaves out of the $900.9B; pace is ours'},
]
LOCKED_Q4_26, LOCKED_2027_Q = 17.5, [17.6, 17.7, 17.9, 24.8]
locked = [round(sum(r['v'][i] for r in oblig_rows if not r.get('outside')), 1) for i in range(4)]
assert abs(sum(LOCKED_2027_Q) - locked[0]) < 0.05, 'the 2027 quarters must add up to the 2027 locked total'
assert abs(LOCKED_Q4_26 + sum(locked) - bn(CM['before_2031_usd_m'])) < 0.06, 'locked book must equal the filing total due before 2031'
assert abs(LOCKED_Q4_26 + sum(LOCKED_2027_Q[:3]) - bn(CM['next_12m_usd_m'])) < 0.06, 'locked book must equal the filing total due in 12 months'
oblig_total = [round(sum(r['v'][i] for r in oblig_rows), 1) for i in range(4)]
oblig_exitable = [r['v'] for r in oblig_rows if r.get('exit')][0]
commit = {
    'total': bn(CM['aggregate_usd_m']), 'total_first_amend': bn(CM['aggregate_s1a1_usd_m']), 'buckets': buckets, 'bucket_sum': round(agg_check, 1),
    'unfixed': unfixed, 'before_2031': bn(CM['before_2031_usd_m']), 'terminable': bn(CM['terminable_or_contingent_usd_m']), 'next12': bn(CM['next_12m_usd_m']), 'next12_contingent': bn(CM['next_12m_contingent_usd_m']),
    'table': {'cols': T['cols'], 'rows': [{'k': 'Purchase commitments', 'v': [bn(x) for x in T['purchase_commitments']]},
                                           {'k': 'Operating leases', 'v': [bn(x) for x in T['operating_leases']]},
                                           {'k': 'Finance leases', 'v': [bn(x) for x in T['finance_leases']]}],
              'total': [bn(x) for x in T['total']], 'tag': 'R'},
    'ledger': named,
    'annual': {'years': YRS, 'rows': oblig_rows, 'total': oblig_total, 'exitable': oblig_exitable, 'locked': locked, 'locked_q4_2026': LOCKED_Q4_26,
               'method': 'The locked rows are tied to two totals in the filing: $70.7B due in the 12 months after Sep 30, 2026 and $451.6B due before 2031 '
                         '(Q4-2026 to 2030: 17.5 + 78.0 + 108.0 + 123.0 + 125.1). How they split between rows is our estimate. SpaceXAI beyond its minimums '
                         'and capacity with no fixed price sit outside the $900.9B.'},
    'exits': [
        {'d': '2027-01', 'k': 'SpaceXAI first agreement leaves its non-cancellable period', 'v': None},
        {'d': '2027-03', 'k': 'All SpaceXAI agreements cancellable on 90 days\' notice (~$37B a year)', 'v': 37.2},
        {'d': '2026-11', 'k': 'Lambda $34.9B agreement already terminable by either side (lease deadline missed)', 'v': 34.9},
    ],
    'compute_2026_est': 31.0, 'compute_2026_note': '9M $18.8B + Q4 at roughly the Q3 rate plus SpaceXAI ramp',
}

# ---------------------------------------------------------------- scenarios (E): monthly run-rate growth that fades
# month 0 = Oct-2026 (run-rate $81B at month end). Revenue in a month = average run-rate over the month / 12.
SCEN = {
    'bear': {'label': 'Bear', 'g0': 0.015, 'fade': 0.10, 'compute_ratio': [0.60, 0.58, 0.56, 0.55], 'cash_opex': [0.28, 0.28, 0.27, 0.27],
             'capex': 0.02, 'cut_spacex': '2027-07', 'tax': [0, 0, 0, 0],
             'levers': {'lambda_cut': [4.4, 4.4, 4.4, 4.4], 'unfixed_share': 0.5},
             'story': 'Price war and open-weight catch-up: run-rate stalls near $90B. Management pulls every lever it has (exits SpaceXAI at the first window, ends the terminable Lambda deal, defers half the unfixed TPU/AMD capacity), but the locked leases and cloud minimums still exceed revenue.'},
    'base': {'label': 'Base', 'g0': 0.08, 'fade': 0.04, 'compute_ratio': [0.55, 0.50, 0.46, 0.42], 'cash_opex': [0.26, 0.22, 0.20, 0.18],
             'capex': 0.03, 'cut_spacex': None, 'tax': [0, 0, 0.10, 0.15],
             'story': 'Agents keep spreading: monthly run-rate growth eases from 8% to under 2% by 2030 (October was +14%). Cheaper own TPU/Trainium capacity pulls compute toward 42% of revenue.'},
    'bull': {'label': 'Bull', 'g0': 0.09, 'fade': 0.03, 'compute_ratio': [0.52, 0.47, 0.42, 0.38], 'cash_opex': [0.24, 0.20, 0.18, 0.16],
             'capex': 0.03, 'cut_spacex': None, 'tax': [0, 0.05, 0.15, 0.18],
             'story': 'Coding-agent economics spread to security, science and back-office work; the frontier lead holds. Capacity bought ahead gets used in full.'},
}
RR0, Q4_ACT = 81.0, None


def months_rr(g0, fade, n=51):
    rr = [RR0]
    for m in range(1, n):                          # month m = Oct-2026 + m
        rr.append(rr[-1] * (1 + g0 * (1 - fade) ** (m - 1)))
    return rr


def annual_rev(rr):
    # 2026 = 9M actual + Oct (avg of $71B and $81B) + Nov, Dec
    out = {2026: 33.242 + (71 + 81) / 2 / 12 + (rr[0] + rr[1]) / 2 / 12 + (rr[1] + rr[2]) / 2 / 12}
    for y in range(2027, 2031):
        s = 0.0
        for mo in range(12):
            m = (y - 2026) * 12 + mo - 9           # Jan-2027 -> m=3 (Oct=0)
            s += (rr[m - 1] + rr[m]) / 2 / 12
        out[y] = s
    out['rr_dec30'] = rr[50]
    return out


def ym(s):
    y, m = s.split('-'); return int(y) + (int(m) - 1) / 12.0


scen_out = []
for sid, c in SCEN.items():
    rev = annual_rev(months_rr(c['g0'], c['fade']))
    rows = []
    for i, y in enumerate(YRS):
        oblig = oblig_total[i]
        if c['cut_spacex']:
            cut_from = ym(c['cut_spacex'])
            frac = max(0.0, min(1.0, (y + 1) - cut_from))       # share of year y after the exit
            oblig -= min(oblig_exitable[i], 37.2 * frac)      # $3.1B a month after the exit, capped at the optional layer
        lv = c.get('levers') or {}
        if lv:                                                   # managed bear: end Lambda's terminable deal, defer part of the unfixed capacity
            oblig -= lv['lambda_cut'][i]
            oblig -= oblig_rows[-1]['v'][i] * (1 - lv['unfixed_share'])
        R = rev[y]
        compute = max(oblig, c['compute_ratio'][i] * R)
        opex = c['cash_opex'][i] * R
        capex = c['capex'] * R
        ebit = R - compute - opex
        tax = max(0.0, ebit) * c['tax'][i]
        fcf = R - compute - opex - capex - tax
        rows.append({'y': y, 'rev': r1(R), 'compute': r1(compute), 'compute_pct': r1(compute / R * 100, 0), 'oblig_min': r1(oblig),
                     'opex': r1(opex), 'fcf': r1(fcf), 'fcf_margin': r1(fcf / R * 100, 0)})
    cum = sum(r['fcf'] for r in rows)
    scen_out.append({'id': sid, 'label': c['label'], 'story': c['story'], 'levers': c.get('levers'), 'rev2026': r1(rev[2026]), 'rr_dec30': r1(rev['rr_dec30']),
                     'g0': c['g0'], 'fade': c['fade'], 'cut_spacex': c['cut_spacex'], 'years': rows, 'cum_fcf_27_30': r1(cum),
                     'cash_end_2030': r1(price['net_cash'] + cum)})

# capacity-implied revenue: the revenue at which the minimum compute book = a 45% compute ratio
cap_implied = [{'y': y, 'oblig': oblig_total[i], 'rev_at_45pct': r1(oblig_total[i] / 0.45), 'rev_at_55pct': r1(oblig_total[i] / 0.55)} for i, y in enumerate(YRS)]


# ---------------------------------------------------------------- what the price implies (reference; build + browser recompute live)
def implied(p, r=0.10, exit_mult=25.0, fcf_margin=0.30, t_years=None):
    ev = fd_shares(p) * p - price['net_cash']
    t = t_years if t_years is not None else (2031.0 - ym('2026-11') - 27 / 365.0)   # to 2030-12-31
    fcf30 = ev * (1 + r) ** t / exit_mult
    return {'ev': r1(ev), 'fd_shares': r1(fd_shares(p), 3), 'fcf2030': r1(fcf30), 'rev2030': r1(fcf30 / fcf_margin), 't': r1(t, 2)}


imp = implied(REF_PRICE)
base30 = [s for s in scen_out if s['id'] == 'base'][0]['years'][-1]
reads = []
for s in scen_out:
    f = s['years'][-1]['fcf']
    gap = None if f <= 0 else r1((imp['fcf2030'] / f - 1) * 100, 0)
    reads.append({'id': s['id'], 'fcf2030': f, 'gap_pct': gap,
                  'read': 'Demanding' if gap is None or gap > 35 else ('Fair' if gap > 0 else 'Undemanding')})
implied_block = {
    'defaults': {'r': 0.10, 'exit_mult': 25, 'fcf_margin': 0.30, 'shares': 'fd', 'year': 2030},
    'choices': {'r': [0.08, 0.10, 0.12], 'exit_mult': [15, 20, 25, 30], 'fcf_margin': [0.20, 0.25, 0.30, 0.35], 'shares': ['fd', 'legal']},
    'ref': imp, 'reads': reads,
    'rule': 'gap = price-implied 2030 free cash / scenario 2030 free cash - 1; <=0 Undemanding, <=35% Fair, >35% Demanding (a scenario that never earns free cash is Demanding)',
    'method': 'EV = fully diluted shares x price - pro-forma net cash. Grow EV at the required return to 2030-12-31 and divide by the exit multiple: '
              'the free cash 2030 must earn if nothing is paid out before. Revenue = that free cash / the FCF margin you choose.',
}

# ---------------------------------------------------------------- how it is won or lost
must = [
    {'k': 'Run-rate keeps compounding', 'v': 'about 37% a year from $81B to 2030 (at a 30% FCF margin)', 'watch': 'run-rate at each quarterly print; next 2027-02-24'},
    {'k': 'Compute falls to ~42-45% of revenue', 'v': '58% in Q3-2026 (incl. $5.0B pricey short-term GPUs)', 'watch': 'compute % of revenue; mix of own TPU/Trainium vs rented GPUs'},
    {'k': 'Usage outruns price cuts', 'v': 'price cuts took ~$600M out of Q3 revenue; Opus 5.5 is ~40% cheaper per task', 'watch': 'revenue per $1 of compute (1.72x in Q3)'},
    {'k': 'Channel costs keep falling', 'v': 'sales, marketing and partners 22% -> 14% of revenue in 2026', 'watch': 'CSP marketplace share (44%)'},
    {'k': 'The frontier lead holds', 'v': 'open-weight models trail; distillation curbed since Aug-Sep 2026', 'watch': 'AA Intelligence Index gap; price of rival frontier tokens'},
]
kill = [
    {'k': 'Run-rate below ~$100B by end-2027', 'why': f'locked compute alone is ~${locked[0]:.0f}B in 2027 and ~${locked[1]:.0f}B in 2028, before SpaceXAI and unpriced capacity'},
    {'k': 'Compute above 60% of revenue for two quarters', 'why': 'the 2027-2029 compute book is sized for roughly 2-4x today\'s run-rate'},
    {'k': 'Another worldwide export restriction on a flagship model', 'why': 'June 2026: Fable 5 and Mythos 5 were switched off for every customer until lifted'},
    {'k': 'A top-5 customer leaves', 'why': 'top five = 25% of 9M revenue; many on short contracts and funded by venture capital'},
]
watch = [
    {'d': '2027-02-24', 'k': 'Q4-2026 results', 'what': 'Q4 compute %; one-off RSU charge (~$14.7B modification + catch-up); run-rate'},
    {'d': '2027-03', 'k': 'SpaceXAI exit window opens', 'what': '~$37B a year cancellable on 90 days\' notice'},
    {'d': '2027-05-17', 'k': '180-day lock-up ends', 'what': 'most pre-IPO holders; up to 3.7B shares could be released earlier'},
    {'d': '2027-11-18', 'k': '365-day lock-up ends', 'what': 'co-founders and holders above 0.5% (or after Q3-2027 results, if earlier)'},
    {'d': 'quarterly', 'k': 'Amazon note conversions', 'what': 'up to 1.55B more Class N shares as the 12% cap allows'},
]

# ---------------------------------------------------------------- statement and balance-sheet gaps (validity x severity 1-3)
gaps = [
    {'id': 'amazon-notes', 'cat': 'Balance sheet', 'sev': 3, 'val': 3, 't': 'Amazon\'s notes: about $110B still to settle in shares',
     'v': '1.55B shares', 'body': 'Carried at $130.5B on Sep 30 for 1.84B shares (about $70.91 each). 0.29B converted at the IPO because of Amazon\'s 12% cap, which leaves '
     'about $109.7B (our arithmetic from the pro forma balance sheet). They are marked to market: each $1 on ANT moves reported profit by about $1.5B, so if ANT ends 2026 at '
     '$91.88, Q4 would take a non-cash loss of roughly $36B (estimate). Full conversion lifts Amazon from 14.6% to 23.6%.', 'src': [1]},
    {'id': 'gaap-gap', 'cat': 'Income statement', 'sev': 2, 'val': 3, 't': 'GAAP loss -$104B vs adjusted profit +$5.6B (9M-2026)',
     'v': '-$110B gap', 'body': 'Fair-value markups on convertible notes (-$94.3B), partner-financing marks (-$10.3B), stock comp (-$3.3B) and '
     'donation matching in shares (-$2.1B). Non-cash, but EPS and P/E on data sites are meaningless until the notes convert.', 'src': [1]},
    {'id': 'sbc-wave', 'cat': 'Income statement', 'sev': 2, 'val': 3, 't': 'IPO stock-comp wave lands in Q4-2026',
     'v': '$14.7B + $24.1B', 'body': '$14.7B for RSUs modified at the $83 IPO price, $7.5B performance-condition catch-up, then $24.1B unrecognized over ~2 years '
     'plus $1.8B on options. Cash cost: $4.3B of RSU withholding tax paid from IPO cash.', 'src': [1]},
    {'id': 'dilution', 'cat': 'Share count', 'sev': 2, 'val': 3, 't': 'Fully diluted count is ~37% above the legal count',
     'v': '13.4B -> ~18.3B', 'body': 'Options 1.77B (strike $2.91), RSUs 1.07B, Amazon-note shares 1.55B, donation-matching 0.58B. Reserves add 1.92B (up to +3.40B) for the '
     '2026 plan and 0.93B for donation matching; the board can add share-price-linked gifts to the Public Benefit Fund (0.85B shares today).', 'src': [1]},
    {'id': 'commit-vs-cash', 'cat': 'Commitments', 'sev': 3, 'val': 3, 't': '$900.9B of commitments against ~$245B of cash',
     'v': '3.7x cash', 'body': '$451.6B falls due before 2031 and $70.7B in the next 12 months (87% of the $81B run-rate). Another $150-175B has no fixed dollar amount. '
     '$186.2B (21%) carries termination rights or conditions that apply before a deal starts.', 'src': [1]},
    {'id': 'off-bs', 'cat': 'Balance sheet', 'sev': 2, 'val': 3, 't': '$451B of signed leases are not on the balance sheet yet',
     'v': '$451.2B', 'body': 'They start 2026-2028 and will arrive as lease liabilities; the Broadcom TPU leases ($161.2B) are finance leases (debt-like), held in two '
     'subsidiaries, guaranteed by the parent, with cross-default clauses and cash deposits for Broadcom.', 'src': [1]},
    {'id': 'circular', 'cat': 'Related parties', 'sev': 2, 'val': 3, 't': 'Suppliers are also owners, lenders and rivals',
     'v': '$26B + $69.5B', 'body': 'Google (13.4% owner, $10B placement, $10B note line, $121B+ cloud deal, Gemini rival), Amazon (14.6%, notes, $15B line, $110B deal), '
     'Broadcom ($42B note line for lease rent), AMD ($5B equity commitment), NVIDIA ($10B placement), Microsoft ($1B; $47-49B Azure).', 'src': [1]},
    {'id': 'rev-quality', 'cat': 'Revenue quality', 'sev': 2, 'val': 3, 't': '5-7% of 9M revenue came from rule-breaking customers',
     'v': '$1.7-2.3B', 'body': 'Booked before access was cut; expected to fall after the Aug-Sep 2026 enforcement. Run-rate also annualizes a 28-day window x13, '
     'so seasonality and these customers flatter it.', 'src': [1]},
    {'id': 'channel', 'cat': 'Revenue quality', 'sev': 2, 'val': 3, 't': '44% of revenue is collected by rival clouds',
     'v': '44% / 52% AR', 'body': 'AWS, Google Cloud and Azure marketplaces bill customers and remit net of fees; they hold 52% of receivables and sell their own models.', 'src': [1]},
    {'id': 'concentration', 'cat': 'Revenue quality', 'sev': 2, 'val': 3, 't': 'Top five customers = 25% of revenue',
     'v': '25%', 'body': 'Falling (36% in Q1 -> 21% in Q3-2026) and none above 10%, but many top customers are on short contracts and rely on venture funding.', 'src': [1]},
    {'id': 'compute-premium', 'cat': 'Costs', 'sev': 1, 'val': 3, 't': 'Q3 compute included $5.0B of expensive short-term GPUs',
     'v': '$5.0B', 'body': 'Short-term capacity costs significantly more than multi-year contracts; compute rose from 48% to 58% of revenue Q2 -> Q3 as capacity landed ahead of demand.', 'src': [1]},
    {'id': 'export', 'cat': 'Regulation', 'sev': 3, 'val': 2, 't': 'A flagship model was switched off worldwide in June 2026',
     'v': 'Fable 5, Mythos 5', 'body': 'US Commerce imposed worldwide export restrictions; Anthropic disabled both for every customer until safeguards were updated and the rule lifted.', 'src': [1]},
    {'id': 'governance', 'cat': 'Governance', 'sev': 1, 'val': 3, 't': 'Founders hold 50.1% of votes through one share',
     'v': 'Class F', 'body': 'Public benefit corporation; the Long-Term Benefit Trust (Class T) elects its own directors; Nasdaq "controlled company"; Amazon and Google hold non-voting Class N.', 'src': [1]},
    {'id': 'gm-scope', 'cat': 'Costs', 'sev': 2, 'val': 3, 't': 'The 85.5% gross margin covers about a quarter of the compute bill',
     'v': '$4.8B of $18.8B', 'body': 'Cost of revenue ($4.8B) is mostly compute for paying customers. Compute for free users sits in sales and marketing; training, research and '
     'internal use sit in R&D ($19.2B, 58% of revenue). The gross margin shows what a paying customer earns, not what staying at the frontier costs.', 'src': [1]},
    {'id': 'vendor-gm', 'cat': 'Data', 'sev': 1, 'val': 3, 't': 'TradingView\'s gross margin mixes two definitions',
     'v': '48.6% vs 85.5%', 'body': 'Through Q2-2026 its gross profit is revenue less compute and personnel (Q2: 11,555 - 5,558 - 1,857 = 4,140, in $M). For Q3 it uses the filing\'s cost of '
     'revenue (2,432). The filing\'s 9M-2026 margin is 85.5%; other tabs on this site still show TradingView\'s 48.6%.', 'src': [1, 5, 6]},
    {'id': 'lockup', 'cat': 'Supply', 'sev': 2, 'val': 3, 't': 'Lock-ups end May and Nov 2027; placement shares are free now',
     'v': '3.7B early', 'body': '180 days for most holders (to 2027-05-17), 365 for founders and >0.5% holders; 3.7B shares may be released early; the 313M placement '
     'shares carry no lock-up.', 'src': [1]},
]

claims = CL

case = {
    'schema': 'case-v1', 's': 'ANT', 'name': 'Anthropic, PBC', 'as_of': '2026-11-30', 'cur': 'USD', 'units': '$bn unless stated',
    'basis': {'filing': 'Final prospectus (424B4) dated 2026-11-18', 'period': 'through 2026-09-30, run-rate to 2026-10-31', 'next_report': '2027-02-24'},
    'price': price, 'unit_econ': {'per_dollar': per_dollar, 'functional': functional, 'quarters': {'cols': qcols, **qser}, 'kpis': kpis, 'mix': mix, 'ladder': ladder,
                                  'annual': {'cols': A['cols'], 'revenue': [bn(x) for x in A['revenue']], 'compute': [bn(x) for x in A['compute_infra']],
                                             'op_income': [bn(x) for x in A['op_income']], 'adj_op_income': [bn(x) for x in A['adj_op_income']],
                                             'net_income': [bn(x) for x in A['net_income']], 'ocf': [bn(x) for x in A['ocf']]}},
    'commitments': commit, 'capacity_implied': cap_implied,
    'scenarios': {'years': YRS, 'rr0': RR0, 'rr0_date': '2026-10-31', 'cases': scen_out,
                  'method': 'Monthly run-rate growth starts at g0 in Nov-2026 and fades by a fixed share each month; compute = the larger of the compute book '
                            '(signed deals, plus SpaceXAI while it is kept and capacity with no fixed price) and a target share of revenue; '
                            'cash opex excludes stock comp and donation matching.'},
    'implied': implied_block, 'must': must, 'kill': kill, 'watch': watch, 'gaps': gaps, 'claims': claims,
    'sources': S1['sources'],
}
os.makedirs(os.path.join(H, 'data'), exist_ok=True)
json.dump(case, open(os.path.join(H, 'data/case_ANT.json'), 'w'), indent=1)
print('implied @ $%.2f:' % REF_PRICE, imp)
for s in scen_out:
    print(s['label'], 'rev26 %.1f' % s['rev2026'], [(r['y'], r['rev'], r['compute_pct'], r['fcf'], r['fcf_margin']) for r in s['years']], 'cum', s['cum_fcf_27_30'], 'cash2030', s['cash_end_2030'])
print('reads', reads)
print('oblig', oblig_total, 'bucket sum', round(agg_check, 1), 'cap-implied', cap_implied)


# ---------------------------------------------------------------- vs OpenAI (from lane L5; press + counterparties' filings)
def build_peers():
    p = os.path.join(H, 'research/labs_fin.json')
    if not os.path.exists(p):
        return None
    D = json.load(open(p))
    O = [l for l in D['labs'] if l['lab'].lower().startswith('openai')][0]
    src_ids = {s['id']: s for s in D.get('sources', [])}

    def pick(key, period=None, last=True):
        arr = O['series'].get(key, [])
        if period:
            arr = [x for x in arr if str(x.get('period')) == period]
        return (arr[-1] if last else arr[0]) if arr else None

    def cell(x, unit=None, d=None):
        if not x:
            return {'v': None, 'note': 'not disclosed'}
        return {'v': x.get('v'), 'unit': unit or x.get('unit'), 'd': d or x.get('period'), 'tag': x.get('tag'), 'note': x.get('note', ''),
                'src': [src_ids[i]['u'] for i in (x.get('src') or []) if i in src_ids][:2]}
    imp_ev = implied(REF_PRICE)['ev']
    rows = [
        {'k': 'Revenue run-rate', 'unit': '$bn', 'a': {'v': 81, 'd': '2026-10-31', 'tag': 'R'}, 'b': cell(pick('run_rate', '2026-09')), 'hi': 'a'},
        {'k': 'Latest quarter revenue', 'unit': '$bn', 'a': {'v': 16.956, 'd': 'Q3-2026', 'tag': 'R'}, 'b': cell(pick('revenue', '2026-Q2')), 'hi': 'a'},
        {'k': '2025 revenue', 'unit': '$bn', 'a': {'v': 4.585, 'd': 'FY2025', 'tag': 'R'}, 'b': cell(pick('revenue', 'FY2025')), 'hi': 'b'},
        {'k': 'Enterprise / API share of revenue', 'unit': '%', 'a': {'v': 79, 'd': '9M-2026', 'tag': 'R', 'note': 'consumption-based (API and clouds); subscriptions 21%'},
         'b': cell(pick('enterprise_share_pct', '2026-08')), 'hi': 'a'},
        {'k': 'Gross margin', 'unit': '%', 'a': {'v': functional['gross_margin_pct'][3], 'd': '9M-2026', 'tag': 'E', 'note': 'revenue less cost of revenue (Note 8); compute for free users is booked in sales and marketing'},
         'b': {**cell(pick('gross_margin', '2026-Q1')), 'note': 'press; its definition may count free users differently'}, 'hi': 'a'},
        {'k': 'Operating margin', 'unit': '%', 'a': {'v': 15, 'd': 'Q3-2026', 'tag': 'R', 'note': 'adjusted (12% for 9M-2026); GAAP -3% in Q3'},
         'b': {'v': round(-9.3 / 5.7 * 100), 'd': '2026-Q1', 'tag': 'E', 'note': 'operating loss $9.3B on $5.7B revenue (press)'}, 'hi': 'a'},
        {'k': 'Operating cash flow / burn', 'unit': '$bn', 'a': {'v': 6.569, 'd': '9M-2026', 'tag': 'R'}, 'b': {**cell(pick('cash_burn', '2026-Q1')), 'v': -3.7}, 'hi': 'a'},
        {'k': 'Cash', 'unit': '$bn', 'a': {'v': round(price['net_cash'], 1), 'd': 'pro forma, with the greenshoe', 'tag': 'E', 'note': '$232.4B pro forma as adjusted + $12.2B greenshoe'}, 'b': cell(pick('cash', '2026-03-31')), 'hi': 'a'},
        {'k': 'Compute commitments', 'unit': '$bn', 'a': {'v': 900.9, 'd': '2026-11-18', 'tag': 'R', 'note': '+$150-175B with no fixed amount'},
         'b': {'v': 856, 'd': '2026-09 plan', 'tag': 'P', 'note': 'compute + infrastructure 2026-2030 (investor deck via FT); was ~$1.4T in Nov-2025'}, 'hi': None},
        {'k': 'Planned free cash flow 2026-30', 'unit': '$bn', 'a': {'v': None, 'tag': 'E', 'note': 'not disclosed; our base case: ' + '{:+.0f}'.format([x for x in scen_out if x['id'] == 'base'][0]['cum_fcf_27_30']) + 'B over 2027-30'},
         'b': {'v': -278, 'd': '2026-09', 'tag': 'P', 'note': 'investor deck reviewed by the FT'}, 'hi': 'a'},
        {'k': 'Valuation', 'unit': '$bn', 'a': {'v': round(fd_shares(REF_PRICE) * REF_PRICE), 'd': REF_DATE, 'tag': 'E', 'note': 'fully diluted at the close; legal shares: $1.23T'},
         'b': {'v': 1250, 'd': '2026-11-06', 'tag': 'P', 'note': '$11B first tranche; pre/post-money basis not stated'}, 'hi': None},
        {'k': 'Value / run-rate', 'unit': 'x', 'a': {'v': round(imp_ev / 81, 1), 'tag': 'E', 'note': 'EV (fully diluted, net of cash) / $81B'},
         'b': {'v': round(1250 / 50, 1), 'tag': 'E', 'note': '$1.25T / ~$50B'}, 'hi': 'a'},
        {'k': 'Users / customers', 'unit': '', 'a': {'v': 11900, 'tag': 'R', 'note': 'customers paying $100k+ a year'},
         'b': {'v': 1000, 'unit': 'm weekly users', 'tag': 'P', 'note': '~1B weekly users, 50M+ paying subscribers (Feb-2026, official)'}, 'hi': None},
        {'k': 'Enterprise API share (Menlo, 2026 to Sep)', 'unit': '%', 'a': {'v': 55, 'tag': 'P'}, 'b': {'v': 31, 'tag': 'P'}, 'hi': 'a'},
        {'k': 'Largest owners', 'unit': '', 'a': {'v': None, 'tag': 'R', 'note': 'Amazon 14.6%, Google 13.4% (Amazon 23.6% if its notes fully convert)'},
         'b': {'v': None, 'tag': 'P', 'note': 'Microsoft ~24%, OpenAI Foundation ~26%'}, 'hi': None},
        {'k': 'Company revenue plan', 'unit': '$bn', 'a': {'v': None, 'tag': 'R', 'note': 'none disclosed'},
         'b': {'v': 350, 'd': '2030', 'tag': 'P', 'note': '$36B (2026) -> $350B (2030) in the investor deck'}, 'hi': None},
    ]
    q4 = lambda a: [round(x * 4 / 1000, 1) for x in a]
    series = {
        'run_rate': {'a': [[c, v] for c, v in zip(['2025-03', '2025-06', '2025-09', '2025-12', '2026-03', '2026-06', '2026-09'], q4(Q['revenue']))] + [['2026-10', 81.0]],
                     'a_note': 'quarterly revenue x4, then the reported run-rate',
                     'b': [[x['period'][:7], x['v']] for x in O['series'].get('run_rate', []) if re.match(r'^\d{4}-\d{2}$', str(x.get('period')))]},
        'menlo': [{'p': u['period'], 'a': u['shares'].get('Anthropic'), 'b': u['shares'].get('OpenAI'), 'g': u['shares'].get('Google')}
                  for u in D.get('usage_share', []) if u.get('source') == 'Menlo' and 'Google' in u['shares']],
        'openai_valuation': [[r['date'], r['post_money_usd_bn']] for r in O.get('rounds', []) if r.get('post_money_usd_bn')],
    }
    return {'vs': 'OpenAI', 'a': 'Anthropic', 'as_of': '2026-11-30', 'rows': rows, 'series': series,
            'note': 'OpenAI is private: figures are its own statements (R), press reports (P) or our arithmetic (E). Dates differ by row.'}


import re
peers = build_peers()
if peers:
    case['peers'] = peers
    json.dump(case, open(os.path.join(H, 'data/case_ANT.json'), 'w'), indent=1)
    print('peers rows', len(peers['rows']), 'run-rate pts', len(peers['series']['run_rate']['b']), 'menlo', len(peers['series']['menlo']))
