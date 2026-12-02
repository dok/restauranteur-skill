import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("package", ROOT / "scripts/package.py")
package = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(package)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "source"
        self.root.mkdir()
        for name in package.ROOT_FILES:
            shutil.copy2(ROOT / name, self.root / name)
        for name in ("skills", "assets"):
            shutil.copytree(ROOT / name, self.root / name, ignore=shutil.ignore_patterns("__pycache__"))
        package.sync_metadata(self.root, write=True)
        self.output = Path(self.temp.name) / "output"

    def test_archive_installs_all_skills_with_notices_and_sibling_links(self):
        archive = package.build(self.root, self.output)
        with zipfile.ZipFile(archive) as bundle:
            bundle.extractall(Path(self.temp.name) / "installed")
        installed = Path(self.temp.name) / "installed"
        skills = sorted((installed / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 13)
        for skill in skills:
            self.assertEqual((skill.parent / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
            self.assertTrue((skill.parent / "NOTICE.md").is_file())
        self.assertTrue((skills[0].parent / "../restauranteur-cfo/unit_economics.py").is_file())
        manifest = json.loads((installed / "plugin.json").read_text())
        icon = manifest["extensions"]["com.openai"]["interface"]["logo"]
        self.assertTrue((installed / icon).is_file())

    def test_build_is_reproducible(self):
        first = package.build(self.root, self.output).read_bytes()
        second = package.build(self.root, self.output).read_bytes()
        self.assertEqual(first, second)

    def test_stale_metadata_prevents_build_until_regenerated(self):
        path = self.root / "plugin.json"
        data = json.loads(path.read_text())
        data["version"] = "0.2.0"
        path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "stale files"):
            package.build(self.root, self.output)
        package.sync_metadata(self.root, write=True)
        self.assertEqual(package.build(self.root, self.output).name, "restauranteur-0.2.0.zip")

    def test_workspace_data_and_dotfiles_are_excluded(self):
        for name in (".env", "skills/restauranteur/.env", "skills/restauranteur/.private/data.json", "outputs/business.json"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("fictional private fixture")
        with zipfile.ZipFile(package.build(self.root, self.output)) as bundle:
            self.assertFalse(any(".env" in name or ".private" in name or name.startswith("outputs/") for name in bundle.namelist()))

    def test_symlink_cannot_import_external_data(self):
        external = Path(self.temp.name) / "external.json"
        external.write_text('{"fictional": "private"}')
        (self.root / "skills/restauranteur/external.json").symlink_to(external)
        with self.assertRaisesRegex(ValueError, "symlink"):
            package.build(self.root, self.output)


if __name__ == "__main__":
    unittest.main()
