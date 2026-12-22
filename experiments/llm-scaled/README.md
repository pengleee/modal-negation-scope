# Scaled LLM test of scope (research plan section 12)

English · [中文](README.zh.md)

Question: on minimal pairs of negation + necessity, can large language models tell 'must not' (□¬p) from 'need not' (¬□p)? In the pilot, the models disagreed clearly with the data only on necessity over negation (Qwen3-4B right on 3 of 7), so this test scales up only that part.

**Status: items and check sheets are built; nothing has been native-checked or run yet.** The next step is for native speakers to fill in the sheets in `check_sheets/`.

## Items

- 6 languages plus English controls, each with one pair (Dutch two pairs) of forms with opposite readings, all on the same 5 propositions (take the train, pay in cash, fill in the form by hand, come in person, wear a suit), each sentence in two contexts (rules / a goal): 150 items in all (`items.jsonl`).

| Language | 'must not' form | 'need not' form |
| --- | --- | --- |
| Spanish | no debes | no tienes que |
| Russian | ne dolžen | ne nado |
| Dutch | zou niet moeten | moet niet, hoeft niet |
| Japanese | べきではない | なくてもいい |
| Thai | ต้องไม่ (dong mai) | ไม่ต้อง (mai dong) |
| Persian | نباید (na-bayad) | لازم نیست (lazem nist) |
| English control | must not | don't have to |

- **All sentences were written by Claude and have not yet been checked by native speakers** (`sentences.py`; Thai is marked low confidence).
- Target reading (`gold`) of each item: from the dataset where it has the cell (`dataset`); `both` where the dataset accepts both readings, left out of pair scoring (Persian *na-bayad*, teleological); otherwise expected from standard usage (`expected`), to be confirmed by the native speaker. 65 of the 150 come from the dataset.
- `items_pilot_new.jsonl`: the 5 cells added for the pilot's 9 languages by the section 10 recode fix; they run with the pilot's prompts.

## Tasks and scoring (`prompts.py`, `analyze.py`)

- Forced choice (which meaning the speaker has in mind) and contrastive (which meaning the sentence cannot have), each in two wordings × two option orders: 8 prompts per item, averaged. The pilot's yes/no task is dropped.
- An item is right when the probability of the target reading is above 0.5.
- **Pair agreement (main measure)**: for the same language, proposition and context, a pair is right only if both the 'must not' and the 'need not' sentence are right. Chance is 25%; the negation-wide baseline gets 0%. A surface-order baseline is also reported.
- Fixed in advance: we say a model tells the forms apart only if pair agreement is clearly above 25% and the English controls are read correctly. If a model consistently reverses a form and the native speaker sides with the dataset, it counts as a model error; if the native speaker sides with the model, the dataset is rechecked.

## Native-speaker check (`check_sheets/`)

- One CSV per language (opens directly in Excel), 10 to 15 sentences, with English instructions in `INSTRUCTIONS.md`. The checker marks each sentence natural or not, and for each of the two situations (rules, goal) whether each reading is possible.
- `*-key.csv` maps sheet rows back to items and does not need to go to the checkers.
- Put the filled sheets back in `check_sheets/`, keeping a separate anonymized filename for each checker (e.g. `spa-001.csv`, `spa-002.csv`). Use the language prefix and never overwrite another checker's file. The blank templates can remain in the directory. Run:

```sh
python3 -I merge_checks.py items.jsonl check_sheets/ checked.csv
```

This writes three CSVs:

- `checked.csv`: one row per item, with the existing `keep=yes/no` interface. English controls are kept; non-English items need a positive naturalness judgment. If another checker explicitly gives a conflicting naturalness judgment, the item is marked `keep=no` pending review, not permanently rejected.
- `checked_responses.csv`: all nonblank individual responses with source filename, row, item ID, original judgments, suggested revisions and comments (one record per item/context per checker). Blank templates do not count as responses.
- `checked_disagreements.csv`: source-specific rows for naturalness conflicts, conflicting readings, incomplete reading answers, or readings that differ from gold. Review these before interpreting model results. Natural items with conflicting reading judgments remain eligible under the existing naturalness-only filter; no majority vote or automatic gold relabeling is performed.

The same inputs produce the same item-level decisions regardless of sheet traversal order. Run the regression tests with `python3 -m unittest -v test_merge_checks.py` from this directory.

## Running (locally, free)

```sh
pip install -r ../llm-pilot/requirements.txt
for m in Qwen/Qwen2.5-1.5B-Instruct Qwen/Qwen3-4B Qwen/Qwen2.5-7B-Instruct Qwen/Qwen3-8B; do
  python3 run_scaled.py --model $m --only-checked checked.csv --out results/
  python3 ../llm-pilot/run_pilot.py --items items_pilot_new.jsonl --model $m --out results/pilot_new/
done
python3 -I analyze.py items.jsonl results/      # writes results/summary.md
```

`--dry-run` checks the pipeline with random scores. The 7B and 8B models need about 16 GB of memory in half precision; if that is not enough, use a 4-bit quantized version and say so in the results. All four models are Apache 2.0 and need no extra terms accepted on Hugging Face.
