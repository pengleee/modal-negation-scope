"""Regression tests for the native-speaker merge CLI (stdlib only)."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name("merge_checks.py")
FIELDS = ["row", "sentence", "meaning_in_english", "natural", "better_version",
          "rules_not_required", "rules_forbidden", "goal_not_needed",
          "goal_ruled_out", "comments"]
ITEMS = [
    dict(item_id="deon", iso="spa", form_id="no_deber", prop="cash",
         flavor="deontic", sentence="No debes pagar en efectivo.",
         gold="impos", gold_source="dataset"),
    dict(item_id="tele", iso="spa", form_id="no_deber", prop="cash",
         flavor="teleological", sentence="No debes pagar en efectivo.",
         gold="impos", gold_source="expected"),
    dict(item_id="eng", iso="eng", form_id="must_not", prop="cash",
         flavor="deontic", sentence="You must not pay in cash.",
         gold="impos", gold_source="control"),
]
A = dict(row="spa-01", natural="yes", rules_not_required="no",
         rules_forbidden="yes", goal_not_needed="no", goal_ruled_out="yes",
         comments="first opinion", better_version="Alternative A")
B = dict(row="spa-01", natural="yes", rules_not_required="yes",
         rules_forbidden="no", goal_not_needed="no", goal_ruled_out="yes",
         comments="second opinion", better_version="Alternative B")


def write(path, fields, rows):
    encoding = "utf-8" if path.name.endswith("-key.csv") else "utf-8-sig"
    with path.open("w", encoding=encoding, newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class MergeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.sheets = self.root / "sheets"
        self.sheets.mkdir()
        self.items = self.root / "items.jsonl"
        self.items.write_text("".join(json.dumps(it) + "\n" for it in ITEMS),
                              encoding="utf-8")
        write(self.sheets / "spa-key.csv", ["row", "form_id", "prop"],
              [dict(row="spa-01", form_id="no_deber", prop="cash")])
        write(self.sheets / "spa-spanish.csv", FIELDS, [dict(row="spa-01")])

    def sheet(self, name, *rows):
        write(self.sheets / f"spa-{name}.csv", FIELDS, rows)

    def merge(self, check=True):
        return subprocess.run([sys.executable, "-I", str(SCRIPT),
                               str(self.items), str(self.sheets),
                               str(self.root / "checked.csv")],
                              capture_output=True, text=True, check=check)

    def outputs(self):
        return tuple(read(self.root / name) for name in
                     ("checked.csv", "checked_responses.csv", "checked_disagreements.csv"))

    def test_two_checkers_order_independent(self):
        self.sheet("001", A)
        self.sheet("002", B)
        self.merge()
        kept, responses, disagreements = self.outputs()
        self.assertEqual([r["keep"] for r in kept], ["yes", "yes", "yes"])
        self.assertEqual(len(responses), 4)  # two contexts x two checkers
        self.assertEqual({r["sheet"] for r in responses}, {"spa-001.csv", "spa-002.csv"})
        self.assertEqual({r["better_version"] for r in responses},
                         {"Alternative A", "Alternative B"})
        self.assertEqual(len(disagreements), 2)
        self.assertTrue(all(r["item_id"] == "deon" and "reading conflict" in r["reason"]
                            for r in disagreements))
        self.assertEqual({r["checker"] for r in disagreements}, {"notNec", "impos"})
        # Swap the order in which each opinion is read, not the data itself.
        self.sheet("001", B)
        self.sheet("002", A)
        self.merge()
        new_kept, new_responses, new_disagreements = self.outputs()
        self.assertEqual(kept, new_kept)
        for old, new in ((responses, new_responses), (disagreements, new_disagreements)):
            self.assertCountEqual([{k: v for k, v in r.items() if k != "sheet"} for r in old],
                                  [{k: v for k, v in r.items() if k != "sheet"} for r in new])
        self.assertEqual(self.items.read_text(encoding="utf-8"),
                         "".join(json.dumps(it) + "\n" for it in ITEMS))

    def test_naturalness_conflict_pending_review(self):
        self.sheet("001", A)
        self.sheet("002", dict(B, natural="no"))
        self.merge()
        kept, responses, disagreements = self.outputs()
        self.assertEqual([r["keep"] for r in kept], ["no", "no", "yes"])
        self.assertTrue(all("conflicting naturalness" in r["why"] for r in kept[:2]))
        self.assertEqual(len(responses), 4)
        self.assertEqual(len(disagreements), 4)
        self.assertTrue(all("naturalness conflict" in r["reason"] for r in disagreements))
        self.sheet("001", dict(B, natural="no"))
        self.sheet("002", A)
        self.merge()
        self.assertEqual(self.outputs()[0], kept)

    def test_blank_templates_and_single_checker(self):
        self.merge()
        kept, responses, disagreements = self.outputs()
        self.assertEqual([r["keep"] for r in kept], ["no", "no", "yes"])
        self.assertEqual((responses, disagreements), ([], []))
        self.sheet("001", A)
        self.merge()
        kept, responses, disagreements = self.outputs()
        self.assertEqual([r["keep"] for r in kept], ["yes", "yes", "yes"])
        self.assertEqual(len(responses), 2)
        self.assertEqual(disagreements, [])

    def test_incomplete_reading_not_neither(self):
        self.sheet("001", dict(A, rules_not_required="", rules_forbidden=""))
        self.merge()
        kept, responses, disagreements = self.outputs()
        self.assertEqual(kept[0]["keep"], "yes")
        self.assertEqual(responses[0]["checker"], "incomplete")
        self.assertEqual(disagreements[0]["reason"], "incomplete reading")

    def test_duplicate_row_rejected(self):
        self.sheet("001", A, B)
        result = self.merge(check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate row", result.stderr)
        self.assertFalse((self.root / "checked.csv").exists())

    def test_unknown_row_rejected(self):
        self.sheet("001", dict(A, row="spa-99"))
        result = self.merge(check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unknown row", result.stderr)
        self.assertFalse((self.root / "checked.csv").exists())


if __name__ == "__main__":
    unittest.main()
