"""Merge filled check sheets into checked.csv and a disagreement table.

Usage: python3 -I merge_checks.py items.jsonl check_sheets/ checked.csv

An item is kept when its sentence is marked natural ('yes'). For each kept
item the checker's readings are compared with the gold reading; disagreements
go to checked_disagreements.csv for review (they may point to the dataset,
not the model). English control items are always kept.
"""
import csv, glob, json, os, sys

COL = {"deontic": ("rules_not_required", "rules_forbidden"),
       "teleological": ("goal_not_needed", "goal_ruled_out")}


def yes(v):
    return (v or "").strip().lower() in ("yes", "y", "ja", "sí", "si", "да", "はい", "1", "true")


def main(items_path, sheets, out):
    items = [json.loads(l) for l in open(items_path, encoding="utf-8")]
    answers = {}
    for key_path in glob.glob(os.path.join(sheets, "*-key.csv")):
        iso = os.path.basename(key_path).split("-")[0]
        key = {r["row"]: (r["form_id"], r["prop"]) for r in csv.DictReader(open(key_path, encoding="utf-8"))}
        for sheet in glob.glob(os.path.join(sheets, f"{iso}-*.csv")):
            if sheet.endswith("-key.csv"):
                continue
            for r in csv.DictReader(open(sheet, encoding="utf-8-sig")):
                if r.get("row") in key:
                    answers[(iso,) + key[r["row"]]] = r
    kept, dis = [], []
    for it in items:
        if it["iso"] == "eng":
            kept.append((it["item_id"], "yes", "control"))
            continue
        a = answers.get((it["iso"], it["form_id"], it["prop"]))
        if not a or not (a.get("natural") or "").strip():
            kept.append((it["item_id"], "no", "not checked"))
            continue
        if not yes(a["natural"]):
            kept.append((it["item_id"], "no", "marked not natural"))
            continue
        nn, im = (yes(a.get(c)) for c in COL[it["flavor"]])
        checker = "both" if nn and im else "notNec" if nn else "impos" if im else "neither"
        kept.append((it["item_id"], "yes", f"checker: {checker}"))
        if checker != it["gold"]:
            dis.append({"item_id": it["item_id"], "sentence": it["sentence"], "gold": it["gold"],
                        "gold_source": it["gold_source"], "checker": checker,
                        "comments": a.get("comments", "")})
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "keep", "why"])
        w.writerows(kept)
    dpath = os.path.splitext(out)[0] + "_disagreements.csv"
    with open(dpath, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["item_id", "sentence", "gold", "gold_source", "checker", "comments"])
        w.writeheader()
        w.writerows(dis)
    print(f"kept {sum(k == 'yes' for _, k, _ in kept)}/{len(kept)}; {len(dis)} disagreements -> {dpath}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
