"""Score the pilot items with open-weight models via next-token log-probabilities.

Usage:
  pip install torch transformers accelerate
  python3 run_pilot.py --items items.jsonl --model Qwen/Qwen2.5-1.5B-Instruct --out results/
  python3 run_pilot.py --items items.jsonl --dry-run --out results/   # no model, random scores

For each prompt the model's next-token distribution is read right after the
chat template's assistant prefix (no sampling, no generated text). The two
answer labels (A/B, 1/2 or Yes/No) are compared; each label's probability
pools the token with and without a leading space. `label_mass` is the total
probability on the two labels, a check that the model follows the format.
"""
import argparse, json, math, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prompts import build_prompts  # noqa: E402


def logsumexp(xs):
    m = max(xs)
    return m + math.log(sum(math.exp(x - m) for x in xs))


class HFScorer:
    def __init__(self, name, dtype=None, device=None):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        if device is None:
            device = "cuda" if torch.cuda.is_available() else (
                "mps" if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available() else "cpu")
        if dtype is None:
            dtype = {"cuda": torch.bfloat16, "mps": torch.float16, "cpu": torch.float32}[device]
        else:
            dtype = getattr(torch, dtype)
        self.device = device
        self.tok = AutoTokenizer.from_pretrained(name)
        import transformers
        major, minor = (int(x) for x in transformers.__version__.split(".")[:2])
        kw = "dtype" if (major, minor) >= (4, 56) else "torch_dtype"
        m = AutoModelForCausalLM.from_pretrained(name, **{kw: dtype})
        self.model = m.to(device).eval()
        self.has_chat = bool(getattr(self.tok, "chat_template", None))
        self._label_cache = {}

    def render(self, prompt):
        if self.has_chat:
            msgs = [{"role": "user", "content": prompt}]
            try:
                return self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                                    enable_thinking=False)
            except TypeError:
                return self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        return prompt + "\nAnswer:"

    def label_ids(self, label):
        if label not in self._label_cache:
            ids = set()
            for v in (label, " " + label):
                toks = self.tok.encode(v, add_special_tokens=False)
                if toks:
                    ids.add(toks[0])
            self._label_cache[label] = sorted(ids)
        return self._label_cache[label]

    def score(self, prompt, labels):
        torch = self.torch
        text = self.render(prompt)
        enc = self.tok(text, return_tensors="pt", add_special_tokens=not self.has_chat).to(self.device)
        with torch.no_grad():
            logits = self.model(**enc).logits[0, -1].float()
        logp = torch.log_softmax(logits, dim=-1)
        out = []
        for lab in labels:
            out.append(logsumexp([logp[i].item() for i in self.label_ids(lab)]))
        return out


class RandomScorer:
    def __init__(self, seed=0):
        self.rng = random.Random(seed)

    def score(self, prompt, labels):
        return [math.log(self.rng.uniform(0.05, 0.5)) for _ in labels]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default="items.jsonl")
    ap.add_argument("--model", default="Qwen/Qwen2.5-1.5B-Instruct")
    ap.add_argument("--out", default="results")
    ap.add_argument("--dtype", default=None, help="e.g. float32, bfloat16, float16")
    ap.add_argument("--device", default=None)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    items = [json.loads(l) for l in open(a.items, encoding="utf-8")]
    if a.limit:
        items = items[:a.limit]
    if a.dry_run:
        scorer, model_name = RandomScorer(a.seed), "dry-run-random"
    else:
        import torch
        torch.manual_seed(a.seed)
        scorer, model_name = HFScorer(a.model, a.dtype, a.device), a.model
    os.makedirs(a.out, exist_ok=True)
    slug = model_name.replace("/", "__")
    path = os.path.join(a.out, f"{slug}.jsonl")
    t0 = time.time()
    with open(path, "w", encoding="utf-8") as f:
        for n, it in enumerate(items, 1):
            for pid, task, frame, cond, text, labels, meaning in build_prompts(it):
                lp = scorer.score(text, labels)
                z = logsumexp(lp)
                rec = {"model": model_name, "item_id": it["item_id"], "prompt_id": pid,
                       "task": task, "frame": frame, "cond": cond,
                       "labels": list(labels), "label_meaning": list(meaning),
                       "logp": lp, "p_first": math.exp(lp[0] - z),
                       "label_mass": math.exp(z)}
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if n % 10 == 0 or n == len(items):
                print(f"{n}/{len(items)} items, {time.time() - t0:.0f}s", flush=True)
    meta = {"model": model_name, "items": len(items), "seconds": round(time.time() - t0, 1),
            "seed": a.seed, "dtype": a.dtype, "device": getattr(scorer, "device", None)}
    try:
        import torch, transformers
        meta.update(torch=torch.__version__, transformers=transformers.__version__)
    except Exception:
        pass
    json.dump(meta, open(os.path.join(a.out, f"{slug}.meta.json"), "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
