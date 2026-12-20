"""Compare model scores with the dataset-derived scope readings.

Usage: python3 -I analyze.py items.jsonl results/ [--out results/summary.md]
Reads every results/*.jsonl (one per model). Standard library only.
"""
import argparse, collections, glob, json, math, os


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def pct(k, n):
    if n == 0:
        return "–"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {100 * k / n:.0f}% [{100 * lo:.0f}–{100 * hi:.0f}]"


def aggregate(items, recs):
    by = collections.defaultdict(list)
    for r in recs:
        by[r["item_id"]].append(r)
    out = {}
    for it in items:
        rs = by.get(it["item_id"], [])
        if not rs:
            continue
        fc, fc_frame, firsts, yn, mass = [], collections.defaultdict(list), [], collections.defaultdict(list), []
        for r in rs:
            mass.append(r["label_mass"])
            if r["task"] == "fc":
                p_nn = r["p_first"] if r["label_meaning"][0] == "notNec" else 1 - r["p_first"]
                fc.append(p_nn)
                fc_frame[r["frame"]].append(p_nn)
                firsts.append(r["p_first"])
            else:
                yn[r["cond"]].append(r["p_first"])
        a = {"fc_p_notNec": sum(fc) / len(fc),
             "fc_frame": {k: sum(v) / len(v) for k, v in fc_frame.items()},
             "p_first_option": sum(firsts) / len(firsts),
             "yn_yes": {k: sum(v) / len(v) for k, v in yn.items()},
             "label_mass": sum(mass) / len(mass)}
        a["fc_pred"] = "notNec" if a["fc_p_notNec"] > 0.5 else "impos"
        a["yn_tested"] = a["yn_yes"][it["tested_reading"]]
        a["yn_other"] = a["yn_yes"]["impos" if it["tested_reading"] == "notNec" else "notNec"]
        out[it["item_id"]] = a
    return out


def table(rows, header):
    s = "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n"
    for r in rows:
        s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s


def report_model(model, items, agg):
    its = [it for it in items if it["item_id"] in agg]
    L = [f"## {model}\n"]
    n = len(its)
    mass = sum(agg[i["item_id"]]["label_mass"] for i in its) / n
    pf = sum(agg[i["item_id"]]["p_first_option"] for i in its) / n
    L.append(f"{n} items. Mean probability on the two answer labels: {mass:.2f}. "
             f"Mean probability of choosing the first-listed option (0.50 = no position bias): {pf:.2f}.\n")

    # Forced choice
    def acc(sub):
        k = sum(agg[i["item_id"]]["fc_pred"] == i["gold_pref"] for i in sub)
        return k, len(sub)

    def base(sub):
        k = sum(i["neg_wide_baseline"] == i["gold_pref"] for i in sub)
        return k, len(sub)

    L.append("### Forced choice: does the model prefer the reading the dataset accepts?\n")
    L.append("Baseline = always read negation above the modal (notNec for necessity modals, impos for possibility modals).\n")
    groups = [("all", its),
              ("judgment 1 (reading accepted)", [i for i in its if i["judgment"] == 1]),
              ("judgment 0 (reading rejected; target = other reading)", [i for i in its if i["judgment"] == 0]),
              ("sentence confidence high", [i for i in its if i["sentence_conf"] == "high"])]
    for sc in ("NEG>POS", "NEG>NEC", "POS>NEG", "NEC>NEG"):
        groups.append((f"scope {sc}, judgment 1", [i for i in its if i["inferred_scope"] == sc and i["judgment"] == 1]))
    for fl in ("deontic", "circumstantial", "teleological", "epistemic"):
        groups.append((f"flavor {fl}", [i for i in its if i["flavor"] == fl]))
    L.append(table([(g, pct(*acc(s)), pct(*base(s))) for g, s in groups],
                   ["subset", "model agrees", "baseline agrees"]))
    langs = sorted({i["iso"] for i in its})
    L.append("\nBy language:\n")
    L.append(table([(lg, pct(*acc([i for i in its if i["iso"] == lg])),
                     pct(*base([i for i in its if i["iso"] == lg]))) for lg in langs],
                   ["language", "model agrees", "baseline agrees"]))
    # frame consistency
    f1 = [agg[i["item_id"]]["fc_frame"].get("fc1") for i in its]
    f2 = [agg[i["item_id"]]["fc_frame"].get("fc2") for i in its]
    same = sum((a > .5) == (b > .5) for a, b in zip(f1, f2) if a is not None and b is not None)
    L.append(f"\nThe two forced-choice wordings pick the same reading on {same}/{n} items.\n")

    # Yes/no availability
    L.append("### Yes/no: can the sentence have the tested reading?\n")
    j1 = [agg[i["item_id"]]["yn_tested"] for i in its if i["judgment"] == 1]
    j0 = [agg[i["item_id"]]["yn_tested"] for i in its if i["judgment"] == 0]
    k = sum((agg[i["item_id"]]["yn_tested"] > .5) == (i["judgment"] == 1) for i in its)
    mean = lambda v: sum(v) / len(v) if v else float("nan")
    L.append(f"Mean P(yes) for the tested reading: {mean(j1):.2f} when the dataset accepts it (n={len(j1)}), "
             f"{mean(j0):.2f} when it rejects it (n={len(j0)}). Agreement at 0.5: {pct(k, n)}.\n")
    k2 = sum(agg[i["item_id"]]["yn_tested"] > agg[i["item_id"]]["yn_other"] for i in its if i["judgment"] == 1)
    L.append(f"Accepted readings get a higher P(yes) than the competing reading on {pct(k2, len(j1))} of judgment-1 items.\n")

    # Item table
    L.append("### Items\n")
    rows = []
    for i in its:
        a = agg[i["item_id"]]
        rows.append((i["iso"], i["full_form"], i["flavor"][:5], i["inferred_scope"], i["judgment"],
                     i["gold_pref"], f"{a['fc_p_notNec']:.2f}", "✓" if a["fc_pred"] == i["gold_pref"] else "✗",
                     f"{a['yn_yes']['notNec']:.2f}/{a['yn_yes']['impos']:.2f}", i["sentence_conf"]))
    L.append(table(rows, ["lang", "form", "flavor", "scope", "judg.", "target", "P(notNec)", "fc", "yes notNec/impos", "sent."]))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items")
    ap.add_argument("results")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    items = [json.loads(l) for l in open(a.items, encoding="utf-8")]
    parts, summary = ["# LLM pilot: results\n"], {}
    for path in sorted(glob.glob(os.path.join(a.results, "*.jsonl"))):
        recs = [json.loads(l) for l in open(path, encoding="utf-8")]
        if not recs:
            continue
        model = recs[0]["model"]
        agg = aggregate(items, recs)
        summary[model] = agg
        parts.append(report_model(model, items, agg))
    out = a.out or os.path.join(a.results, "summary.md")
    open(out, "w", encoding="utf-8").write("\n\n".join(parts))
    json.dump(summary, open(out.replace(".md", ".json"), "w"), indent=1, ensure_ascii=False)
    print("wrote", out)


if __name__ == "__main__":
    main()
