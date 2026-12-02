"""Regression checks for panel integrity and descriptive menu pricing."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


panel = module("panel", "skills/restauranteur-consumer/panel.py")
pricing = module("pricing", "skills/restauranteur-pricing/van_westendorp.py")


class MarketTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.folder = Path(self.temporary.name)
        self.customer = json.loads((ROOT / "skills/restauranteur-consumer/customer.example.json").read_text())
        self.customer_file = self.folder / "customer.json"
        self.customer_file.write_text(json.dumps(self.customer))
        self.pitch_file = self.folder / "pitch.md"
        self.pitch_file.write_text("A 12oz latte for USD 5.50 before tax, weekday pickup.")
        self.run = self.folder / "run"
        panel.init(str(self.run), str(self.customer_file), str(self.pitch_file), n=5, seed=7)

    def answer(self, pid="P001"):
        return {"id": pid, "buys": True, "purchases_first_month": 2, "reason_code": "convenience",
                "reason": "It fits the commute.", "objection": "Queue time.", "would_change_my_mind": "",
                "price_too_cheap": 2, "price_cheap": 4, "price_expensive": 6, "price_too_expensive": 8}

    def test_run_cannot_be_reinitialized_and_answers_survive(self):
        answer = self.answer()
        path = panel.save(str(self.run), "P001", json.dumps(answer))
        with self.assertRaises(panel.PanelError):
            panel.init(str(self.run), str(self.customer_file), str(self.pitch_file), n=10, seed=9)
        self.assertEqual(json.loads(Path(path).read_text()), answer)
        self.assertEqual(len(panel.load_state(str(self.run))[1]), 5)

    def test_save_validates_before_write_and_preserves_valid_answer(self):
        answer = self.answer()
        path = panel.save(str(self.run), "P001", json.dumps(answer))
        for replacement in ({"id": "P001"}, dict(answer, price_cheap=float("inf")), dict(answer, buys=False)):
            with self.assertRaises(panel.PanelError):
                panel.save(str(self.run), "P001", json.dumps(replacement))
            self.assertEqual(json.loads(Path(path).read_text()), answer)
        self.assertEqual(panel.save(str(self.run), "P001", json.dumps(answer)), path)
        with self.assertRaises(panel.PanelError):
            panel.save(str(self.run), "P001", json.dumps(dict(answer, reason="Changed response.")))

    def test_customer_weights_and_wave_are_checked(self):
        for bad in (-1, float("nan"), float("inf")):
            customer = dict(self.customer, segments=[dict(self.customer["segments"][0], share=bad)])
            with self.assertRaises(panel.PanelError):
                panel.deal(customer, 5)
        with self.assertRaises(panel.PanelError):
            panel.write_briefs(str(self.run), 0)
        waves = panel.write_briefs(str(self.run), 2)
        self.assertEqual([len(wave) for wave in waves], [2, 2, 1])
        self.assertIn(self.customer["context"], Path(waves[0][0][1]).read_text())

    def test_tally_uses_only_valid_answers_and_preserves_profile(self):
        answer = dict(self.answer(), segment="Injected segment")
        panel.save(str(self.run), "P001", json.dumps(answer))
        (self.run / "answers/P002.json").write_text('[]')
        result = panel.tally(str(self.run))
        self.assertEqual(result["answered"], 1)
        self.assertEqual(len(result["skipped"]), 4)
        self.assertNotEqual(result["by_segment"][0][0], "Injected segment")
        self.assertEqual(result["source_kind"], "simulated")

    def test_pricing_drops_invalid_data_and_labels_provenance(self):
        for i in range(5):
            (self.run / ("answers/R%d.json" % i)).write_text(json.dumps(self.answer()))
        for name, data in (("bad", []), ("infinite", dict(self.answer(), price_too_expensive=float("inf"))),
                           ("order", dict(self.answer(), price_cheap=9))):
            (self.run / ("answers/%s.json" % name)).write_text(json.dumps(data))
        rows, dropped = pricing.read(self.run / "answers")
        self.assertEqual((len(rows), dropped), (5, 3))
        result = pricing.analyse(rows)
        self.assertAlmostEqual(result["points"]["OPP"], 5)
        self.assertIn("Stated guest survey responses", pricing.report(result, dropped, source_kind="survey"))
        self.assertNotIn("Simulated", pricing.report(result, dropped, source_kind="survey"))

    def test_degenerate_prices_and_grid_errors(self):
        result = pricing.analyse([(5, 5, 5, 5)] * 5)
        self.assertEqual(result["range"], [5, 5])
        self.assertEqual(result["points"]["IPP"], 5)
        for step in (0, -1, float("nan"), 1e-20):
            with self.assertRaises(pricing.PricingError):
                pricing.analyse([(2, 4, 6, 8)] * 5, step=step)


if __name__ == "__main__":
    unittest.main()
