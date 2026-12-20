# 否定与情态的辖域：研究计划

Dec 17, 2026 · @Peng Li

## 结论与第一步

这个方向可以做，但起点和预想的不一样：普通话在 #7027 的数据里没有任何否定判断，而辖域信息藏在两列没进 Lean 的原始字段里。

- **数据**：23 种语言、157 个情态词有否定判断，共 320 个单元格。用“肯定语力 + 否定意义”能推出其中约 180 个的辖域。
- **初步观察**：可能情态多在否定之下，在否定之上的多是认知类；弱必然词更常在否定之上。方向上都和 Iatridou & Zeijlstra 2013、Hacquard 2010 一致，但样本小、每种语言一位发音人。
- **形式化起点**：¬□p 与 ◇¬p 等价，linglib 已有这条定理（`compl_claim`），可以在它上面先写辖域定义和“不得不”= □ 这样的小定理。
- **第一步**：把 320 个否定单元格重编码成形式级辖域表。它只用现有数据，做完就能判断上面的观察是否站得住。

## 一、#7027 否定语境数据盘点

否定语境里有判断的单元格只有 320 个（16%），分布在 23 种语言、157 个情态词上；普通话一个否定单元格都没有。以下数字是我用仓库里 release 1.1.0 的原始表（`Linglib/Data/ForceFlavor/raw/*-summary.csv`）重新统计的，as of 2026-12-17 的 main 分支。

**规模**

| 语境 | 单元格 | 可以（1） | 不行（0） | 未测（?） |
| --- | --- | --- | --- | --- |
| 肯定 | 2954 | 545 | 70 | 2339 |
| 否定 | 2008 | 291 | 29 | 1688 |

- 否定语境里 force 的含义变了：strong 记的是“不必然”（¬□），weak 记的是“不可能”（¬◇）。weak necessity 在否定下只有 1 个单元格。
- 拒绝判断极少（29 个），所以数据基本只告诉你“某形式能表达什么”，很难支持“不能表达”。
- bouletic 在否定下只有 1 个单元格（越南语 *phải*），这一列等于空的。

**库里丢掉的两列**：原始表有 `full_form`（实际说出的否定形式，如 *ne možet* / *možet ne*）和 `syntactically_negated`（high / low / yes / no / below）。`Data.ForceFlavor.Judgments` 只保留了可以/不行，这两列没有进 Lean。而辖域信息恰恰在这两列里。

**high/low 标注不统一**：同样是“否定词在情态词前”，俄语 *ne možet* 标 high，粤语 *m hoji* 却标 low；荷兰语 *mag niet* 意思是“不许”（¬◇），也标 low。所以这一列不能直接用，要按统一标准重编码。

**从语义推出的辖域**：把一个词在肯定语境里的语力（必然或可能）和它在否定语境里的意思（不必然或不可能）合起来，就能推出否定在情态之上还是之下，不依赖那列 high/low。下表排除了词汇化否定（如巴斯克语 *ezin*、希伯来语 *asur*、俄语 *nel’zya*、土耳其语 *-ama-*）。

| 推出的辖域 | 单元格 | 情态词 | 典型例子 |
| --- | --- | --- | --- |
| 否定 > 可能（¬◇） | 69 | 34 | 俄 *ne možet*，匈 *nem lehet*，粤 *m hoji* |
| 否定 > 必然（¬□） | 63 | 34 | 俄 *ne nužno*，荷 *hoeft niet*，土 *gerek yok* |
| 可能 > 否定（◇¬） | 29 | 21 | 俄 *možet ne*，荷 *misschien niet*，波斯 *shayad … na-* |
| 必然 > 否定（□¬） | 19 | 15 | 西 *no deber*，日 *beki + 否定*，他加禄 *NEG dapat* |
| 词汇化否定 | 20 | 12 | *ezin*，*asur*，*tilos*，*nel’zya* |
| 肯定语力未知或混合 | 91 | 约 50 | 无法推出 |

**几条值得追的模式**（都是观察，样本小，每种语言只有一位发音人）：

- 可能在否定之上（◇¬）的 29 个单元格里，17 个是认知情态；可能在否定之下（¬◇）的 69 个里，只有 13 个是认知情态。这和“认知情态位置高”的说法方向一致。
- 只有强必然读法的情态词，在否定下 19 个只给“不必然”，2 个只给“不可能”；肯定语境里也能表弱必然（should 类）的，10 个给“不必然”，7 个给“不可能”。弱必然词更常在否定之上，和 Iatridou & Zeijlstra 把 should/must 类当正极性项的预测方向一致。
- 同一个词条下常有两种辖域，靠不同的 `full_form` 区分（俄语 *možet*、匈牙利语 *lehet*、西班牙语 *poder*、他加禄语 *pwede*、波斯语 *bayad*）。辖域要在“形式”层面编码，不能在“词条”层面编码。

**汉语**：普通话 17 个情态词全部只有肯定语境数据，*不必、不能、不可以* 都不在数据里；*不得不*（budebu）只作为一个肯定词条出现，记为强必然、环境情态。粤语有 11 个否定单元格，例如 *唔一定*（m jatding，不必然）、*唔可以*（m hoji，不可能）、*冇可能*（mou honang，不可能）、*有可能唔*（jau honang m，不必然）。汉字是我按罗马字转写回去的，未经数据核对。粤语 *應該唔*（jinggoi m）被标成“不必然”，和直觉上的“应该不”（□¬）不合，需要回到原始例句核实。

**能支持的**：哪些“情态 + 否定”组合被用来表达 ¬□ 或 ¬◇，按语言、语力、类型分布；“存在某语言……”这类存在性断言；粗略的倾向。

**不能支持的**：一个形式是否有歧义；某种辖域“不可能”（拒绝太少）；语言内部变异和频率；普通话的任何否定结论。

## 二、文献梳理与核实情况

核心理论只有一条主线：必然情态在否定之上还是之下，取决于它是不是正极性项（PPI）；可能情态普遍在否定之下；认知情态位置更高。下表里“已核实”指我打开了出版方或机构页面，核对了作者、年份、题目和出处。

| 文献 | 主要主张 | 和本项目的关系 | 核实 |
| --- | --- | --- | --- |
| [Iatridou & Zeijlstra 2013](https://dspace.mit.edu/handle/1721.1/83897)，*Linguistic Inquiry* 44(4): 529–568 | must/should 在否定之上，是 PPI；have to/need to 在否定之下；情态词都生成在 I⁰ 之下，除非违反 PPI 要求就重构 | 主假设：数据里“必然 > 否定”的词应集中在 should/must 类 | 已核实 |
| [Homer 2015](https://semprag.org/index.php/sp/article/view/sp.8.4)，*Semantics & Pragmatics* 8(4) | must/should/supposed to 是 PPI；should 同时是否定提升（neg-raising）谓词 | 区分“PPI 宽域”和“否定提升”两种来源，实验要能把它们分开 | 已核实 |
| [Homer 2021](https://doi.org/10.1093/jos/ffaa006)，*Journal of Semantics* | 极性项的“域”与环境 | linglib 已有 `Semantics/Polarity/Environment.lean` 实现，可直接复用 | 已在 linglib 书目里 |
| [Staniszewski 2021](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/968)，*Sinn und Bedeutung* 25: 805–822 | should/supposed to 是变语力：肯定下全称，否定下存在 | PPI 分析的竞争理论，给同一批数据不同预测 | 已核实 |
| [Zeijlstra 2017](https://doaj.org/article/43f965eb13d746dc82c5668e106be3fd)，“Universal Quantifier PPIs”，*Glossa* | 全称量词可以是 PPI，靠隐性穷尽算子 | 把 PPI 情态和全称量化 PPI 统一，连到你的量化辖域工作 | 题目、刊物、年份已核实；作者页面未显示 |
| [de Haan 1997](https://www.routledge.com/products/9780815328926)，*The Interaction of Modality and Negation: A Typological Study* | 跨语言看否定位置和情态替代（suppletion） | 类型学基线，提供“否定放置”与“替代”两种策略的分类 | 已核实（书目） |
| [Sparvoli 2015](https://doi.org/10.1515/caslar-2015-0010)，*Chinese as a Second Language Research* 4(2): 163–193 | 汉语否定情态的替代（suppletion）与否定放置两种策略，按必然/可能和规范来源区分 | 汉语部分的直接起点 | 已核实（只读到摘要） |
| [Lin & Tang 1995](https://www1.ihp.sinica.edu.tw/en/Publications/Bulletin/114/Article/521)，《史语所集刊》66.1: 53–105 | 汉语情态是动词，分提升类和控制类 | 汉语情态的句法定位 | 已核实 |
| [Hsu 2024](https://cambridge.org/core/services/aop-cambridge-core/content/view/A1BC6B5DB0388CAF4F4A35FCD7C1F6C0/S0022226723000142a.pdf/modal-raising-and-focus-marking-in-chinese.pdf)，*Journal of Linguistics* 60: 635–666 | 认知“应该”可在“不”之上，道义“应该”在“不”之下 | 汉语认知/道义与否定位置的现成对立 | 已核实 |
| [Xie 2016](https://kb.osu.edu/items/586090d4-bb21-53b1-9a4f-df576ad92224)，*Buckeye East Asian Linguistics* 2: 69–93 | 认知“要”不和否定发生辖域关系，因为“可能不”与之竞争 | 汉语里的阻断与竞争，可写成 Lean 定理 | 已核实 |
| [Hacquard 2010](https://doi.org/10.1007/s11050-010-9056-4)，*Natural Language Semantics* | 情态相对于事件；认知情态高、根情态低 | 解释“认知可能多在否定之上”，#7011 已经实现了这部分 | 已在 linglib 书目里 |
| [Uegaki et al. 2025](https://doi.org/10.1075/lv.23057.ueg)，*Linguistic Variation* | 跨语言语力–类型数据集 | 数据来源；论文本身没用否定数据 | 已在 linglib 书目里 |
| [Imel & Steinert-Threlkeld 2022](https://nathimel.github.io/publication/3_modals-effcomm-salt)，SALT 32 | 情态普遍性优化简单性/信息性权衡 | 计算延伸：否定形式是否也有效率解释 | 已核实（页码未列出） |
| [Holliday, Mandelkern & Zhang 2024](https://aclanthology.org/2024.emnlp-main.222)，EMNLP: 3800–3821 | 29 个 LLM 在条件句和认知情态推理上都犯基本错误 | LLM 检验的方法参照；页面没显示是否测了否定情态 | 已核实 |

**没能核实的**：Cinque 1999 的功能层级、Butler 2003、Cormack & Smith 2002 都是常被引用的情态–否定句法文献，我这次没有打开原始页面，写进论文前要逐一查证。我也没找到专门做“情态 + 否定辖域”的心理语言学实验，这一块可能确实薄，也可能是我搜得不够；值得用 Google Scholar 再查一次。

**linglib 书目缺口**：Iatridou & Zeijlstra 2013 和 Homer 2015 目前不在 `references.bib` 里，写 Lean 时要先补。

## 三、linglib 里要写的定义与定理

关键的形式化要点是：¬□p 和 ◇¬p 真值条件相同（`QuantificationalForce.compl_claim` 已经证明），所以只看“不必然/不可能”这个意义标签推不出辖域，必须同时知道情态词本身的语力。下面的定义都围绕这一点，分四层。

**A. 数据层（先做）**

1. `Data.ForceFlavor.NegatedForm`：一个否定形式 = `form`（即 `full_form`）+ 否定位置 + 判断。生成脚本 `scripts/gen_force_flavor.py` 现在丢掉 `full_form` 和 `syntactically_negated`，要改成保留。因为 high/low 标注不统一，位置另用一份手工重编码文件，取值 `above`、`below`、`lexical`（如 *ezin*）、`unclear`。
2. `Scope`：`negOver`（否定 > 情态）或 `modalOver`（情态 > 否定）。
3. `Scope.ofReading : QuantificationalForce → NegReading → Scope`，由词的肯定语力和否定意义推出辖域（必然 + 不必然 → `negOver`，可能 + 不必然 → `modalOver`，等等）。
4. `ModalItem.negMeaning`：`Dataset.lean` 里的 `ModalItem.ofExpression` 目前只读肯定判断，加一个读否定判断的对应函数。

**B. 语义层**

1. `Scope.denote`：给定必然性滤子 `N`、命题 `p`、语力 `q` 和辖域，得到真值集合。定理 `denote_negOver_eq`：`denote .negOver q p = denote .modalOver q.dual pᶜ`，直接由 `compl_claim` 得到。它把“真值相同、结构不同”写成定理，也说明数据只能通过语力推辖域。
2. 弱必然的补集引理：`Claim.lean` 的 `ModalForce.claim` 对 `weakNecessity` 还没有补集定理，要补 `compl_claim_weakNecessity`（¬should p = 在 `N'` 下“可能非 p”）。
3. 两个竞争分析，各写成定义：PPI 宽域（Iatridou & Zeijlstra；Homer）与变语力（Staniszewski：肯定下全称，否定下存在）。后者可以用 `ForceFlavor.lean` 里已有的 `Polarity` 对 `QuantificationalForce` 的作用 `Polarity.negative • q = q.dual` 来写。定理：两者对“should not”给出同样的真值条件。这条定理的意义是告诉你，光靠真值判断分不开两种分析，实验必须用别的诊断（见第四节）。
4. 小定理 `budebu`：“不得不”= 否定 + 可能 + 否定，¬◇¬p = □p，两次用 `compl_claim` 得到。可以作为 `Languages/Mandarin/Modals.lean` 里第一条和否定有关的定理。

**C. 极性敏感**

1. `ModalPolarity`：`ppi`、`npi`、`neutral`，作为情态词的属性，不写进数据层。
2. 许可条件复用 `Semantics/Polarity/Environment.lean`（按 Homer 2021 写的“域”与 `PolarityItem.Path.Licenses`）：PPI 情态在反许可环境里必须移出否定的辖域。
3. 定理（Iatridou & Zeijlstra 的推导）：所有情态生成在否定之下；若它是 PPI 且留在下面会被反许可，就得到 `modalOver`；否则重构，得到 `negOver`。

**D. 可从数据检验的假设（写成计数定理，仿照 `Studies/KuhnRamdani2026.lean` 用 `decide +kernel`）**

- H1：可能情态与显性否定组合时，`negOver` 多于 `modalOver`（第一节是 69 对 29）。
- H2：`modalOver` 的可能情态里，认知类所占比例高于 `negOver` 里的比例（17/29 对 13/69）。
- H3：`modalOver` 的必然情态多为肯定语境里也表弱必然的词。数据里有反例，所以写成计数和反例清单，不写成全称定理。
- 每条假设同时列出反例清单（如希腊语 *mpori … min*、俄语 *možet ne* 的根情态读法），把“观察”和“理论预测”分开。

**和现有模块的接口**

| 现有模块 | 用来做什么 |
| --- | --- |
| `Semantics/Modality/Claim.lean` | `compl_claim` 是 B1、B4 的直接依据；要补弱必然的补集引理 |
| `Semantics/Modality/ForceFlavor.lean` | `Polarity` 对语力的作用，用于变语力分析 |
| `Semantics/Modality/Dataset.lean` | `ModalItem.ofExpression` 加否定版本 |
| `Semantics/Polarity/Environment.lean`、`Item.lean` | PPI/NPI 许可 |
| `Semantics/Modality/Actuality.lean`（#7011）、`Data/Examples/Hacquard2010` | 事件相对的情态；可以借来说明认知情态为何位置高。#7011 本身证明的是实现蕴涵，不涉及否定，这个连接要自己补 |
| `Studies/KuhnRamdani2026.lean` | 计数定理的写法模板 |

## 四、检验设计：人类判断实验与 LLM 检验

人类实验先补普通话这块空白，再用一个专门的实验区分“PPI 宽域”和“否定提升”；LLM 检验用续写的对数概率，不用模型的自我报告。

**人类实验 1：普通话否定情态的意义判断（补测）**

- 目的：给普通话补上数据集里完全缺失的否定单元格，格式和 Uegaki et al. 一致，可以回馈给数据集。
- 形式：*不必、不用、一定不、不一定、不能、不可以、不应该、应该不、可能不、不可能*，共 10 个。
- 设计：10 形式 × 4 类型（认知、道义、目的、环境）× 2 目标意义（¬□ 与 □¬，或 ¬◇ 与 ◇¬）。每个语境先把类型和意义固定，再问“这句话在这里说得通吗”（7 级量表）。
- 关键操作：用让两种辖域真值不同的语境。例如“规定允许但不要求你去”的语境里，“不必去”应为真，“必须不去”应为假。
- 规模：拉丁方分组，每组约 40 人，每个单元格 2 个词项。分析用有序混合效应模型，被试和词项作随机效应。

**人类实验 2：区分 PPI 宽域与否定提升（以“应该”为例）**

- 依据 Homer 2015：否定提升依赖“排中”推论（要么应该做，要么应该不做），PPI 宽域不依赖。
- 设计：对“不应该 p”，比较两种语境。一种满足排中（说话人知道规定对 p 有明确态度）；一种破坏排中（说话人明说规定对 p 没态度）。
- 预测：若“不应该”是否定提升，破坏排中时 □¬ 读法应变弱，¬□ 读法上升；若是 PPI 宽域，两种语境下都稳定地读 □¬。
- 同一设计可以用英文 should 做对照。具体语境写法要回到 Homer 的原文再细化，这里只是方向。

**LLM 检验 1：续写概率探测辖域偏好**

- 对每个“情态 + 否定”句接两种续写：与 ¬□ 相容的（“不必去，去也可以”）和只与 □¬ 相容的（“不必去，去了反而违规”）。比较开源模型（如 Qwen、Llama 系列）给两个续写的对数概率。
- 语料：普通话用实验 1 的材料；其他语言用数据集的 `full_form` 造句，只选有明确判断的单元格。
- 指标：模型偏好和数据集推出的辖域的一致率，按语言、语力、类型分开报告。再和实验 1 的人类结果对比。
- 可复现：固定模型版本、提示模板、随机种子，公开全部对数概率。

**LLM 检验 2：模型作“模拟发音人”的校准度**

- 让模型按 Uegaki et al. 的格式判断已有明确判断的否定单元格，留出一部分做测试，看准确率和校准度。
- 只把模型对 81% 未测单元格的预测当作“该优先补测哪些单元格”的线索，不当作数据。这一点要在论文里明确，避免把模型输出当成语言事实。

## 五、风险与下一步

最划算的第一步是把 320 个否定单元格重编码成一张“形式级”辖域表，因为后面所有定理、计数和实验都建立在它上面，而且只需要现有数据。

**风险**

| 风险 | 影响 | 应对 |
| --- | --- | --- |
| 每种语言只有一位发音人 | 任何单个单元格都可能是个人偏好 | 只做跨语言计数，不对单一语言下结论；普通话靠实验 1 补多人数据 |
| 否定数据稀疏，拒绝判断只有 29 个 | 几乎不能论证“某种辖域不存在” | 假设写成倾向和反例清单，不写成全称定理 |
| high/low 标注不统一 | 直接用会得出错误计数 | 用“肯定语力 + 否定意义”推辖域，再人工核对 `full_form` |
| 91 个单元格的肯定语力未知或混合 | 这部分推不出辖域 | 单独列出，必要时回原始例句核对 |
| 原始例句不在仓库里 | 表里只有例句编号（如 cmn-modal-evid1），无法复核疑点，如粤语“應該唔” | 从数据集发布页（DOI 10.7488/ds/8104）下载完整版本；我没打开过发布页，不确定是否附带例句 |
| ¬□ 与 ◇¬ 真值相同 | 真值判断实验分不出 PPI 宽域与变语力 | 实验 2 用排中操纵；Lean 里先证明两种分析等价，把这一点写明 |
| LLM 结果受翻译和提示影响 | 一致率可能反映的是提示而非语言知识 | 用对数概率而非生成；多模板取平均；只作补充证据 |

**下一步顺序**

1. 重编码否定单元格：每行一个 `full_form`，记录肯定语力、否定意义、推出的辖域、否定位置（人工核对），并标出疑点。这一步只读数据，不碰 Lean。
2. 在 Lean 里写 B1（`Scope.denote` 与等价定理）和 B4（“不得不” = □）。这两条都只依赖已有的 `compl_claim`，适合作为第一个小 PR 的内容。
3. 用第 1 步的表写 H1–H3 的计数定理和反例清单。
4. 设计普通话实验 1 的材料并做小规模预实验，同时跑 LLM 检验 1 作为对照。
5. 视结果决定是否做实验 2（应该与否定提升）。

第 1 步做完，你就能知道 H1–H3 是否站得住，再决定要不要投入实验。

## 六、否定单元格重编码结果

320 个否定单元格（判断 1 的 291 个、判断 0 的 29 个）已重编码。能推出辖域的有 192 个，词汇否定 26 个，推不出的 102 个。完整表格、脚本和说明都在私有仓库 modal-negation-scope 里（`data/neg_scope_cells.csv` 每个单元格一行，`data/neg_scope_forms.csv` 每个否定形式一行，共 197 个形式）。

**编码规则。** 否定后的 strong 记“非必然”（¬□），weak 记“不可能”（¬◇）。情态词的基本力度取它在肯定语境同一 flavor 下被接受的力度，没有就取所有 flavor 的。必然 + 非必然 → NEG>NEC，必然 + 不可能 → NEC>NEG，可能 + 不可能 → NEG>POS，可能 + 非必然 → POS>NEG。标注者写“否定不是独立的词”的记词汇否定，不拆辖域。

| 推断辖域 | 判断 1 | 判断 0 | 语言数 | 形式数 |
| --- | --- | --- | --- | --- |
| NEG>POS | 66 | 3 | 18 | 41 |
| NEG>NEC | 64 | 8 | 18 | 43 |
| POS>NEG | 29 | 1 | 17 | 23 |
| NEC>NEG | 17 | 4 | 12 | 16 |
| 词汇否定 | 20 | 6 | 9 | 12 |
| 推不出 | 95 | 7 | — | — |

**推不出辖域的 102 个。** 85 个是表达式只在否定语境测过，肯定语境没数据（马普切语、韩语、荷兰语、波斯语各 8 个）；17 个是肯定语境里必然和可能都能表达的变力度情态（希腊语 mpori、prepi 各 5 个）。前者可以补问肯定语境，后者要逐句判。

**与标注者位置冲突的单元格。** 第一版标出 53 个，逐个核对后改为 46 个，见第七节。

**三条初步规律。**

- **H1 可能情态多在否定之下：成立。** NEG>POS 66 个对 POS>NEG 29 个；13 种语言前者多，3 种持平，3 种相反。
- **H2 在否定之上的多是认识情态：成立，对必然也成立。** POS>NEG 中认识 17/29（14 种语言），NEG>POS 中只有 13/66；NEC>NEG 中认识 7/17，NEG>NEC 中 8/64。
- **H3 允许弱必然的情态更易在否定之上：方向一致，证据偏弱。** NEC>NEG 的 16 个形式里 10 个能表弱必然，NEG>NEC 的 43 个里只有 17 个。道义必然多在否定之下（24 对 7），目的必然几乎全在否定之下（22 对 1），所以“必然情态是正极性词”在这份数据里不是普遍规律。

**另外。** 印地语 nahi ... sakte hai、高棉语 mən treuh、波斯语 na-bayad 三个形式在不同 flavor 下辖域相反，辖域要按形式而不是按词项编码。每种语言只有一位发音人，以上只能看方向。

**下一步。** 先人工核对 53 个冲突单元格，再给 85 个缺肯定数据的表达式定基本力度；之后才动 Lean 里的辖域定理。

## 七、53 个冲突单元格的核对

逐个看了形式、注释和标注值。没有一个冲突说明推断的辖域错了：原数据的 `syntactically_negated` 记的是表层位置，而且各语言标法不同，不能当语义辖域用。明细在仓库的 `data/conflict_review.csv`。

| 类别 | 单元格 | 语言 | 例子 |
| --- | --- | --- | --- |
| A 编码规则错：判断为 0 的单元格不该拿来比 | 7 | 荷、波斯、俄、土 | 俄语 vozmožno net（判断 0） |
| B 按线性或形态顺序标 high/low | 21 | 日、土、荷、韩、波斯 | 土耳其语 lazım değil（“不必”，değil 在后，标 low）；日语 negation + temo ii（“可以不”，否定在前，标 high） |
| C 整个语言标反 | 10 | 粤 | m hoji（“不能”）标 low，jau honang m（“可能不”）标 high |
| D 表层在上、语义在下 | 10 | 俄、西、他加禄、高棉、波斯、印地 | ne dolžen、no deber、hindi dapat、mən treuh、na-bayad 都读作“不应该/不准”；nahi ... sakta 读作“可能不” |
| E 真有歧义 | 2 | 荷 | moet niet：注释说 moet 重读时否定才在上 |
| F 标注者自己拿不准 | 3 | 阿坎 | ɛnsɛsɛ：注释说看不出否定的辖域 |

**规则改动。** 冲突只对判断为 1 的单元格计算，53 个变成 46 个。推断的辖域一个都没变，所以 H1–H3 的全量数字不变。

**去掉 46 个冲突单元格后再核对：** 结论方向不变，H2 更强。

| 规律 | 全部单元格 | 去掉冲突后 |
| --- | --- | --- |
| H1：NEG>POS 对 POS>NEG | 66 对 29 | 49 对 19 |
| H1：语言数（多于、持平、少于） | 13、3、3 | 11、3、1 |
| H2：POS>NEG 中认识情态 | 17/29 | 14/19 |
| H2：NEG>NEC 中认识情态 | 8/64 | 3/50 |
| H3：NEC>NEG 形式中能表弱必然 | 10/16 | 7/11 |
| H3：NEG>NEC 形式中能表弱必然 | 17/43 | 14/35 |
| 道义必然 NEG>NEC 对 NEC>NEG | 24 对 7 | 21 对 3 |

**新线索。** D 类的 5 个必然情态都是否定在前、读作“不应该/不准”，正是 Iatridou & Zeijlstra (2013) 说的正极性必然情态。它们值得单独列一张表，作为 Lean 里 PPI 定理的第一批例子。

**还没处理的。** D、E、F 三类共 15 个仍值得回到原始证据或问发音人；102 个推不出辖域的单元格还没动。

## 八、Lean 形式化（第一批）

仓库 modal-negation-scope 里的 Lean 项目依赖 linglib，固定在提交 1eb2b06（含 #7027），工具链 v4.36.0。`lake build` 通过，没有 `sorry`。计数命题用 `decide +kernel` 证明，不依赖任何公理；语义定理只用 Lean 的三条标准公理。

**写了的定义。**

- `Scope`（否定在上 / 情态在上）和 `Scope.denote`：建立在 linglib `Claim.lean` 的 `QuantificationalForce.claim` 上。
- `NegMeaning`（非必然 / 不可能）：数据集里否定语境的 strong / weak 读法。
- `Scope.ofReading q m`：肯定语力 `q` 加否定意义 `m` 定出的辖域，即重编码脚本的规则。
- `Data.lean`：320 个否定单元格的 Lean 数据，由脚本从 CSV 生成。
- `Cell.Is`、`count`、`formCount`、`langsMore`、`clean`（去掉 46 个冲突单元格）。

**证了的定理。**

- `denote_negOver_eq`：`¬□p = ◇¬p`、`¬◇p = □¬p`，直接用 `compl_claim`。所以单看否定句的意义定不了辖域。
- `denote_ofReading` 和 `ofReading_unique`：语力加意义恰好定出一个辖域（唯一性在两个世界、全通达的模型里见证）。
- `ofReading_ne`：同一个否定意义在必然和可能两种语力下来自相反的辖域。
- `compl_claim_weakNecessity`：弱必然（should）的否定等于另一量度下的 `◇¬p`，补上 `Claim.lean` 没有的这条。
- `budebu_eq`：“不得不”＝ `¬◇¬p` ＝ `□p`。
- `derived_eq_coded`：表里每个单元格的辖域都等于 `ofReading` 推出的辖域。
- `h1_*`、`h2_*`、`h3_*`：第六节的全部计数，在全部单元格和去冲突后各一遍，与 Python 结果一致。

**还没做的。**

- 正极性必然情态（PPI）和可变语力的分析：已在第二批完成，见第九节。
- 计划第三节 C 部分的极性许可（否定极性项）还没形式化。
- linglib 的 `ModalItem` 还没有否定意义字段；按约定没改 linglib，只在本仓库里定义。
- 102 个推不出辖域的单元格仍是 undetermined，Lean 里原样保留。

**环境说明。** mathlib 的预编译缓存所在网站被工作环境的网络挡住，依赖（约 1450 个文件）是从源码编译的，结果相同，只是慢。

## 九、Lean 形式化（第二批）：正极性与可变语力

D 类 10 个单元格（否定在前、语义上情态在上）两种分析都能推出，而且对这一格给出的命题完全相同；能把两者分开的是同一形式的其他判断，俄语 *ne dolžen* 目前支持正极性。新文件 `ModalNegationScope/Polarity.lean`，提交 1eb4cab，`lake build` 通过，没有 `sorry` 和 `native_decide`。

**定义。**

- `ModalPolarity`：中性、正极性（不能在同句否定的辖域里，如英语 *must*）、负极性（只能在否定之下，如 *need*）。
- `ScopeTheory`：中性情态只取表层辖域（surface），或两种辖域都可取（free）。
- `Licenses t surf π s`：在理论 t 下，表层辖域为 surf、极性为 π 的情态能否读成辖域 s；`VarLicenses` 是语力可在一组里选的版本（可变语力）。
- `Entry`：给一个否定形式写的词项假设，包括语力（一个或两个）、表层辖域、每个语义类别的极性；`Entry.Fits` 逐格核对它覆盖的全部判断（判 1 的要推得出，判 0 的要推不出）。

**证了的定理。**

- `ppi_universal`：正极性必然情态带否定，不论否定在哪，意义都是 □¬p。
- `only_ppi_inverts`：表层辖域理论下，跟在否定后面的情态读到否定之上，当且仅当它是正极性的。
- `ppi_eq_varForce`：语力 q 的情态在否定之上 = 对偶语力的情态在否定之下，所以两种分析对每个否定句给出同一命题。
- `varForce_surface_both`、`ppi_reading_unique`：可变语力在表层辖域下有两种否定意义，固定语力的正极性情态只有一种。
- `dCells_spec`、`dCells_forces`、`dCells_not_surface`、`dCells_ppi`、`dCells_varForce`：D 类 10 格（5 格必然、5 格可能）都是表层辖域推不出的，正极性和可变语力都能推出。
- `entries_fit_free`、`entries_fit_surface`：7 个 D 类形式的词项覆盖 21 个判断。自由辖域下 7 个都吻合；表层辖域下 5 个吻合，*na-bayad* 和 *nahi … sakta* 不吻合。
- `rus_varForce_overgenerates`：*ne dolžen* 目的类“不必”判为 0，可变语力预测可接受，正极性预测不可接受。
- `ambiguousPairs_spec`、`ambiguous_refutes_surface`、`ambiguous_surface_varForce`：9 个“形式×语义类别”两种否定意义都被接受；表层辖域理论下，这种歧义只有两种语力都有才推得出。
- `ellPrepi_varForce`：希腊语 *den prepi* 在肯定句里本来就有两种语力，可变语力在表层辖域下推出它的 4 格；固定语力版本要靠自由辖域。`hinSakta_varForce`：印地语 *sakta* 也能用可变语力拟合，但它在肯定句里没有必然语力的判断。

**7 个形式的词项假设。** 极性是从判断里读出来的，不是独立证据；只有一个判断的形式，中性加自由辖域同样吻合。

| 形式 | 语力 | 极性（按语义类别） | 判断数 | 表层辖域下吻合 |
| --- | --- | --- | --- | --- |
| 俄语 *ne dolžen* | 必然 | 环境、目的：正极性 | 2 | 是 |
| 西语 *no deber* | 必然 | 道义：正极性 | 1 | 是 |
| 他加禄语 *hindi dapat* | 必然 | 道义：正极性 | 1 | 是 |
| 高棉语 *mən treuh* | 必然 | 道义：正极性；环境：中性 | 2 | 是 |
| 波斯语 *ne-…-tavan* | 可能 | 认识：正极性；环境、目的：中性 | 3 | 是 |
| 波斯语 *na-bayad* | 必然 | 道义：正极性；目的：中性；环境：负极性 | 4 | 否 |
| 印地语 *nahi … sakta* | 可能 | 四类都中性 | 8 | 否 |

**没覆盖的及原因。**

- 俄语 *ne dolžen* 认识类“必须不”判为 0：正极性和中性都预测可接受，词项没有声称这一类。
- 印地语 *nahi … sakta* 在 D 类里，但它四类都两种意义都被接受，是辖域歧义（或可变语力），不是正极性。
- 可变语力的肯定句证据只在认识类查过：*dolžen*、*deber* 的认识类可能语力都判为 0，D 类单元格所在的语义类别里没有测过。这条证据还没写进 Lean。
- 极性许可（第三节 C）和 linglib `ModalItem` 的否定字段仍未做；数据命题依赖三条标准公理（propext、Classical.choice、Quot.sound），来自字符串比较。

参考：Iatridou & Zeijlstra 2013，*Linguistic Inquiry* 44(4)；Homer 2015，*Semantics and Pragmatics* 8(4)。
