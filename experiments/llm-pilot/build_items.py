"""Build items.jsonl for the LLM pilot from data/neg_scope_cells.csv.

Usage: python3 -I build_items.py ../../data/neg_scope_cells.csv items.jsonl
Standard library only.
"""
import csv, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sentences import SENTENCES, NONEPI_P, EPI_P  # noqa: E402

LANGS = {"ell": "Greek", "heb": "Hebrew", "jpn": "Japanese", "nld": "Dutch",
         "pes": "Persian", "rus": "Russian", "spa": "Spanish", "tur": "Turkish",
         "yue": "Cantonese"}
SCOPED = {"NEG>POS", "NEG>NEC", "POS>NEG", "NEC>NEG"}
OTHER = {"notNec": "impos", "impos": "notNec"}


def main(src, dst):
    rows = list(csv.DictReader(open(src, encoding="utf-8")))
    items, skipped = [], []
    for r in rows:
        if r["iso"] not in LANGS or r["inferred_scope"] not in SCOPED:
            continue
        if "none given" in r["full_form"]:
            skipped.append((r["iso"], r["full_form"], r["flavor"], "no full_form in dataset"))
            continue
        if r["negated_meaning"] not in OTHER:
            skipped.append((r["iso"], r["full_form"], r["flavor"], r["negated_meaning"] + " reading not tested"))
            continue
        kind = "epi" if r["flavor"] == "epistemic" else "nonepi"
        key = (r["iso"], r["full_form"], kind)
        if key not in SENTENCES:
            skipped.append((r["iso"], r["full_form"], r["flavor"], "no sentence written"))
            continue
        sent, conf, note = SENTENCES[key]
        tested = r["negated_meaning"]
        # Forced-choice target: the accepted reading; for a rejected reading, the other one.
        gold_pref = tested if r["judgment"] == "1" else OTHER[tested]
        # Baseline: negation always takes scope over the modal's base force.
        neg_wide = "notNec" if r["base_force"] == "NEC" else "impos"
        items.append({
            "item_id": f"{r['iso']}-{len(items):03d}",
            "iso": r["iso"], "language": LANGS[r["iso"]],
            "expression": r["expression"], "full_form": r["full_form"],
            "flavor": r["flavor"], "tested_reading": tested,
            "judgment": int(r["judgment"]), "inferred_scope": r["inferred_scope"],
            "base_force": r["base_force"], "gold_pref": gold_pref,
            "neg_wide_baseline": neg_wide,
            "sentence": sent, "p": EPI_P if kind == "epi" else NONEPI_P,
            "sentence_conf": conf, "sentence_note": note,
            "sentence_author": "Claude (not native-checked)",
        })
    with open(dst, "w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    print(f"{len(items)} items written to {dst}")
    for s in skipped:
        print("skipped:", *s)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
