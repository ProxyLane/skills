"""Offline validation tests for skill metadata, README catalog sync, and proxylane-mcp workflow rules."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
DEPRECATED_ALIASES = {"proxylane-reseller"}


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise AssertionError("Missing YAML frontmatter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.startswith(" "):
            continue
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


class SkillCatalogTest(unittest.TestCase):
    def test_every_skill_has_valid_frontmatter(self):
        skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
        self.assertGreaterEqual(len(skill_dirs), 4)
        for skill_dir in skill_dirs:
            skill_md = skill_dir / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"Missing {skill_md}")
            meta = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            self.assertEqual(meta.get("name"), skill_dir.name)
            self.assertTrue(meta.get("description"))
            self.assertEqual(meta.get("license"), "MIT")

    def test_readme_catalogs_every_active_skill_and_install_command(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        active = {
            p.name for p in SKILLS_DIR.iterdir() if p.is_dir()
        } - DEPRECATED_ALIASES
        for name in sorted(active):
            self.assertIn(f"[`{name}`](skills/{name}/SKILL.md)", readme)
            self.assertIn(f"npx skills add ProxyLane/skills --skill {name}", readme)

    def test_proxylane_mcp_skill_covers_oauth_workflows_and_references(self):
        text = (SKILLS_DIR / "proxylane-mcp" / "SKILL.md").read_text(encoding="utf-8")
        required = [
            "claude mcp add --scope user --transport http proxylane https://proxylane.dev/mcp",
            "codex mcp add proxylane --url https://proxylane.dev/mcp && codex mcp login proxylane",
            "get_account",
            "residential_list_locations",
            "residential_check_connection",
            "ok: true",
            "max_score",
            "25",
            "residential_create_connections",
            '"octo"',
            '"adspower"',
            '"dolphin"',
            '"url"',
            "isp_list_products",
            "isp_quote_order",
            "isp_list_orders",
            "https://proxylane.dev/integrations",
            "https://proxylane.dev/tools/proxy-config-generator",
            "https://proxylane.dev/llms.txt",
        ]
        for token in required:
            self.assertIn(token, text)
        self.assertNotRegex(text, r"\.proxylane\.local\b")
        self.assertNotRegex(text, r"\bplr_[A-Za-z0-9]{16,}\b")


if __name__ == "__main__":
    unittest.main()
