#!/usr/bin/env python3
"""Food and beverage unit economics from explicit assumptions, using only stdlib.

One unit is a consistently weighted menu item or guest check, before sales tax
and tips. See SKILL.md and example.json for costing and model limitations.
"""

import argparse
import copy
import json
import math
import sys
from pathlib import Path


class NumbersError(ValueError):
    """An incomplete or invalid financial input."""


def number(value, field, positive=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise NumbersError(f"{field} must be a number")
    try:
        value = float(value)
    except OverflowError as exc:
        raise NumbersError(f'{field} is too large for the model') from exc
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise NumbersError(f"{field} must be finite and {'positive' if positive else 'nonnegative'}")
    return value


def _items(spec, field, price=0):
    if field not in spec or not isinstance(spec[field], list):
        raise NumbersError(f"{field} must be an explicit cost list; use [] only for verified zero costs")
    result = []
    for i, item in enumerate(spec[field]):
        path = f"{field}[{i}]"
        if not isinstance(item, dict) or not isinstance(item.get('label'), str) or not item['label'].strip():
            raise NumbersError(f"{path} needs a nonempty label")
        cost = number(item.get('cost'), path + '.cost')
        rate = number(item.get('rate', 0), path + '.rate')
        if rate > 1 or (field != 'variable' and rate != 0):
            raise NumbersError(f"{path}.rate must be a fraction from 0 to 1 on a variable cost only")
        result.append(dict(item, cost=cost + rate * price))
    return result


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise NumbersError(f"cannot read {path}: {exc}") from exc


def analyse(spec, price=None, volume=1.0):
    """Return projections; all expenses and sales mix must already be costed."""
    if not isinstance(spec, dict):
        raise NumbersError('numbers.json must contain an object')
    required = ('price', 'days_per_month', 'plan_per_day', 'ramp_per_day')
    for key in required:
        if key not in spec:
            raise NumbersError(f'{key} is missing')
    for key in ('business', 'unit', 'currency'):
        if not isinstance(spec.get(key), str) or not spec[key].strip():
            raise NumbersError(f'{key} must be a nonempty string')
    p = number(spec['price'] if price is None else price, 'price', positive=True)
    days = number(spec['days_per_month'], 'days_per_month', positive=True)
    if days > 31:
        raise NumbersError('days_per_month cannot exceed 31')
    factor = number(volume, 'volume')
    plan = number(spec['plan_per_day'], 'plan_per_day') * factor
    raw_ramp = spec['ramp_per_day']
    if not isinstance(raw_ramp, list) or len(raw_ramp) != 12:
        raise NumbersError('ramp_per_day needs 12 daily volumes, one for each month')
    ramp = [number(v, f'ramp_per_day[{i}]') * factor for i, v in enumerate(raw_ramp)]
    capacity = spec.get('capacity_per_day')
    if capacity is not None:
        capacity = number(capacity, 'capacity_per_day', positive=True)
    variable_items = _items(spec, 'variable', p)
    fixed_items = _items(spec, 'fixed_monthly')
    startup_items = _items(spec, 'startup')
    var, fixed, startup = (sum(x['cost'] for x in items) for items in (variable_items, fixed_items, startup_items))
    contribution = p - var
    if (contribution > 0 and contribution * days == 0) or (plan > 0 and plan * days * p == 0):
        raise NumbersError('inputs are too small for the model; use realistic amounts and volumes')
    be = fixed / (contribution * days) if contribution > 0 else None
    margin = (plan * days * contribution - fixed) / (plan * days * p) if plan > 0 else None
    months = []
    cumulative = -startup
    payback = None
    for m, per_day in enumerate(ramp, 1):
        units = per_day * days
        revenue = units * p
        profit = revenue - units * var - fixed
        cumulative += profit
        if payback is None and cumulative >= 0:
            payback = m
        months.append({'month': m, 'per_day': per_day, 'units': units, 'revenue': revenue,
                       'variable': units * var, 'fixed': fixed, 'profit': profit,
                       'cumulative': cumulative})
    year_profit = sum(m['profit'] for m in months)
    over_capacity = [m['month'] for m in months if capacity is not None and m['per_day'] > capacity]
    flags = []
    if contribution <= 0:
        flags.append('The unit has no positive contribution before fixed costs.')
    if capacity is None:
        flags.append('Service capacity is unverified; financial viability remains incomplete.')
    elif be is None or be > capacity:
        flags.append('Break-even exceeds service capacity.')
    if capacity is not None and plan > capacity:
        flags.append('Planned steady-state volume exceeds service capacity.')
    if over_capacity:
        flags.append('Monthly ramp exceeds capacity in months: ' + ', '.join(map(str, over_capacity)))
    if year_profit <= 0:
        flags.append('Year 1 has no positive modeled operating surplus.')
    if payback is None:
        flags.append('Startup outlay is not recovered within the modeled year.')
    result = {
        'business': spec['business'], 'unit': spec['unit'], 'currency': spec['currency'],
        'price': p, 'variable_per_unit': var, 'contribution': contribution,
        'contribution_pct': contribution / p, 'fixed_monthly': fixed, 'startup': startup,
        'days_per_month': days, 'plan_per_day': plan, 'margin_at_plan': margin,
        'breakeven_per_day': be, 'capacity_per_day': capacity, 'over_capacity_months': over_capacity,
        'year1_revenue': sum(m['revenue'] for m in months), 'year1_profit': year_profit,
        'year1_after_startup': year_profit - startup, 'payback_month': payback,
        'cash_needed': -min([-startup] + [m['cumulative'] for m in months]),
        'months': months, 'flags': flags, 'variable_items': variable_items,
        'fixed_items': fixed_items, 'startup_items': startup_items,
    }
    # Reject arithmetic overflow rather than serializing nonstandard Infinity/NaN.
    try:
        json.dumps(result, allow_nan=False)
    except ValueError as exc:
        raise NumbersError('inputs overflow the model; use realistic amounts and volumes') from exc
    return result


def sensitivity(spec):
    base = analyse(spec)
    worse = copy.deepcopy(spec)
    for item in worse['variable']:
        item['cost'] *= 1.15
        # Percentage fees stay on their stated contractual rate.
    return [('Base plan', base), ('Price -10%', analyse(spec, price=base['price'] * .9)),
            ('Volume -20%', analyse(spec, volume=.8)), ('Unit cost amounts +15%', analyse(worse))]


def money(value, currency):
    return f'{currency} {value:,.2f}'


def percent(value):
    return 'undefined (zero sales)' if value is None else f'{value:.1%}'


def break_even(value):
    return 'not reached' if value is None else f'{math.ceil(value):,}'


def report(spec, a):
    u, currency = a['unit'], a['currency']
    fmt = lambda v: money(v, currency)
    lines = [f"# Unit economics: {a['business']}", '',
             'Projections include only the supplied costs and constant sales mix.',
             'Sales exclude sales tax and tips; this is not net profit or a complete cash-flow forecast.', '',
             f'## One {u}', '', '| Line | Per unit |', '| --- | ---: |', f"| Before-tax sales | {fmt(a['price'])} |"]
    lines += [f"| {i['label']} | {fmt(i['cost'])} |" for i in a['variable_items']]
    lines += [f"| Contribution before fixed costs | {fmt(a['contribution'])} ({a['contribution_pct']:.1%}) |", '',
              '## Monthly operating model', '', f"- Fixed costs: {fmt(a['fixed_monthly'])}.",
              f"- Planned volume: {a['plan_per_day']:,.1f} {u}s per open day.",
              f"- Open days per model month: {a['days_per_month']:g}.",
              f"- Break-even: {break_even(a['breakeven_per_day'])} {u}s per open day.",
              f"- Modeled operating margin at plan: {percent(a['margin_at_plan'])}.",
              f"- Capacity: {a['capacity_per_day'] if a['capacity_per_day'] is not None else 'unverified'} per open day.", '',
              '## Year 1', '', '| Month | Daily units | Sales | Operating surplus | Cumulative after startup |',
              '| ---: | ---: | ---: | ---: | ---: |']
    lines += [f"| {m['month']} | {m['per_day']:,.1f} | {fmt(m['revenue'])} | {fmt(m['profit'])} | {fmt(m['cumulative'])} |" for m in a['months']]
    lines += ['', f"- Year 1 modeled operating surplus: {fmt(a['year1_profit'])}.",
              f"- Startup cash outlay: {fmt(a['startup'])}.",
              f"- Operating surplus less startup outlay: {fmt(a['year1_after_startup'])} (not an accounting profit calculation).",
              f"- Peak modeled cumulative funding gap: {fmt(a['cash_needed'])}.",
              f"- First modeled recovery of startup outlay: {'month ' + str(a['payback_month']) if a['payback_month'] else 'not within year 1'}.", '',
              'Funding gap uses month-end operating surplus as a cash proxy.',
              'Add payment timing, working capital, deposits, debt service, taxes, replacement capital and contingency separately.', '',
              '## Sensitivity', '', '| Scenario | Margin at plan | Break-even per day | Year 1 surplus |', '| --- | ---: | ---: | ---: |']
    lines += [f"| {name} | {percent(s['margin_at_plan'])} | {break_even(s['breakeven_per_day'])} | {fmt(s['year1_profit'])} |" for name, s in sensitivity(spec)]
    lines += ['', '## Assumptions to resolve', '']
    lines += ['- ' + flag for flag in a['flags']] or ['- No numerical flags; verify costs, demand, mix and peak service capacity.']
    return '\n'.join(lines) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('numbers', help='path to numbers.json')
    ap.add_argument('--out', help='write Markdown report to this path')
    ap.add_argument('--json', action='store_true', help='print structured projections')
    ap.add_argument('--price', type=float, help='override weighted before-tax unit sales')
    ap.add_argument('--volume', type=float, default=1.0, help='scale plan and ramp volumes')
    args = ap.parse_args(argv)
    try:
        spec = load(args.numbers)
        a = analyse(spec, price=args.price, volume=args.volume)
        # Render sensitivities around the requested scenario.
        scenario = dict(spec, price=a['price'], plan_per_day=a['plan_per_day'],
                        ramp_per_day=[m['per_day'] for m in a['months']])
        if args.json:
            print(json.dumps({k: v for k, v in a.items() if not k.endswith('_items')}, indent=2, allow_nan=False))
        else:
            text = report(scenario, a)
            if args.out:
                Path(args.out).write_text(text, encoding='utf-8')
                print(f'Wrote {args.out}')
            else:
                sys.stdout.write(text)
    except (NumbersError, OSError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
