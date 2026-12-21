# Licence for data and documentation

The following parts of this repository are licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/legalcode

- `data/` (tables adapted from the Uegaki et al. dataset, which is itself CC BY 4.0)
- `ModalNegationScope/Data.lean` (generated from `data/`)
- the item files and check sheets under `experiments/` (`items*.jsonl`, `check_sheets/`), which contain forms and judgments from the same dataset
- `docs/` and the README files

Everything else (scripts, the other Lean files, experiment code) is licensed under the Apache License 2.0, in `LICENSE`.

## Attribution

When you reuse the data, please cite both this repository and the original dataset:

> Uegaki, Wataru, Anne Mucha, James Engels, Ella Hannon & Fred Whibley. 2025. Cross-linguistic dataset of force-flavor combinations in modal elements. *Linguistic Variation* 25(2), 269–305. https://doi.org/10.1075/lv.23057.ueg

> Uegaki, Wataru; Mucha, Anne; Engels, James; Hannon, Ella; Whibley, Fred. (2026). *Cross-linguistic Dataset of Force-Flavor Combinations in Modal Elements* [dataset], release 1.1.0. University of Edinburgh. School of Philosophy, Psychology and Language Sciences. https://doi.org/10.7488/ds/8104

Changes made to the original data: the negative-context cells were recoded for scope, with inferred scope, annotation-conflict flags, a positive-force supplement and review categories added. See `docs/coding-rules.md`.
