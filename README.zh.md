# 否定与情态的辖域（modal-negation-scope）

[English](README.md) · 中文（第二工作语言；以英文版为准）

> **状态：进行中。** 这里的内容都没有经过同行评审。`experiments/` 里的例句全部由 AI 模型（Claude）写成，还没经母语者核对，泰语例句把握最低。正极性语力补充里有 24 个中置信度、5 个低置信度的值。原数据集每种语言只调查了一位发音人。大模型试跑只用了两个小模型，结果是初步的；扩大规模的测试还没跑。
>
> **西班牙语、俄语、荷兰语、日语、泰语或波斯语的母语者：** 欢迎帮忙核对 10 到 15 个短句，见 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）。

研究问题：跨语言地看，情态词和否定谁在上面（辖域更宽）？哪些情态（必然/可能，认识/道义/目的/环境）倾向在否定之上，哪些在否定之下？

这个仓库放这项研究的工作文件：研究计划、重编码脚本、按否定形式整理的辖域表和编码说明。

## 目录

| 路径 | 内容 |
|---|---|
| `docs/research-plan.zh.md` | 研究计划（数据盘点、文献、Lean 形式化、实验设计、风险） |
| `docs/coding-rules.zh.md` | 辖域编码规则、推不出辖域的单元格、与标注者位置的冲突、三条初步规律的核对 |
| `scripts/recode.py` | 从原始 CSV 生成辖域表，可复现 |
| `data/neg_scope_cells.csv` | 单元格级辖域表：320 个否定语境单元格，每行一个 |
| `data/neg_scope_forms.csv` | 形式级辖域表：197 个否定形式，每行一个 |
| `data/positive_force_supplement.csv` | 给推不出辖域的单元格补的肯定语力：每个情态词一行，写明语力、置信度、来源和查过哪里 |
| `data/neg_scope_cells_supplemented.csv` | 单元格级辖域表加补充列（原有各列不变） |
| `data/conflict_review_supplemented.csv` | 补充后的冲突核对 |
| `scripts/supplement.py` | 套用补充表并自检，生成上两行的表 |
| `scripts/hypotheses.py` | 在原始编码和三档补充下分别计算 H1–H3 |
| `data/conflict_review.csv` | 辖域与标注位置冲突的单元格逐个核对（判断 0 的也列出），附类别和理由 |
| `scripts/conflict_review.py` | 冲突单元格的人工分类，生成上一行的表 |
| `ModalNegationScope/Scope.lean` | 辖域的 Lean 定义和定理（建立在 linglib 的 `Semantics/Modality/Claim.lean` 上） |
| `ModalNegationScope/Data.lean` | 辖域表的 Lean 版本：320 个单元格，由 `scripts/gen_lean_data.py` 生成 |
| `ModalNegationScope/Hypotheses.lean` | H1–H3 的计数命题，由内核检查 |
| `ModalNegationScope/Polarity.lean` | 正极性必然情态和可变语力：两种分析的定义、它们对冲突核对 D 类（否定在前、情态在上）各例的推导，以及与数据的逐格核对 |
| `scripts/gen_lean_data.py` | 从 `data/neg_scope_cells_supplemented.csv` 生成 `Data.lean`（补充放在单独字段） |
| `experiments/llm-pilot/` | 大模型辖域判断试跑：题目、提示、脚本和结果（见该目录 README） |
| `experiments/llm-scaled/` | 扩大的大模型检验：“否定 + 必然”最小对、母语者核对表和成对计分（还没跑模型） |

## 复现

原始数据在 linglib 仓库的 `Linglib/Data/ForceFlavor/raw/`（24 个 `{iso}-summary.csv`，随 linglib PR #7027 加入）。

```sh
git clone --depth 1 https://github.com/linglib-community/linglib
python3 -I scripts/recode.py linglib/Linglib/Data/ForceFlavor/raw data/
python3 -I scripts/conflict_review.py data/neg_scope_cells.csv data/
python3 -I scripts/supplement.py linglib/Linglib/Data/ForceFlavor/raw data/neg_scope_cells.csv data/positive_force_supplement.csv data/
python3 -I scripts/conflict_review.py data/neg_scope_cells_supplemented.csv data/ scope_supplemented
python3 -I scripts/hypotheses.py data/neg_scope_cells_supplemented.csv
```

只用 Python 标准库。

## Lean 形式化

`ModalNegationScope` 是依赖 linglib 的 Lean 4 项目，linglib 固定在提交 `1eb2b06383a66749f112237153e8064da69a2694`（含 PR #7027），工具链 `leanprover/lean4:v4.36.0`。全部定理无 `sorry`，不用 `native_decide`；H1–H3 的计数命题用 `decide +kernel` 证明，不依赖任何公理；`Polarity.lean` 里涉及形式字符串比较的数据命题依赖 Lean 的三条标准公理（`propext`、`Classical.choice`、`Quot.sound`）。

```sh
lake exe cache get   # 下载 mathlib 预编译文件；下载不了时 lake build 会从源码编译
lake build
python3 -I scripts/gen_lean_data.py data/neg_scope_cells_supplemented.csv ModalNegationScope/Data.lean   # 改了辖域表后重新生成
```

主要内容：

- `Scope.denote_negOver_eq`：否定在情态之上等于对偶情态在否定之上（`¬□p = ◇¬p`，`¬◇p = □¬p`），直接来自 linglib 的 `compl_claim`。所以否定句的真值条件本身定不了辖域。
- `Scope.denote_ofReading`、`Scope.ofReading_unique`：情态词在肯定句里的语力加上否定句的意义，恰好定出一个辖域。这就是 `scripts/recode.py` 的编码规则。
- `Scope.ofReading_ne`：同一个否定意义在两种语力下来自相反的辖域。
- `ModalForce.compl_claim_weakNecessity`：*should* 的否定是另一个量度下的 `◇¬p`（`Claim.lean` 对弱必然没有补集引理）。
- `budebu_eq`：“不得不”＝否定在可能之上、可能在否定之上，意义是必然。
- `derived_eq_coded`：表里每个单元格的辖域都等于由 `ofReading` 推出的辖域。
- `h1_*`、`h2_*`、`h3_*`：三条规律的计数，在全部单元格和去掉 50 个冲突单元格后各算一遍。
- `derived_supp_eq`、`supp_counts`：补充后的辖域与 Python 一致；86 个推不出的单元格里补上高 48、中 24、低 5，未补 9。
- `supp_high`、`supp_med`、`supp_all`（及 `_clean`）：在三档补充下重算 H1–H3。

`Polarity.lean`（正极性与可变语力）：

- `ModalPolarity`（中性、正极性、负极性）和 `ScopeTheory`（中性情态只取表层辖域，或两种辖域都可取）。
- `ppi_universal`：正极性必然情态带否定，不论否定在哪，意义都是 `□¬p`（must not）。
- `only_ppi_inverts`：在表层辖域理论下，跟在否定后面的情态要取到否定之上，当且仅当它是正极性的。
- `ppi_eq_varForce`：语力 `q` 的情态在否定之上，等于对偶语力的情态在否定之下。所以正极性分析和可变语力分析给每个否定句的命题相同，单看被解释的那一格分不出两者。
- `varForce_surface_both`：可变语力情态在表层辖域下有两种否定意义；正极性情态（固定语力）只有一种（`ppi_reading_unique`）。
- `dCells_*`：冲突核对 D 类 13 个单元格（9 个形式，7 个必然、6 个可能单元格）都是表层辖域推不出的，正极性和可变语力都能推出。其中 7 格所在的“形式×语义类别”两种意义都被接受（`dCells_ambiguous`），是辖域歧义而不是倒置；另外 6 格才是真正需要解释的倒置。
- `entries` 与 `entries_fit_free`、`entries_fit_surface`：给 9 个 D 类形式各写一个词项假设（语力、每个语义类别的极性），逐格核对它们覆盖的 30 个判断。自由辖域下 9 个都吻合；表层辖域下 5 个吻合，波斯语 *na-bayad*、印地语 *nahi … sakta*、希腊语 *den prepi*、俄语 *ne možet* 不吻合（它们在同一语义类别里两种意义都被接受）。
- `rus_varForce_overgenerates`：俄语 *ne dolžen* 目的类“不必”被判为不可接受，可变语力（表层辖域）预测可接受，正极性分析预测不可接受。
- `ambiguousPairs_spec`、`ambiguous_refutes_surface`、`ambiguous_surface_varForce`：数据里有 9 个“形式×语义类别”两种否定意义都被接受（希腊语 *prepi* 两个形式、印地语、波斯语 *na-bayad*、俄语 *ne možet*）；在表层辖域理论下，固定语力的词项推不出这种歧义，必须两种语力都有。
- `ellPrepi_varForce`、`hinSakta_varForce`：希腊语 *den prepi* 的认识类在肯定句里两种语力都有（4 格中 2 格），可变语力在表层辖域下推出它的 4 个单元格；印地语 *sakta* 用可变语力也能拟合，但数据里它在肯定句中从没有必然语力的判断。

## 数据来源与许可

`data/` 下的表由 Cross-linguistic Dataset of Force-Flavor Combinations in Modal Elements（release 1.1.0）改编（重编码，加入了推断的辖域列和标注冲突标记）。引用时请同时引用：

> Uegaki, Wataru, Anne Mucha, James Engels, Ella Hannon & Fred Whibley. 2025. Cross-linguistic dataset of force-flavor combinations in modal elements. *Linguistic Variation* 25(2), 269–305. https://doi.org/10.1075/lv.23057.ueg

> Uegaki, Wataru; Mucha, Anne; Engels, James; Hannon, Ella; Whibley, Fred. (2026). *Cross-linguistic Dataset of Force-Flavor Combinations in Modal Elements* [dataset]. University of Edinburgh. School of Philosophy, Psychology and Language Sciences. https://doi.org/10.7488/ds/8104

原数据集以 Creative Commons Attribution 4.0 International（CC BY 4.0）发布。原始 CSV 取自 linglib（https://github.com/linglib-community/linglib ，Apache-2.0），该仓库把数据集的 release 1.1.0 放在 `Linglib/Data/ForceFlavor/raw/`。

本仓库用两种许可：

- **CC BY 4.0**（[LICENSE-DATA.md](LICENSE-DATA.md)）：`data/`、`ModalNegationScope/Data.lean`（由 `data/` 生成）、`experiments/` 下的题目文件和核对表（含数据集里的形式和判断）、`docs/` 和各 README。
- **Apache License 2.0**（[LICENSE](LICENSE)）：其余内容，包括 `scripts/`、其他 Lean 文件和实验代码。

## 语言

本仓库以英文为主，中文为第二工作语言。每份中文文档都有英文版，以英文版为准；中文版保存为 `*.zh.md`。研究计划先在中文的 Claude 文档里写，每次导出到 `docs/research-plan.zh.md`，再同步更新英文的 `docs/research-plan.md`。
