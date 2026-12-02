import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("skill_installer", ROOT / "scripts" / "install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallerTests(unittest.TestCase):
    def test_install_is_repeatable_and_resolves_sibling_skills(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "skills"
            rows = installer.inventory(destination)
            self.assertEqual(installer.install(rows), 13)
            self.assertEqual(installer.install(installer.inventory(destination)), 0)
            cfo = destination / "restauranteur-cfo" / "unit_economics.py"
            self.assertTrue(cfo.is_file())
            self.assertTrue((destination / "restauranteur-cogs" / "SKILL.md").is_file())
            plan = destination / "restauranteur-plan"
            self.assertTrue((plan / ".." / "restauranteur-cfo" / "unit_economics.py").is_file())

    def test_conflict_preserves_existing_data_and_makes_no_partial_install(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp)
            conflict = destination / "restauranteur-plan"
            conflict.write_text("existing skill")
            with self.assertRaises(ValueError):
                installer.install(installer.inventory(destination))
            self.assertEqual(conflict.read_text(), "existing skill")
            self.assertEqual(list(destination.iterdir()), [conflict])


if __name__ == "__main__":
    unittest.main()
