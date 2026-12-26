#!/usr/bin/env python3
"""Tests of comparator-plan.py on a small repository: python3 scripts/test_comparator_plan.py"""
import importlib.util
import json
import pathlib
import subprocess
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("plan", pathlib.Path(__file__).with_name("comparator-plan.py"))
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)


class Plan(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        for n in "ABCD":
            self.write(f"comparator/{n}.json", json.dumps(
                {"challenge_module": f"Challenge.{n}", "solution_module": f"Solution.{n}"}))
            self.write(f"Challenge/{n}.lean", "module\npublic import Mathlib\n")
            self.write(f"Solution/{n}.lean", f"module\npublic import LeanResearchProofs.{n}\n")
            self.write(f"LeanResearchProofs/{n}.lean", "module\npublic import Mathlib\n")
        # A and B share Defs, which imports Base.
        for n in "AB":
            self.write(f"LeanResearchProofs/{n}.lean", "module\nimport all LeanResearchProofs.Defs\n")
        self.write("LeanResearchProofs/Defs.lean", "module\npublic meta import LeanResearchProofs.Base\n")
        self.write("LeanResearchProofs/Base.lean", "module\n")
        self.write("README.md", "")
        self.write("lakefile.toml", "")
        self.git("init", "-q")
        self.commit()

    def write(self, path, text):
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        (self.root / path).write_text(text, encoding="utf-8")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com",
                        "-c", "commit.gpgsign=false", *args], cwd=self.root, check=True, capture_output=True)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "x")

    def chosen(self, base="HEAD^"):
        shards = cp.plan(self.root, base)
        self.assertTrue(all(s["configs"] for s in shards))
        return "".join(sorted(pathlib.Path(c).stem for s in shards for c in s["configs"].split()))

    def after(self, path, text="changed\n"):
        self.write(path, text)
        self.commit()
        return self.chosen()

    def test_everything_without_a_base(self):
        self.assertEqual(self.chosen(None), "ABCD")

    def test_own_files(self):
        self.assertEqual(self.after("LeanResearchProofs/C.lean"), "C")
        self.assertEqual(self.after("Challenge/D.lean"), "D")
        self.assertEqual(self.after("Solution/D.lean", "module\npublic import LeanResearchProofs.D\n--\n"), "D")

    def test_changed_configuration(self):
        text = (self.root / "comparator/C.json").read_text(encoding="utf-8")
        self.assertEqual(self.after("comparator/C.json", text + "\n"), "C")

    def test_shared_file_through_another(self):
        self.assertEqual(self.after("LeanResearchProofs/Base.lean"), "AB")

    def test_deleted_or_renamed_import(self):
        self.git("mv", "LeanResearchProofs/Base.lean", "LeanResearchProofs/Base2.lean")
        self.commit()
        self.assertEqual(self.chosen(), "AB")

    def test_text_only(self):
        self.assertEqual(self.after("README.md"), "")
        self.assertEqual(cp.plan(self.root, "HEAD^"), [])
        self.assertEqual(self.after("Audit.lean"), "")

    def test_build_files_and_unknown_files(self):
        for path in ("lakefile.toml", "lakefile.lean", "New.lean", "lean-toolchain", "lake-manifest.json",
                     ".github/workflows/ci.yml", "scripts/verify-comparator.sh", "scripts/comparator-plan.py", "new.txt"):
            self.assertEqual(self.after(path), "ABCD", path)

    def test_bad_base_is_an_error(self):
        with self.assertRaises(subprocess.CalledProcessError):
            cp.plan(self.root, "nowhere")


if __name__ == "__main__":
    unittest.main()
