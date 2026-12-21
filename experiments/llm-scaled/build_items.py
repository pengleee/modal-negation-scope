"""Build items.jsonl for the scaled LLM test.

Usage: python3 -I build_items.py ../../data/neg_scope_cells.csv items.jsonl

Gold reading of an item (form x flavor):
  dataset   one reading accepted (judgment 1) for that form and flavor, or one
            rejected (judgment 0) and the other untested
  both      both readings accepted: kept, but left out of pair scoring
  expected  the cell is not in the dataset: Claude's expectation from standard
            usage, to be confirmed by the native speaker
"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sentences import FORMS, LANGUAGES, PAIRS, PROP_ORDER, PROPS, S  # noqa: E402

FLAVORS = ("deontic", "teleological")


def main(cells_csv, out):
    acc, rej = {}, {}
    for r in csv.DictReader(open(cells_csv, encoding="utf-8")):
        if r["negated_meaning"] not in ("notNec", "impos"):
            continue
        k = (r["iso"], r["full_form"], r["flavor"])
        (acc if r["judgment"] == "1" else rej).setdefault(k, set()).add(r["negated_meaning"])
    pair_of = {}
    for iso, prs in PAIRS.items():
        for a, b in prs:
            for f in (a, b):
                pair_of.setdefault((iso, f), []).append(f"{iso}:{a}|{b}")
    n = 0
    with open(out, "w", encoding="utf-8") as fo:
        for iso, forms in FORMS.items():
            for form_id, full_form, expected, fnote in forms:
                for prop in PROP_ORDER:
                    sent, conf, snote = S[(iso, form_id, prop)]
                    for flavor in FLAVORS:
                        k = (iso, full_form, flavor)
                        a, r = acc.get(k, set()), rej.get(k, set())
                        if len(a) == 2:
                            gold, src = "both", "dataset"
                        elif len(a) == 1:
                            gold, src = next(iter(a)), "dataset"
                        elif len(r) == 1:
                            gold, src = ({"notNec", "impos"} - r).pop(), "dataset (other reading rejected)"
                        else:
                            gold, src = expected, "expected"
                        item = {
                            "item_id": f"{iso}-{form_id}-{prop}-{flavor[:4]}",
                            "iso": iso, "language": LANGUAGES[iso], "form_id": form_id,
                            "full_form": full_form, "prop": prop, "p": PROPS[prop],
                            "flavor": flavor, "sentence": sent, "gold": gold,
                            "gold_source": src, "expected": expected,
                            "pairs": pair_of.get((iso, form_id), []),
                            "neg_wide_baseline": "notNec",
                            "sentence_conf": conf, "note": "; ".join(x for x in (fnote, snote) if x),
                            "sentence_author": "Claude (not native-checked)",
                        }
                        fo.write(json.dumps(item, ensure_ascii=False) + "\n")
                        n += 1
    print(f"wrote {n} items to {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
