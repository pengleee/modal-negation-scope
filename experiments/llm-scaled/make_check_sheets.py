"""Make one check sheet per language for a native speaker (CSV, opens in Excel).

Usage: python3 -I make_check_sheets.py items.jsonl check_sheets/

One row per sentence. The checker marks whether the sentence is natural and,
for each of two situations, which readings it can have. merge_checks.py turns
the filled sheets into checked.csv (the item list run_scaled.py --only-checked
takes) and a table of where the checker disagrees with the gold reading.
"""
import csv, json, os, sys

INSTRUCTIONS = """# Instructions for the native-speaker check

Thank you for helping. To return your sheet, see [CONTRIBUTING.md](../../../CONTRIBUTING.md). The file for your language has about 10-15 short sentences.
They were written by an AI model, so some may sound wrong. Please mark each one.

For each sentence:

1. **natural**: is this something a native speaker would say? Write `yes`, `no`,
   or `unsure`. If you would say it differently, write your version in `better_version`.

2. Imagine two situations.
   - **RULES**: someone explains to you the rules of your workplace, or of an office
     you have to visit.
   - **GOAL**: you need to get a document from an office in another city before a
     deadline, and a friend tells you what you need to do.

   In each situation, can the sentence mean the following? Write `yes` or `no` in each
   column. Both can be `yes` if the sentence can mean either.
   - `rules_not_required`: "The rules do not require it: it is allowed, but not obligatory."
   - `rules_forbidden`: "The rules do not allow it: it is forbidden."
   - `goal_not_needed`: "To reach the goal, it is not necessary: it is one option, but not needed."
   - `goal_ruled_out`: "To reach the goal, it is not possible: that option is ruled out."

3. Anything else goes in `comments`.

Please answer from your own feeling as a speaker. There are no right answers.
"""

COLS = ["row", "sentence", "meaning_in_english", "natural", "better_version",
        "rules_not_required", "rules_forbidden", "goal_not_needed", "goal_ruled_out", "comments"]


def main(items_path, outdir):
    os.makedirs(outdir, exist_ok=True)
    items = [json.loads(l) for l in open(items_path, encoding="utf-8")]
    by_lang = {}
    for it in items:
        if it["iso"] == "eng":
            continue
        key = (it["iso"], it["form_id"], it["prop"])
        by_lang.setdefault((it["iso"], it["language"]), {})[key] = it
    for (iso, lang), sents in by_lang.items():
        path = os.path.join(outdir, f"{iso}-{lang.lower()}.csv")
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(COLS)
            for n, ((_, form_id, prop), it) in enumerate(sorted(sents.items(), key=lambda kv: (kv[0][2], kv[0][1])), 1):
                gloss = f"modal + negation, about: {it['p']}"
                w.writerow([f"{iso}-{n:02d}", it["sentence"], gloss, "", "", "", "", "", "", ""])
        # key linking sheet rows to items (kept out of the checker's sheet)
        with open(os.path.join(outdir, f"{iso}-key.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["row", "form_id", "prop"])
            for n, ((_, form_id, prop), _) in enumerate(sorted(sents.items(), key=lambda kv: (kv[0][2], kv[0][1])), 1):
                w.writerow([f"{iso}-{n:02d}", form_id, prop])
        print("wrote", path, len(sents), "sentences")
    open(os.path.join(outdir, "INSTRUCTIONS.md"), "w", encoding="utf-8").write(INSTRUCTIONS)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
