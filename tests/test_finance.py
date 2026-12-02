import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


UE = module('economics', ROOT / 'skills/restauranteur-cfo/unit_economics.py')
PLAN = module('plan', ROOT / 'skills/restauranteur-plan/compile.py')


def fixture():
    return {'business': 'Test cafe', 'unit': 'check', 'currency': 'USD', 'price': 10,
            'variable': [{'label': 'Ingredients and packaging', 'cost': 3},
                         {'label': 'Payment fee', 'cost': .2, 'rate': .03}],
            'fixed_monthly': [{'label': 'Rent, scheduled labor and owner pay', 'cost': 5000}],
            'startup': [{'label': 'Setup and opening capital', 'cost': 20000}],
            'days_per_month': 25, 'plan_per_day': 50, 'ramp_per_day': [50] * 12,
            'capacity_per_day': 100}


class FinanceTests(unittest.TestCase):
    def test_contribution_break_even_and_funding(self):
        a = UE.analyse(fixture())
        self.assertAlmostEqual(a['variable_per_unit'], 3.5)
        self.assertAlmostEqual(a['contribution'], 6.5)
        self.assertAlmostEqual(a['breakeven_per_day'], 5000 / (6.5 * 25))
        self.assertAlmostEqual(a['margin_at_plan'], .25)
        self.assertEqual(a['year1_profit'], 37500)
        self.assertEqual(a['cash_needed'], 20000)
        self.assertEqual(a['payback_month'], 7)

    def test_price_scenario_recalculates_percent_fee(self):
        a = UE.analyse(fixture(), price=20)
        self.assertAlmostEqual(a['variable_per_unit'], 3.8)
        self.assertAlmostEqual(a['contribution'], 16.2)

    def test_initial_losses_add_to_funding_gap(self):
        spec = fixture()
        spec['ramp_per_day'] = [0, 0] + [50] * 10
        a = UE.analyse(spec)
        self.assertEqual(a['cash_needed'], 30000)
        self.assertEqual(a['payback_month'], 12)

    def test_zero_sales_is_not_fallback_to_ramp(self):
        spec = fixture()
        spec['plan_per_day'] = 0
        a = UE.analyse(spec)
        self.assertEqual(a['plan_per_day'], 0)
        self.assertIsNone(a['margin_at_plan'])
        self.assertIsNone(UE.analyse(spec, volume=0)['margin_at_plan'])
        json.dumps(a, allow_nan=False)

    def test_nonpositive_contribution_has_no_break_even(self):
        spec = fixture()
        spec['variable'] = [{'label': 'Recipe cost', 'cost': 10}]
        self.assertIsNone(UE.analyse(spec)['breakeven_per_day'])
        spec['variable'][0]['cost'] = 11
        self.assertIsNone(UE.analyse(spec)['breakeven_per_day'])

    def test_rejects_missing_costs_and_invalid_values(self):
        for field in ('variable', 'fixed_monthly', 'startup', 'days_per_month', 'ramp_per_day', 'currency'):
            with self.subTest(field=field):
                spec = fixture()
                del spec[field]
                with self.assertRaises(UE.NumbersError):
                    UE.analyse(spec)
        for bad in (float('nan'), float('inf'), -1, True, '10', None):
            with self.subTest(bad=bad):
                spec = fixture()
                spec['variable'][0]['cost'] = bad
                with self.assertRaises(UE.NumbersError):
                    UE.analyse(spec)
        with self.assertRaises(UE.NumbersError):
            UE.analyse(fixture(), volume=-1)
        with self.assertRaises(UE.NumbersError):
            UE.analyse(fixture(), price=float('nan'))
        with self.assertRaises(UE.NumbersError):
            UE.analyse(fixture(), price=10 ** 1000)

    def test_tiny_values_produce_validation_error_not_arithmetic_crash(self):
        spec = fixture()
        spec['price'] = 1e-300
        spec['days_per_month'] = 1e-300
        spec['variable'] = []
        with self.assertRaises(UE.NumbersError):
            UE.analyse(spec)

    def test_ramp_capacity_flag(self):
        spec = fixture()
        spec['ramp_per_day'][3] = 101
        self.assertEqual(UE.analyse(spec)['over_capacity_months'], [4])

    def test_cli_json_is_finite_at_zero_volume(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'numbers.json'
            path.write_text(json.dumps(fixture()))
            result = subprocess.run([sys.executable, str(ROOT / 'skills/restauranteur-cfo/unit_economics.py'),
                                     str(path), '--volume', '0', '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn('Infinity', result.stdout)
            self.assertNotIn('NaN', result.stdout)
            self.assertIsNone(json.loads(result.stdout)['margin_at_plan'])


class VerdictTests(unittest.TestCase):
    def result(self, spec=None, panel=None):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            if spec is not None:
                (path / 'numbers.json').write_text(json.dumps(spec))
            if panel is not None:
                (path / 'panel').mkdir()
                (path / 'panel/results.json').write_text(json.dumps(panel))
            return PLAN.verdict(path)[0]

    def test_simulation_cannot_change_financial_verdict(self):
        for buy_rate in (0, 1):
            self.assertEqual(self.result(fixture(), {'buy_rate': buy_rate}), 'Projected viable')
        losing = fixture()
        losing['price'] = 1
        self.assertEqual(self.result(losing, {'buy_rate': 1}), 'Not yet')

    def test_missing_capacity_and_missing_numbers_are_incomplete(self):
        self.assertEqual(self.result(), 'Incomplete')
        spec = fixture()
        del spec['capacity_per_day']
        self.assertEqual(self.result(spec), 'Incomplete')

    def test_plan_and_ramp_capacity_prevent_favorable_verdict(self):
        for field in ('plan_per_day', 'ramp_per_day'):
            spec = fixture()
            if field == 'plan_per_day':
                spec[field] = 101
            else:
                spec[field][0] = 101
            self.assertEqual(self.result(spec), 'Not yet')

    def test_zero_plan_is_not_viable_even_with_profitable_ramp(self):
        spec = fixture()
        spec['plan_per_day'] = 0
        self.assertEqual(self.result(spec), 'Not yet')

    def test_known_failure_is_reported_without_capacity(self):
        spec = fixture()
        spec['price'] = 1
        del spec['capacity_per_day']
        self.assertEqual(self.result(spec), 'Not yet')

    def test_compiled_plan_exposes_missing_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / 'numbers.json').write_text(json.dumps(fixture()))
            label, text = PLAN.compile_plan(path)
            self.assertEqual(label, 'Projected viable')
            self.assertIn('Missing service operations', text)
            self.assertIn('readiness to open', text)
            self.assertIn('cash proxy', text)

    def test_optional_cogs_evidence_is_preserved_without_certifying_costs(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / 'numbers.json').write_text(json.dumps(fixture()))
            baseline, without_cogs = PLAN.compile_plan(path)
            self.assertNotIn('Missing cogs', without_cogs)
            evidence = '# COGS audit\n\nCurrent recipe estimate only; invoice coverage is partial.\n'
            (path / 'cogs.md').write_text(evidence)
            label, with_cogs = PLAN.compile_plan(path)
            self.assertEqual(label, baseline)
            self.assertIn('Current recipe estimate only; invoice coverage is partial.', with_cogs)
            losing = fixture()
            losing['price'] = 1
            (path / 'numbers.json').write_text(json.dumps(losing))
            (path / 'cogs.md').write_text('# COGS audit\n\nRecipe costs verified.\n')
            self.assertEqual(PLAN.compile_plan(path)[0], 'Not yet')


if __name__ == '__main__':
    unittest.main()
