import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from build import ROOT, build


class CatalogTest(unittest.TestCase):
    def test_suggest_questions_is_discoverable_in_claude_code(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            build(ROOT / "skills", output, "KiwordApp/KiwordListen-skills", "skills-test")
            catalog = json.loads((output / "catalog.json").read_text())
            skill = next(s for s in catalog["skills"] if s["id"] == "kw-ask")
            self.assertIn("claude-code", skill["agents"])
            for entry in catalog["skills"]:
                self.assertTrue(entry["id"].startswith("kw-"))
                self.assertEqual(entry["name"], "/" + entry["id"])

    def test_skills_are_discoverable_in_workbuddy(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            build(ROOT / "skills", output, "KiwordApp/KiwordListen-skills", "skills-test")
            catalog = json.loads((output / "catalog.json").read_text())
            for entry in catalog["skills"]:
                self.assertIn("workbuddy", entry["agents"])

    def test_release_assets_and_checksum(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            build(ROOT / "skills", output, "KiwordApp/KiwordListen-skills", "skills-v1.0.0")
            catalog = json.loads((output / "catalog.json").read_text())
            entry = catalog["skills"][0]
            archive = output / f"{entry['id']}-{entry['version']}.zip"
            self.assertEqual(entry["sha256"], hashlib.sha256(archive.read_bytes()).hexdigest())
            with zipfile.ZipFile(archive) as package:
                self.assertIn(f"{entry['id']}/SKILL.md", package.namelist())
                self.assertNotIn(f"{entry['id']}/metadata.json", package.namelist())

    def test_reject_unprefixed_skill_name(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "skills"
            source.mkdir()
            (source / "meeting-recap").mkdir()
            with self.assertRaisesRegex(ValueError, "invalid skill directory"):
                build(source, Path(temp) / "out", "KiwordApp/KiwordListen-skills", "skills-test")

    def test_category_is_independent_of_id(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "skills"
            skill = source / "kw-example"
            skill.mkdir(parents=True)
            metadata = {"id": skill.name, "version": "1.0.0", "name": "/kw-example", "description": "Example", "category": "meeting", "group": "after", "agents": ["codex"], "mcp": []}
            (skill / "metadata.json").write_text(json.dumps(metadata))
            (skill / "SKILL.md").write_text("---\nname: kw-example\ndescription: Example\n---\n")
            build(source, Path(temp) / "out", "KiwordApp/KiwordListen-skills", "skills-test")

    def test_mcp_skills_ship_the_shared_preflight_check(self):
        shared = (ROOT / "shared" / "check-listen.mjs").read_text(encoding="utf-8")
        for directory in sorted((ROOT / "skills").iterdir()):
            metadata = json.loads((directory / "metadata.json").read_text(encoding="utf-8"))
            script = directory / "scripts" / "check-listen.mjs"
            if metadata["mcp"]:
                self.assertTrue(script.is_file(), f"{directory.name} is missing scripts/check-listen.mjs")
                self.assertEqual(script.read_text(encoding="utf-8"), shared)
                skill = (directory / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("node scripts/check-listen.mjs", skill)
            else:
                self.assertFalse(script.exists())

    def test_plugin_marketplaces_share_one_plugin_folder(self):
        repo = ROOT.parent
        claude = json.loads((repo / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        codex = json.loads((repo / ".agents" / "plugins" / "marketplace.json").read_text(encoding="utf-8"))
        claude_plugin = claude["plugins"][0]
        codex_plugin = codex["plugins"][0]
        self.assertEqual(claude_plugin["name"], codex_plugin["name"])
        self.assertEqual((repo / claude_plugin["source"]).resolve(), ROOT.resolve())
        self.assertEqual((repo / codex_plugin["source"]["path"]).resolve(), ROOT.resolve())
        manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], codex_plugin["name"])
        self.assertTrue((ROOT / manifest["skills"]).is_dir())

    def test_plugin_folder_meets_directory_requirements(self):
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        codex = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "kiword-listen")
        self.assertEqual(manifest["name"], codex["name"])
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(len(readme.split()), 40)
        self.assertTrue((ROOT / "LICENSE").is_file())

    def test_reject_invalid_repository(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                build(ROOT / "skills", Path(temp), "../evil", "v1")


if __name__ == "__main__":
    unittest.main()
