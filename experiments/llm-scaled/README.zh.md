# 扩大的大模型辖域检验（研究计划第十二节）

[English](README.md) · 中文（以英文版为准）

问题：在“否定 + 必然”的最小对上，大模型能不能分清“必须不”（□¬p）和“不必”（¬□p）？试跑里模型和数据只在“必然在否定之上”这一组明显分歧（Qwen3-4B 7 题对 3 题），所以这次只扩这一块。

**现在的状态：题目和核对表已建好，还没核对、没跑模型。** 下一步是请母语者填 `check_sheets/` 里的表。

## 题目

- 6 种语言 + 英文对照，每种语言一对（荷兰语两对）读法相反的形式，共用同样 5 个命题（坐火车去、付现金、手写填表、亲自来、穿西装），每句放进两种语境（规定 / 目标），共 150 题（`items.jsonl`）。

| 语言 | “必须不”形式 | “不必”形式 |
| --- | --- | --- |
| 西班牙语 | no debes | no tienes que |
| 俄语 | ne dolžen | ne nado |
| 荷兰语 | zou niet moeten | moet niet、hoeft niet |
| 日语 | べきではない | なくてもいい |
| 泰语 | ต้องไม่ (dong mai) | ไม่ต้อง (mai dong) |
| 波斯语 | نباید (na-bayad) | لازم نیست (lazem nist) |
| 英文对照 | must not | don't have to |

- **例句全部由 Claude 写，还没经母语者核对**（`sentences.py`，泰语标为低把握）。
- 每题的目标读法（`gold`）：数据集里有这一格就用数据集（`dataset`）；两种读法都被接受的标 `both`，不进成对计分（波斯语 na-bayad 的目标类）；数据集没有的按标准用法预期（`expected`），等母语者确认。150 题里 65 题来自数据集。
- `items_pilot_new.jsonl`：第十节编码修正后试跑 9 种语言新增的 5 格，用试跑的提示跑。

## 任务和计分（`prompts.py`、`analyze.py`）

- 二选一（说话人指哪个意思）和对比式（哪个意思这句话不能有），各两种措辞 × 两种选项顺序，每题 8 个提示，取平均。试跑的是/否任务去掉了。
- 单题：目标读法的概率 > 0.5 算对。
- **成对一致率（主要指标）**：同一语言、同一命题、同一语境下，“必须不”和“不必”两句都对才算对。随机水平 25%，“否定总在上”基线 0%。另报表层语序基线。
- 事先写定：成对一致率明显高于 25% 且英文对照读对，才说模型分得清；模型稳定读反而母语者站在数据集一边，记为模型错误；母语者站在模型一边，回头复核数据。

## 母语者核对（`check_sheets/`）

- 每种语言一张 CSV（Excel 可直接打开），10 到 15 句，附英文说明 `INSTRUCTIONS.md`。核对者标“自然 / 不自然”，并在规定、目标两种情境下分别标两种读法能不能成立。
- `*-key.csv` 把表的行对应回题目，不用发给核对者。
- 填好后放回 `check_sheets/`，运行：

```sh
python3 -I merge_checks.py items.jsonl check_sheets/ checked.csv
```

得到 `checked.csv`（自然的句子才保留）和 `checked_disagreements.csv`（核对者读法和目标读法不同的题，要逐条看）。

## 运行（在 Tarchom 上，免费、本地）

```sh
pip install -r ../llm-pilot/requirements.txt
for m in Qwen/Qwen2.5-1.5B-Instruct Qwen/Qwen3-4B Qwen/Qwen2.5-7B-Instruct Qwen/Qwen3-8B; do
  python3 run_scaled.py --model $m --only-checked checked.csv --out results/
  python3 ../llm-pilot/run_pilot.py --items items_pilot_new.jsonl --model $m --out results/pilot_new/
done
python3 -I analyze.py items.jsonl results/      # 写 results/summary.md
```

`--dry-run` 用随机分数检查流程。7B 和 8B 半精度约要 16 GB 内存，不够就换 4 位量化版本并在结果里注明。四个模型都是 Apache 2.0，不用在 Hugging Face 上同意额外条款。
