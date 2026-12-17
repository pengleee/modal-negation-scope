# 否定与情态的辖域（modal-negation-scope）

研究问题：跨语言地看，情态词和否定谁在上面（辖域更宽）？哪些情态（必然/可能，认识/道义/目的/环境）倾向在否定之上，哪些在否定之下？

这个仓库放这项研究的工作文件：研究计划、重编码脚本、按否定形式整理的辖域表和编码说明。

## 目录

| 路径 | 内容 |
|---|---|
| `docs/research-plan.md` | 研究计划（数据盘点、文献、Lean 形式化、实验设计、风险） |
| `docs/coding-rules.md` | 辖域编码规则、推不出辖域的单元格、与标注者位置的冲突、三条初步规律的核对 |
| `scripts/recode.py` | 从原始 CSV 生成辖域表，可复现 |
| `data/neg_scope_cells.csv` | 单元格级辖域表：320 个否定语境单元格，每行一个 |
| `data/neg_scope_forms.csv` | 形式级辖域表：197 个否定形式，每行一个 |
| `data/conflict_review.csv` | 53 个辖域与标注位置冲突的单元格逐个核对，附类别和理由 |
| `scripts/conflict_review.py` | 冲突单元格的人工分类，生成上一行的表 |
| `ModalNegationScope/Scope.lean` | 辖域的 Lean 定义和定理（建立在 linglib 的 `Semantics/Modality/Claim.lean` 上） |
| `ModalNegationScope/Data.lean` | 辖域表的 Lean 版本：320 个单元格，由 `scripts/gen_lean_data.py` 生成 |
| `ModalNegationScope/Hypotheses.lean` | H1–H3 的计数命题，由内核检查 |
| `scripts/gen_lean_data.py` | 从 `data/neg_scope_cells.csv` 生成 `Data.lean` |

## 复现

原始数据在 linglib 仓库的 `Linglib/Data/ForceFlavor/raw/`（24 个 `{iso}-summary.csv`，随 linglib PR #7027 加入）。

```sh
git clone --depth 1 https://github.com/linglib-community/linglib
python3 -I scripts/recode.py linglib/Linglib/Data/ForceFlavor/raw data/
python3 -I scripts/conflict_review.py data/neg_scope_cells.csv data/
```

只用 Python 标准库。

## Lean 形式化

`ModalNegationScope` 是依赖 linglib 的 Lean 4 项目，linglib 固定在提交 `1eb2b06383a66749f112237153e8064da69a2694`（含 PR #7027），工具链 `leanprover/lean4:v4.36.0`。全部定理无 `sorry`；计数命题用 `decide +kernel` 证明，不依赖任何公理。

```sh
lake exe cache get   # 下载 mathlib 预编译文件；下载不了时 lake build 会从源码编译
lake build
python3 -I scripts/gen_lean_data.py data/neg_scope_cells.csv ModalNegationScope/Data.lean   # 改了辖域表后重新生成
```

主要内容：

- `Scope.denote_negOver_eq`：否定在情态之上等于对偶情态在否定之上（`¬□p = ◇¬p`，`¬◇p = □¬p`），直接来自 linglib 的 `compl_claim`。所以否定句的真值条件本身定不了辖域。
- `Scope.denote_ofReading`、`Scope.ofReading_unique`：情态词在肯定句里的语力加上否定句的意义，恰好定出一个辖域。这就是 `scripts/recode.py` 的编码规则。
- `Scope.ofReading_ne`：同一个否定意义在两种语力下来自相反的辖域。
- `ModalForce.compl_claim_weakNecessity`：*should* 的否定是另一个量度下的 `◇¬p`（`Claim.lean` 对弱必然没有补集引理）。
- `budebu_eq`：“不得不”＝否定在可能之上、可能在否定之上，意义是必然。
- `derived_eq_coded`：表里每个单元格的辖域都等于由 `ofReading` 推出的辖域。
- `h1_*`、`h2_*`、`h3_*`：三条规律的计数，在全部单元格和去掉 46 个冲突单元格后各算一遍。

## 数据来源与许可

`data/` 下的表由以下数据集改编（重编码，加入了推断的辖域列和标注冲突标记）：

> Uegaki, Wataru; Mucha, Anne; Engels, James; Hannon, Ella; Whibley, Fred. (2026). *Cross-linguistic Dataset of Force-Flavor Combinations in Modal Elements* [dataset]. University of Edinburgh. School of Philosophy, Psychology and Language Sciences. https://doi.org/10.7488/ds/8104

原数据集以 Creative Commons Attribution 4.0 International（CC BY 4.0，https://creativecommons.org/licenses/by/4.0/）发布，本仓库 `data/` 下的改编表沿用同一许可。原始 CSV 取自 linglib（https://github.com/linglib-community/linglib ，Apache-2.0），该仓库把数据集的 release 1.1.0 放在 `Linglib/Data/ForceFlavor/raw/`。

`scripts/` 和 `docs/` 下的内容为本项目自己的工作。
