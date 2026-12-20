"""Extra analyses for the pilot report (written after the first run).

1. Surface-order baseline: read scope off the linear order of negation and the
   modal in Claude's test sentence (coded by hand below).
2. Undecided items: forced-choice P(notNec) within 0.05 of 0.5, i.e. the
   model's choice flips with option order.
3. Yes/no task against an always-yes baseline.

Usage: python3 -I analyze_extra.py items.jsonl results/summary.json
Standard library only.
"""
import json, sys

# Forms where the modal precedes negation in the test sentence; all others
# have negation first. Coded by Claude from sentences.py.
MODAL_FIRST = {
    ("ell", "mpori ... min"),
    ("jpn", "beki + negation"), ("jpn", "(ar)e + negation"), ("jpn", "hazu-(ga) + negation"),
    ("jpn", "koto-ga deki + negation"), ("jpn", "koto-ga dekiru + negation"),
    ("jpn", "nichigainai + negation"),
    ("nld", "kan/kunnen niet"), ("nld", "kun/kunnen niet"), ("nld", "mag niet"),
    ("nld", "misschien niet"), ("nld", "moet niet"), ("nld", "zai niet"),
    ("pes", "shayad ... na-"), ("pes", "emkan na-"),
    ("rus", "možet ne"), ("rus", "vozmožno net"),
    ("spa", "[Puede que no + [...]]"),
    ("tur", "[CLAUSE] gerek yok"), ("tur", "clause + gerek değil"), ("tur", "clause + lazım değil"),
    ("tur", "clause + mümkün değil"), ("tur", "şart değil"),
    ("yue", "jau honang m"),
}


def surface_pred(it):
    modal_first = (it["iso"], it["full_form"]) in MODAL_FIRST
    nec = it["base_force"] == "NEC"
    if modal_first:
        return "impos" if nec else "notNec"
    return "notNec" if nec else "impos"


def main(items_path, summary_path):
    items = [json.loads(l) for l in open(items_path, encoding="utf-8")]
    S = json.load(open(summary_path, encoding="utf-8"))
    n = len(items)
    k = sum(surface_pred(i) == i["gold_pref"] for i in items)
    print(f"surface-order baseline agrees with target: {k}/{n}")
    for sc in ("NEG>POS", "NEG>NEC", "POS>NEG", "NEC>NEG"):
        sub = [i for i in items if i["inferred_scope"] == sc and i["judgment"] == 1]
        print(f"  {sc} judgment 1: {sum(surface_pred(i) == i['gold_pref'] for i in sub)}/{len(sub)}")
    always_yes = sum(i["judgment"] == 1 for i in items)
    print(f"yes/no always-yes baseline: {always_yes}/{n}")
    for m, agg in S.items():
        print(f"\n{m}")
        dec = [i for i in items if abs(agg[i["item_id"]]["fc_p_notNec"] - 0.5) >= 0.05]
        und = n - len(dec)
        kd = sum(agg[i["item_id"]]["fc_pred"] == i["gold_pref"] for i in dec)
        print(f"  undecided (|P-0.5|<0.05): {und}; agreement on decided items: {kd}/{len(dec)}")
        ks = sum(agg[i["item_id"]]["fc_pred"] == surface_pred(i) for i in items)
        print(f"  model agrees with surface-order baseline: {ks}/{n}")
        km = sum(agg[i["item_id"]]["fc_pred"] == i["neg_wide_baseline"] for i in items)
        print(f"  model agrees with negation-wide baseline: {km}/{n}")
        # items where surface order is misleading (target != surface prediction)
        mis = [i for i in items if surface_pred(i) != i["gold_pref"]]
        kmis = sum(agg[i["item_id"]]["fc_pred"] == i["gold_pref"] for i in mis)
        print(f"  on items where surface order misleads: {kmis}/{len(mis)}")
        lo = [i for i in items if i["sentence_conf"] == "low"]
        print(f"  low-confidence sentences: {sum(agg[i['item_id']]['fc_pred'] == i['gold_pref'] for i in lo)}/{len(lo)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
