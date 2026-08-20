import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / ".codex-plugin" / "plugin.json"
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
SKILL_PATH = ROOT / "skills" / "marketing-os" / "SKILL.md"
ACTIVATION_PATH = ROOT / "tests" / "chatgpt-activation-cases.json"

EXPECTED_ROUTE_FILES = {
    "audit": "audit.md",
    "geo": "geo.md",
    "copy": "copy.md",
    "hooks": "hooks.md",
    "paid-ads": "paid-ads.md",
    "email": "email.md",
    "social": "social.md",
    "launch": "launch.md",
    "positioning": "positioning.md",
    "competitive": "competitive.md",
    "app-store": "app-store.md",
    "analytics": "analytics.md",
}


class ChatGPTPluginPackageTests(unittest.TestCase):
    def test_native_manifest_is_valid_and_skills_only(self):
        manifest = json.loads(MANIFEST_PATH.read_text())
        self.assertEqual(manifest["name"], "marketing-os")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertTrue(manifest["description"].strip())
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertTrue((ROOT / manifest["skills"]).is_dir())
        self.assertNotIn("mcpServers", manifest)
        self.assertNotIn("apps", manifest)
        self.assertNotIn("hooks", manifest)

    def test_cross_host_compatibility_is_preserved(self):
        self.assertTrue((ROOT / ".claude-plugin" / "plugin.json").is_file())
        self.assertTrue((ROOT / ".claude-plugin" / "marketplace.json").is_file())

    def test_repo_marketplace_points_to_plugin_root(self):
        marketplace = json.loads(MARKETPLACE_PATH.read_text())
        self.assertEqual(marketplace["name"], "marketing-os-local")
        plugin = marketplace["plugins"][0]
        self.assertEqual(plugin["name"], "marketing-os")
        self.assertEqual(plugin["source"]["source"], "local")
        self.assertEqual(plugin["source"]["path"], "./")
        self.assertEqual(plugin["policy"]["installation"], "AVAILABLE")
        self.assertEqual(plugin["policy"]["authentication"], "ON_INSTALL")

    def test_skill_frontmatter_and_exclusions_are_preserved(self):
        text = SKILL_PATH.read_text()
        frontmatter_match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
        self.assertIsNotNone(frontmatter_match)
        frontmatter = frontmatter_match.group(1)
        self.assertRegex(frontmatter, r"(?m)^name:\s*marketing-os\s*$")
        self.assertIn("Not for pure engineering, legal, or finance.", frontmatter)

    def test_routed_reference_modules_exist(self):
        references = ROOT / "skills" / "marketing-os" / "references"
        for route, filename in EXPECTED_ROUTE_FILES.items():
            with self.subTest(route=route):
                self.assertTrue((references / filename).is_file(), filename)

    def test_activation_fixture_meets_submission_floor(self):
        cases = json.loads(ACTIVATION_PATH.read_text())
        self.assertGreaterEqual(len(cases["positive"]), 5)
        self.assertGreaterEqual(len(cases["negative"]), 3)
        for case in cases["positive"]:
            self.assertIn(case["expected_route"], EXPECTED_ROUTE_FILES)
        for case in cases["negative"]:
            self.assertIs(case["expected_activation"], False)


if __name__ == "__main__":
    unittest.main()
