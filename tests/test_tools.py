"""Offline checks. The inputs are invented and kept outside the repository."""
import contextlib
import io
from itertools import product
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "skills"
SEARCH = TOOLS / "research-exploration/scripts/prior_search.py"
PACKET = TOOLS / "mock-review/scripts/prepare_packet.py"
TRACE = TOOLS / "paper-writing/scripts/number_trace.py"


class LocalTools(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)

    def run_tool(self, script, *args, expected=0):
        result = subprocess.run([sys.executable, "-B", script, *args], cwd=self.work,
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stderr)
        return result.stdout

    def test_search_default_never_queries_or_saves(self):
        search = runpy.run_path(str(SEARCH))
        out = self.work / "result.json"
        with patch("urllib.request.urlopen") as send, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(search["main"](["citation bias", "--json", str(out)]), 0)
        send.assert_not_called()
        self.assertFalse(out.exists())

    def test_failed_search_is_not_an_empty_success(self):
        attempt = runpy.run_path(str(SEARCH))["attempt"]
        with patch("urllib.request.urlopen", side_effect=TimeoutError()) as send:
            search = runpy.run_path(str(SEARCH))
            _, _, error = attempt(lambda: search["search_arxiv"]("toy", 1), 0)
        self.assertEqual(send.call_count, 2)
        self.assertTrue(error)
        self.assertEqual(attempt(lambda: (0, []), 0), (0, [], ""))

    def test_packet_preserves_existing_output(self):
        (self.work / "prompt.md").write_text("Check the claim.", encoding="utf-8")
        (self.work / "toy.md").write_text("A public example.", encoding="utf-8")
        args = ("out.md", "prompt.md", "toy.md")
        self.run_tool(PACKET, *args)
        out = self.work / "out.md"
        original = out.read_text(encoding="utf-8")
        self.assertIn("A public example.", original)
        self.assertEqual(out.stat().st_mode & 0o077, 0)
        (self.work / "toy.md").write_text("Revised.", encoding="utf-8")
        self.run_tool(PACKET, *args, expected=2)
        self.assertEqual(out.read_text(encoding="utf-8"), original)

    def test_packet_rejects_symlink_inputs(self):
        (self.work / "toy.md").write_text("Example", encoding="utf-8")
        (self.work / "link.md").symlink_to("toy.md")
        self.run_tool(PACKET, "out.md", "toy.md", "link.md", expected=2)
        self.assertFalse((self.work / "out.md").exists())

    def test_number_trace_checks_the_denominator_and_rounding(self):
        source = self.work / "measurements.md"
        source.write_text("0.719 and 12/20", encoding="utf-8")
        report = self.work / "report.md"
        report.write_text("72% and 12/20", encoding="utf-8")
        self.run_tool(TRACE, report, "--source", source)
        report.write_text("72% and 12/21", encoding="utf-8")
        output = self.run_tool(TRACE, report, "--source", source, expected=1)
        self.assertIn("12/21", output)
        self.assertNotIn("72%", output)

    def test_only_minority_last_separates_the_rules(self):
        predict = runpy.run_path(str(ROOT / "examples/mock-review-toy/compare_rules.py"))["predict"]
        for labels in product("AB", repeat=4):
            last, majority = predict(labels)
            self.assertEqual(last, labels[-1])
            self.assertEqual(last != majority, labels.count(labels[-1]) == 1)
