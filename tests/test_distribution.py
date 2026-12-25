"""Run from any working directory. Nothing is installed in the user's home."""
import csv
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md"))


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="test home ")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.codex = self.home / ".agents/skills"
        self.claude = self.home / ".claude/skills"

    def run_install(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", ROOT / "install.py", *args],
            cwd=self.home, env=dict(os.environ, HOME=str(self.home)),
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, expected, result.stderr)

    def test_preview_and_unknown_names_make_no_directories(self):
        self.run_install("claude", "--dry-run")
        self.run_install("claude", "../example", expected=2)
        self.assertFalse(self.claude.parent.exists())

    def test_single_skill_works_without_its_neighbours(self):
        name = "research-exploration"
        self.run_install("codex", name)
        self.assertEqual(list(self.codex.iterdir()), [self.codex / name])
        script = self.codex / name / "scripts/prior_search.py"
        subprocess.run([sys.executable, "-B", script, "toy"], cwd=self.home,
                       capture_output=True, check=True)

    def test_full_install_is_repeatable_and_clients_are_separate(self):
        for client, base in (("claude", self.claude), ("codex", self.codex)):
            self.run_install(client)
            self.run_install(client)
            for name in NAMES:
                self.assertTrue((base / name / "SKILL.md").samefile(SKILLS / name / "SKILL.md"))
        self.run_install("claude", "--unlink")
        self.assertEqual(list(self.claude.iterdir()), [])
        self.assertEqual(sorted(p.name for p in self.codex.iterdir()), NAMES)

    def test_collision_aborts_before_changes_and_preserves_user_files(self):
        existing = self.codex / NAMES[-1]
        existing.mkdir(parents=True)
        local = existing / "SKILL.md"
        local.write_text("mine", encoding="utf-8")
        self.run_install("codex", expected=2)
        self.assertEqual(list(self.codex.iterdir()), [existing])
        self.run_install("codex", "--unlink")
        self.assertEqual(local.read_text(encoding="utf-8"), "mine")

    def test_unrelated_links_are_neither_replaced_nor_unlinked(self):
        self.claude.mkdir(parents=True)
        other = self.claude / NAMES[0]
        other.symlink_to(self.home / "not-here")
        self.run_install("claude", expected=2)
        self.run_install("claude", NAMES[1])
        self.run_install("claude", "--unlink")
        self.assertTrue(other.is_symlink())
        self.assertEqual(list(self.claude.iterdir()), [other])


class PublicExamples(unittest.TestCase):
    def test_readmes_reach_every_installable_skill(self):
        for doc in ("README.md", "README.en.md"):
            text = (ROOT / doc).read_text(encoding="utf-8")
            self.assertEqual(set(re.findall(r"\(skills/([a-z-]+)/SKILL\.md\)", text)), set(NAMES))
        for name in NAMES:
            text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("name: " + name, text.split("---", 2)[1].splitlines())

    def test_local_markdown_links_resolve(self):
        for doc in ROOT.rglob("*.md"):
            if any(p.startswith(".") for p in doc.relative_to(ROOT).parts):
                continue
            for link in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if not url.scheme and url.path:
                    target = (doc.parent / unquote(url.path)).resolve()
                    self.assertIn(ROOT, [target, *target.parents], link)
                    self.assertTrue(target.exists(), f"{doc.name}: {link}")

    def test_figure_counts_and_all_controls(self):
        with (ROOT / "examples/tofu.csv").open(encoding="utf-8") as data:
            rows = {int(r["authors"]): r for r in csv.DictReader(data)}
        self.assertEqual(sorted(rows), list(range(2, 21)))
        for n, counts in {2: (189, 190), 10: (299, 1000), 20: (0, 1)}.items():
            self.assertEqual((int(rows[n]["NPO"]), int(rows[n]["panels"])), counts)
        for r in rows.values():
            self.assertTrue(0 <= int(r["NPO"]) <= int(r["panels"]))
            for i in range(10):
                self.assertEqual(r[f"twin_s{i}"], r["panels"])

    def test_plugin_identity_and_citation_version(self):
        plugin = ROOT / ".claude-plugin"
        info = json.loads((plugin / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((plugin / "marketplace.json").read_text(encoding="utf-8"))
        self.assertIn(info["name"], [p["name"] for p in market["plugins"]])
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn('version: "' + info["version"] + '"', cff.splitlines())
