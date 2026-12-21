"""Score the scaled items with open-weight models via next-token log-probabilities.

Usage (on a machine with torch and transformers, e.g. a MacBook with an Apple GPU):
  python3 run_scaled.py --model Qwen/Qwen3-4B --out results/
  python3 run_scaled.py --dry-run --out results/      # random scores, checks the pipeline

The scorer is the pilot's (../llm-pilot/run_pilot.py): no sampling, no
generated text; each answer label's probability pools the token with and
without a leading space. The five cells added by the section 10 recode run
with the pilot's own prompts:
  python3 ../llm-pilot/run_pilot.py --items items_pilot_new.jsonl --model ... --out results/pilot_new/
"""
import argparse, json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "llm-pilot"))
from run_pilot import HFScorer, RandomScorer, logsumexp  # noqa: E402
import importlib.util  # noqa: E402
# run_pilot already imported the pilot's prompts.py as "prompts"; load ours under another name.
_spec = importlib.util.spec_from_file_location("scaled_prompts", os.path.join(HERE, "prompts.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
build_prompts = _mod.build_prompts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default=os.path.join(HERE, "items.jsonl"))
    ap.add_argument("--model", default="Qwen/Qwen3-4B")
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    ap.add_argument("--dtype", default=None)
    ap.add_argument("--device", default=None)
    ap.add_argument("--only-checked", default=None,
                    help="CSV of native-checked item ids to keep (column item_id, keep=yes)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    items = [json.loads(l) for l in open(a.items, encoding="utf-8")]
    if a.only_checked:
        import csv
        keep = {r["item_id"] for r in csv.DictReader(open(a.only_checked, encoding="utf-8-sig"))
                if r.get("keep", "").strip().lower() == "yes"}
        items = [it for it in items if it["item_id"] in keep]
    if a.dry_run:
        scorer, name = RandomScorer(a.seed), "dry-run-random"
    else:
        import torch
        torch.manual_seed(a.seed)
        scorer, name = HFScorer(a.model, a.dtype, a.device), a.model
    os.makedirs(a.out, exist_ok=True)
    slug = name.replace("/", "__")
    path = os.path.join(a.out, f"{slug}.jsonl")
    t0 = time.time()
    with open(path, "w", encoding="utf-8") as f:
        for n, it in enumerate(items, 1):
            for pid, task, frame, cond, text, labels, meaning in build_prompts(it):
                lp = scorer.score(text, labels)
                z = logsumexp(lp)
                f.write(json.dumps({"model": name, "item_id": it["item_id"], "prompt_id": pid,
                                    "task": task, "frame": frame, "cond": cond,
                                    "labels": list(labels), "label_meaning": list(meaning),
                                    "logp": lp, "p_first": math.exp(lp[0] - z),
                                    "label_mass": math.exp(z)}, ensure_ascii=False) + "\n")
            if n % 25 == 0 or n == len(items):
                print(f"{n}/{len(items)} items, {time.time() - t0:.0f}s", flush=True)
    meta = {"model": name, "items": len(items), "seconds": round(time.time() - t0, 1),
            "seed": a.seed, "dtype": a.dtype, "device": getattr(scorer, "device", None)}
    json.dump(meta, open(os.path.join(a.out, f"{slug}.meta.json"), "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
