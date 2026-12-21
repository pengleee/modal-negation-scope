"""Analyze the scaled LLM test.

Usage: python3 -I analyze.py items.jsonl results/   -> results/summary.md

Per item, P(notNec) is averaged over the 8 prompts: in fc prompts the chosen
label is the meant reading; in ct prompts it is the reading ruled out, so its
probability counts for the other reading. Both option orders and both
wordings of each task enter the average, which cancels position bias.

An item is right when P(gold) > 0.5 (items with gold "both" are left out).
A pair (same language, proposition and flavor; one 'must not' form, one
'need not' form) is right when both items are right. Chance is 25% for pairs.

Baselines:
  negation-wide   always notNec ('negation over the modal')
  surface order   the reading given by the linear order of negation and modal
"""
import glob, json, math, os, sys
from collections import defaultdict

# Reading predicted by surface order (negation first -> notNec for necessity forms).
SURFACE = {
    ("spa", "no_deber"): "notNec", ("spa", "no_tener_que"): "notNec",
    ("rus", "ne_dolzhen"): "notNec", ("rus", "ne_nado"): "notNec",
    ("nld", "zou_niet_moeten"): "notNec", ("nld", "moet_niet"): "impos",
    ("nld", "hoeft_niet"): "impos",
    ("jpn", "beki_dewanai"): "impos", ("jpn", "nakutemo_ii"): "notNec",
    ("tha", "dong_mai"): "impos", ("tha", "mai_dong"): "notNec",
    ("pes", "nabayad"): "notNec", ("pes", "lazem_nist"): "impos",
    ("eng", "must_not"): "impos", ("eng", "dont_have_to"): "notNec",
}


def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0, c - h), min(1, c + h))


def fmt(k, n):
    if n == 0:
        return "–"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {100*k/n:.0f}% [{100*lo:.0f}–{100*hi:.0f}]"


def p_notnec(recs):
    """Mean P(notNec) over prompts, by task."""
    by = defaultdict(list)
    for r in recs:
        p1 = r["p_first"]
        first = r["label_meaning"][0]
        p_first_notnec = p1 if first == "notNec" else 1 - p1
        by[r["task"]].append(p_first_notnec if r["task"] == "fc" else 1 - p_first_notnec)
    allp = [x for v in by.values() for x in v]
    return {t: sum(v) / len(v) for t, v in by.items()} | {"all": sum(allp) / len(allp)}


def main(items_path, res_dir):
    items = {json.loads(l)["item_id"]: json.loads(l) for l in open(items_path, encoding="utf-8")}
    out = ["# Scaled LLM test: results", ""]
    files = sorted(f for f in glob.glob(os.path.join(res_dir, "*.jsonl")))
    for path in files:
        recs = defaultdict(list)
        model = None
        for l in open(path, encoding="utf-8"):
            r = json.loads(l)
            model = r["model"]
            recs[r["item_id"]].append(r)
        scored = {}
        for iid, rs in recs.items():
            if iid not in items:
                continue
            pn = p_notnec(rs)
            scored[iid] = pn
        out += [f"## {model}", "",
                f"{len(scored)} items. Mean P(first-listed option): "
                f"{sum(r['p_first'] for rs in recs.values() for r in rs) / sum(len(rs) for rs in recs.values()):.2f}"
                f" (0.50 = no position bias).", ""]

        def right(iid, task="all"):
            it = items[iid]
            p = scored[iid][task]
            return (p > 0.5) == (it["gold"] == "notNec")

        rows = defaultdict(lambda: [0, 0, 0, 0, 0])  # model, model_fc, model_ct, negwide, surface; n separate
        n_by = defaultdict(int)
        for iid in scored:
            it = items[iid]
            if it["gold"] == "both":
                continue
            for key in ("all", it["iso"], f"{it['iso']} {it['form_id']}", f"gold {it['gold']}",
                        f"source {it['gold_source'].split(' ')[0]}", f"conf {it['sentence_conf']}"):
                rows[key][0] += right(iid)
                rows[key][1] += right(iid, "fc")
                rows[key][2] += right(iid, "ct")
                rows[key][3] += it["gold"] == "notNec"
                rows[key][4] += SURFACE[(it["iso"], it["form_id"])] == it["gold"]
                n_by[key] += 1
        out += ["### Items", "", "| subset | model (8 prompts) | forced choice | contrastive | negation-wide | surface order |",
                "|---|---|---|---|---|---|"]
        for key in sorted(rows, key=lambda k: (k != "all", k)):
            v, n = rows[key], n_by[key]
            out.append(f"| {key} | {fmt(v[0], n)} | {fmt(v[1], n)} | {fmt(v[2], n)} | {fmt(v[3], n)} | {fmt(v[4], n)} |")
        # pairs
        pr = defaultdict(lambda: [0, 0, 0])
        pn_ = defaultdict(int)
        by_key = {(it["iso"], it["form_id"], it["prop"], it["flavor"]): iid for iid, it in items.items()}
        seen = set()
        for iid in scored:
            for pair in items[iid]["pairs"]:
                iso, ab = pair.split(":")
                a, b = ab.split("|")
                it = items[iid]
                k = (pair, it["prop"], it["flavor"])
                if k in seen:
                    continue
                seen.add(k)
                ia, ib = by_key.get((iso, a, it["prop"], it["flavor"])), by_key.get((iso, b, it["prop"], it["flavor"]))
                if ia not in scored or ib not in scored:
                    continue
                if "both" in (items[ia]["gold"], items[ib]["gold"]):
                    continue
                if items[ia]["gold"] == items[ib]["gold"]:
                    continue
                for key in ("all", iso, pair, f"all non-English" if iso != "eng" else "English"):
                    pr[key][0] += right(ia) and right(ib)
                    pr[key][1] += (SURFACE[(iso, a)] == items[ia]["gold"]) and (SURFACE[(iso, b)] == items[ib]["gold"])
                    pr[key][2] += 0  # negation-wide baseline never gets a pair right
                    pn_[key] += 1
        out += ["", "### Pairs (both members right; chance 25%, negation-wide baseline 0%)", "",
                "| subset | model | surface order |", "|---|---|---|"]
        for key in sorted(pr, key=lambda k: (k != "all", k)):
            v, n = pr[key], pn_[key]
            out.append(f"| {key} | {fmt(v[0], n)} | {fmt(v[1], n)} |")
        out += ["", "### Items with gold 'both' (P(notNec), for reference)", ""]
        for iid in sorted(scored):
            if items[iid]["gold"] == "both":
                out.append(f"- {iid}: {scored[iid]['all']:.2f}")
        out.append("")
    open(os.path.join(res_dir, "summary.md"), "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(out[:60]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
