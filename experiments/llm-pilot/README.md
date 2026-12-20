# 大模型辖域判断试跑（LLM pilot）

问题：给大模型一个否定情态句和一个固定了情态类型的语境，它把句子读成“非必然”（¬□，否定在上）还是“不可能”（¬◇ = □¬），和 Uegaki 等 (2026) 数据集推出的辖域一致吗？这是研究计划第四节“LLM 检验 1/2”的小规模试跑。

## 题目

- 来源：`data/neg_scope_cells.csv` 中能推出辖域的单元格，限于 9 种语言（希腊、希伯来、日、荷兰、波斯、俄、西班牙、土耳其、粤语），共 91 个单元格（判断 1 的 83 个，判断 0 的 8 个）。另外 5 个没收：3 个数据集没给形式，1 个是弱必然读法，1 个（俄语 ne mozno）不是标准俄语。
- **例句全部由 Claude 写，没经母语者核对。** 数据集在 linglib 里只保留例句编号，没有原句。`sentences.py` 里每句标了把握（high 80 句 / low 11 句）和备注。
- 非认识类（道义、环境、目的）每个形式共用一句“你坐火车去”，类型由英文语境固定；认识类用“Ana 现在在家”。
- `items.jsonl` 由 `build_items.py` 生成，每行一个单元格，含目标读法和基线预测。

## 两个任务（`prompts.py`）

1. **二选一（偏好）。** 语境 + 句子 + 两个英文释义（非必然 / 不可能），读模型下一个词在 A/B（或 1/2）上的概率。两种措辞 × 两种选项顺序，取平均，抵消位置偏好。目标：判断 1 的单元格是被接受的读法；判断 0 的是另一个读法。
2. **是/否（可得性，即 Uegaki 的格式）。** 对每个读法单独问“这句话能是这个意思吗”，读 Yes/No 的概率。两种措辞取平均。

只读下一个词的对数概率，不生成文本，没有随机性。英文框架加目标语句子：框架和释义是英文，句子是原语言。

## 基线

“否定总在情态之上”：必然类形式预测非必然，可能类形式预测不可能。因为辖域本来就是由“肯定语力 + 否定意义”推出的，这个基线在 NEG>X 单元格上必然 100% 对，在 X>NEG 单元格上必然全错。所以真正有信息量的是 **POS>NEG 和 NEC>NEG** 两组（判断 1 共 18 个），看模型能不能认出“情态在否定之上”的形式。

## 运行

```sh
pip install -r requirements.txt
python3 build_items.py ../../data/neg_scope_cells.csv items.jsonl   # 已生成，可跳过
python3 run_pilot.py --model Qwen/Qwen2.5-1.5B-Instruct --out results/
python3 run_pilot.py --model Qwen/Qwen3-4B --out results/
python3 analyze.py items.jsonl results/        # 写 results/summary.md
```

`--dry-run` 用随机分数检查流程（不需要模型）。每个模型 91 题 × 8 个提示 = 728 次前向计算，CPU 上 1.5B 模型约几分钟。模型从 Hugging Face 下载。

## 结果

见 `results/summary.md` 和研究计划第九节。
