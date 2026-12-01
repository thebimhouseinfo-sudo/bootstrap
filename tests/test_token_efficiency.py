"""Compact output regression and scoped reviewed-work instructions."""
import pathlib
import subprocess
import sys
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
SOURCE = REPO / "project-template"


class TokenEfficiencyTests(unittest.TestCase):
    def test_compact_preview_keeps_summary_and_conflicts(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            args = [sys.executable, str(REPO / "install.py"), "--target", folder,
                    "--tier", "Standard", "--runtime", "codex", "--staged"]
            full = subprocess.run(args, capture_output=True, text=True)
            compact = subprocess.run(args + ["--compact"], capture_output=True, text=True)
            self.assertEqual(full.returncode, compact.returncode)
            self.assertEqual(full.returncode, 0, full.stdout + full.stderr)
            self.assertLess(len(compact.stdout), len(full.stdout))
            self.assertEqual([x for x in full.stdout.splitlines() if x.startswith("SUMMARY:")],
                             [x for x in compact.stdout.splitlines() if x.startswith("SUMMARY:")])
            self.assertFalse((root / "AGENTS.md").exists())
            (root / "AGENTS.md").write_text("Human-owned", encoding="utf-8")
            conflict = subprocess.run(args + ["--compact"], capture_output=True, text=True)
            self.assertEqual(conflict.returncode, 2)
            self.assertIn("CONFLICT AGENTS.md", conflict.stdout)
            self.assertEqual((root / "AGENTS.md").read_text(encoding="utf-8"), "Human-owned")

    def test_scoped_reviewed_work_and_prompt_budgets(self):
        self.assertLess((SOURCE / "AGENTS.md").stat().st_size, 6500)
        self.assertLess((SOURCE / ".agents/roles/planner.md").stat().st_size, 8000)
        self.assertLess((SOURCE / ".agents/roles/coder.md").stat().st_size, 5500)
        self.assertLess((REPO / "docs/FOR_AI.md").stat().st_size, 6500)
        skill = (SOURCE / ".agents/skills/implement-task/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Ordinary project Coder/Lead also goes directly to Stage B", skill)
        self.assertIn("materially changed design", skill)
