#!/usr/bin/env python3
"""Compile a food and beverage plan with a separate projected financial verdict.

The numerical verdict is Projected viable, Not yet, or Incomplete.
It is never a claim of verified demand, opening readiness or actual profitability.
"""

import argparse
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SECTIONS = [
    ('summary.md', 'Summary', 'restauranteur-plan'),
    ('board.md', 'Board review', 'restauranteur-board'),
    ('competitors.md', 'Local competition', 'restauranteur-competitors'),
    ('panel/results.md', 'Simulated guest research', 'restauranteur-consumer'),
    ('cogs.md', 'COGS and cost evidence', 'restauranteur-cogs'),
    ('pricing.md', 'Menu pricing', 'restauranteur-pricing'),
    ('offer.md', 'Menu and offer', 'restauranteur-offer'),
    ('cfo.md', 'Operating projections', 'restauranteur-cfo'),
    ('cfo-note.md', 'Financial assumptions and decisions', 'restauranteur-cfo'),
    ('marketing.md', 'Guest acquisition and retention', 'restauranteur-marketing'),
    ('brand.md', 'Brand and hospitality', 'restauranteur-brand'),
    ('ops.md', 'Service operations', 'restauranteur-ops'),
    ('launch.md', 'Opening plan', 'restauranteur-launch'),
]
OPTIONAL_SECTIONS = {'cogs.md'}


def _load_unit_economics():
    path = HERE.parent / 'restauranteur-cfo' / 'unit_economics.py'
    spec = importlib.util.spec_from_file_location('restauranteur_unit_economics', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


UE = _load_unit_economics()


def _read(path):
    try:
        return Path(path).read_text(encoding='utf-8').strip()
    except FileNotFoundError:
        return None


def _strip_h1(text):
    lines = text.splitlines()
    if lines and lines[0].startswith('# '):
        lines = lines[1:]
    # Do not turn comments inside fenced code into document headings.
    fenced = False
    result = []
    for line in lines:
        if line.startswith(('```', '~~~')):
            fenced = not fenced
        result.append('#' + line if not fenced and line.startswith('#') else line)
    return '\n'.join(result).strip()


def verdict(directory):
    """Return (label, numerical checks, projections, optional panel data)."""
    d = Path(directory)
    checks, numbers, panel = [], None, None
    raw = _read(d / 'numbers.json')
    if raw:
        numbers = UE.analyse(json.loads(raw))
        n, fmt = numbers, lambda v: UE.money(v, numbers['currency'])
        checks += [
            (n['contribution'] > 0, f"Contribution per {n['unit']}: {fmt(n['contribution'])}."),
            (n['year1_profit'] > 0, f"Year 1 modeled operating surplus: {fmt(n['year1_profit'])}."),
            (n['margin_at_plan'] is not None and n['margin_at_plan'] > 0,
             f"Modeled operating margin at plan: {UE.percent(n['margin_at_plan'])}."),
        ]
        cap = n['capacity_per_day']
        if cap is not None:
            checks += [
                (n['breakeven_per_day'] is not None and n['breakeven_per_day'] <= cap,
                 f"Break-even: {UE.break_even(n['breakeven_per_day'])} per open day; capacity: {cap:g}."),
                (n['plan_per_day'] <= cap, f"Planned volume: {n['plan_per_day']:g} per open day; capacity: {cap:g}."),
                (not n['over_capacity_months'], 'Every ramp month fits service capacity.' if not n['over_capacity_months']
                 else 'Ramp exceeds capacity in months: ' + ', '.join(map(str, n['over_capacity_months'])) + '.'),
            ]
    raw = _read(d / 'panel' / 'results.json')
    if raw:
        panel = json.loads(raw)
        if not isinstance(panel, dict):
            raise ValueError('panel/results.json must contain an object')
    if numbers is None:
        label = 'Incomplete'
    elif any(not ok for ok, _ in checks):
        label = 'Not yet'
    elif numbers['capacity_per_day'] is None:
        label = 'Incomplete'
    else:
        label = 'Projected viable'
    return label, checks, numbers, panel


def compile_plan(directory):
    d = Path(directory)
    idea = _read(d / 'idea.md')
    label, checks, numbers, panel = verdict(d)
    title = idea.splitlines()[0][2:] if idea and idea.startswith('# ') else (numbers['business'] if numbers else 'Your food and beverage business')
    lines = [f'# {title} - Business plan', '', f'**Projected financial verdict: {label}**', '',
             'This verdict evaluates the supplied financial scenario only.',
             'It does not establish customer demand, funding sufficiency, permits or readiness to open.', '']
    lines += [f"- {'PASS' if ok else 'FAIL'}: {text}" for ok, text in checks]
    if numbers is None:
        lines.append('- Financial inputs are missing; run $restauranteur-cfo.')
    elif numbers['capacity_per_day'] is None:
        lines.append('- Capacity is unverified; establish station throughput and peak service constraints.')
    lines.append('')
    if numbers:
        n, fmt = numbers, lambda v: UE.money(v, numbers['currency'])
        lines += ['| Key modeled number | Value |', '| --- | ---: |',
                  f"| Before-tax sales per {n['unit']} | {fmt(n['price'])} |",
                  f"| Contribution per {n['unit']} | {fmt(n['contribution'])} |",
                  f"| Operating margin at plan | {UE.percent(n['margin_at_plan'])} |",
                  f"| Break-even per open day | {UE.break_even(n['breakeven_per_day'])} |",
                  f"| Year 1 operating surplus | {fmt(n['year1_profit'])} |",
                  f"| Startup outlay | {fmt(n['startup'])} |",
                  f"| Peak modeled funding gap | {fmt(n['cash_needed'])} |", '',
                  'Funding gap uses month-end operating surplus as a cash proxy and excludes unmodeled timing, financing, taxes and contingency.', '']
    if panel is not None:
        lines += ['Simulated guest responses are included as qualitative research only and do not affect this verdict.', '']
    if idea:
        lines += ['## Concept', '', _strip_h1(idea), '']
    missing = []
    for filename, heading, skill in SECTIONS:
        section = _read(d / filename)
        if section:
            lines += [f'## {heading}', '', _strip_h1(section), '']
        elif filename not in OPTIONAL_SECTIONS:
            missing.append((heading, skill))
    lines += ['## Readiness and evidence gaps', '',
              'A document being present does not verify its claims or close its outstanding conditions.',
              'Review real paid demand, supplier quotes, recipe yields, staffing, cash timing, lease constraints and local approvals before committing to an opening.', '']
    lines += [f'- Missing {heading.lower()}: ${skill}.' for heading, skill in missing]
    if not missing:
        lines.append('- All required plan sections exist; confirm the unresolved conditions within them.')
    lines += ['', 'The projections assume constant unit economics and sales mix.',
              'Re-cost the model when recipes, channels, wages, capacity or sales mix change.']
    return label, '\n'.join(lines) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--dir', default='restauranteur', help='directory containing plan inputs')
    ap.add_argument('--check', action='store_true', help='print financial checks; exit 0 only for Projected viable')
    ap.add_argument('--out', help='default: <dir>/business-plan.md')
    args = ap.parse_args(argv)
    try:
        if not Path(args.dir).is_dir():
            raise ValueError(f'no {args.dir}/ folder; run the other restauranteur skills first')
        if args.check:
            label, checks, numbers, _ = verdict(args.dir)
            print(f'Projected financial verdict: {label}')
            for ok, text in checks:
                print(f"  {'PASS' if ok else 'FAIL'}: {text}")
            if numbers is None or numbers['capacity_per_day'] is None:
                print('  Missing financial inputs or verified capacity.')
            return 0 if label == 'Projected viable' else 1
        label, text = compile_plan(args.dir)
        out = Path(args.out) if args.out else Path(args.dir) / 'business-plan.md'
        out.write_text(text, encoding='utf-8')
        print(f'Projected financial verdict: {label}. Wrote {out}')
    except (UE.NumbersError, ValueError, OSError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
