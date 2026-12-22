"""Merge filled check sheets without overwriting individual judgments.

Usage: python3 -I merge_checks.py items.jsonl check_sheets/ checked.csv

One file per checker (use a unique, anonymized filename). Keep the original
gold labels. Write an item-level keep table, a per-checker response ledger,
and a disagreement table. Conflicting naturalness judgments require review;
reading disagreements are reported, not automatically adjudicated.
"""
import csv, glob, json, os, sys
from collections import defaultdict

COL = {"deontic": ("rules_not_required", "rules_forbidden"),
       "teleological": ("goal_not_needed", "goal_ruled_out")}
ANSWER_FIELDS = ("natural", "better_version", *COL["deontic"],
                 *COL["teleological"], "comments")
YES = {"yes", "y", "ja", "sí", "si", "да", "はい", "1", "true"}
NO = {"no", "n", "nein", "нет", "いいえ", "0", "false"}


def normalized(v):
    return (v or "").strip().lower()


def yes(v):
    return normalized(v) in YES


def reading(a, flavor):
    values = [normalized(a.get(c)) for c in COL[flavor]]
    if not all(v in YES or v in NO for v in values):
        return "incomplete"
    nn, im = (v in YES for v in values)
    return "both" if nn and im else "notNec" if nn else "impos" if im else "neither"


def collect(sheets):
    answers = defaultdict(list)
    for key_path in sorted(glob.glob(os.path.join(sheets, "*-key.csv"))):
        iso = os.path.basename(key_path).split("-")[0]
        with open(key_path, encoding="utf-8-sig", newline="") as f:
            key = {r["row"]: (r["form_id"], r["prop"]) for r in csv.DictReader(f)}
        for sheet in sorted(glob.glob(os.path.join(sheets, f"{iso}-*.csv"))):
            if sheet.endswith("-key.csv"):
                continue
            with open(sheet, encoding="utf-8-sig", newline="") as f:
                seen = set()
                for r in csv.DictReader(f):
                    # Ignore the distributed blank templates and unfilled rows.
                    if not any(normalized(r.get(c)) for c in ANSWER_FIELDS):
                        continue
                    row = r.get("row")
                    if row not in key:
                        raise ValueError(f"{os.path.basename(sheet)}: unknown row {row!r}")
                    if row in seen:
                        raise ValueError(f"{os.path.basename(sheet)}: duplicate row {row!r}")
                    seen.add(row)
                    answers[(iso,) + key[row]].append({
                        "sheet": os.path.basename(sheet), "row": row,
                        **{c: r.get(c) or "" for c in ANSWER_FIELDS},
                    })
    return answers


def write_dicts(path, fields, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main(items_path, sheets, out):
    with open(items_path, encoding="utf-8") as f:
        items = [json.loads(l) for l in f]
    answers = collect(sheets)
    kept, dis, responses = [], [], []
    for it in items:
        iid = it["item_id"]
        if it["iso"] == "eng":
            kept.append((iid, "yes", "control"))
            continue
        judgments = answers.get((it["iso"], it["form_id"], it["prop"]), [])
        natural = [a for a in judgments if normalized(a["natural"])]
        positive = [a for a in natural if yes(a["natural"])]
        # Preserve the existing naturalness-only inclusion rule where the
        # evidence is consistent. Never resolve conflicting naturalness by
        # file order; leave the item pending review (keep=no).
        natural_conflict = bool(positive and len(positive) != len(natural))
        readings = {reading(a, it["flavor"]) for a in positive}
        complete = readings - {"incomplete"}
        reading_conflict = len(complete) > 1
        if not natural:
            kept.append((iid, "no", "not checked"))
        elif natural_conflict:
            kept.append((iid, "no", "review required: conflicting naturalness"))
        elif not positive:
            why = ("marked not natural" if all(normalized(a["natural"]) in NO for a in natural)
                   else "naturalness not confirmed")
            kept.append((iid, "no", why))
        else:
            kept.append((iid, "yes", "checker: " + ", ".join(sorted(readings))))

        for a in judgments:
            checker = reading(a, it["flavor"]) if yes(a["natural"]) else ""
            responses.append({"item_id": iid, "checker": checker, **a})
            reasons = []
            if natural_conflict and normalized(a["natural"]):
                reasons.append("naturalness conflict")
            if checker:
                if checker == "incomplete":
                    reasons.append("incomplete reading")
                else:
                    if reading_conflict:
                        reasons.append("reading conflict")
                    if checker != it["gold"]:
                        reasons.append("differs from gold")
            if reasons:
                dis.append({"item_id": iid, "sentence": it["sentence"], "gold": it["gold"],
                            "gold_source": it["gold_source"], "checker": checker,
                            "comments": a["comments"], "sheet": a["sheet"],
                            "natural": a["natural"], "reason": "; ".join(reasons)})
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "keep", "why"])
        w.writerows(kept)
    base = os.path.splitext(out)[0]
    dpath = base + "_disagreements.csv"
    rpath = base + "_responses.csv"
    write_dicts(dpath, ["item_id", "sentence", "gold", "gold_source", "checker",
                       "comments", "sheet", "natural", "reason"], dis)
    write_dicts(rpath, ["item_id", "checker", "sheet", "row", *ANSWER_FIELDS], responses)
    print(f"kept {sum(k == 'yes' for _, k, _ in kept)}/{len(kept)}; "
          f"{len(dis)} review rows -> {dpath}; {len(responses)} responses -> {rpath}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
