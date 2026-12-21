# The scope of negation and modals: research plan

English · [中文](research-plan.zh.md) (the working copy of this plan is a Claude Doc in Chinese; this English version is translated from it and is the reference in the repository)

Dec 17, 2026 · Peng Li

## Conclusion and first step

The direction is feasible, but the starting point differs from what was expected: Mandarin has no negative judgments at all in the #7027 data, and the scope information sits in two raw columns that never made it into Lean.

- **Data**: 23 languages and 157 modals have negative judgments, 320 cells in all. Positive force plus negated meaning derives the scope of about 180 of them.
- **First observations**: possibility modals are mostly under negation, and those above it are mostly epistemic; weak-necessity modals are above negation more often. Both point the same way as Iatridou & Zeijlstra 2013 and Hacquard 2010, but the sample is small and each language has one consultant.
- **Starting point for the formalization**: ¬□p and ◇¬p are equivalent, and linglib already has this theorem (`compl_claim`); scope definitions and small theorems such as *bu de bu* = □ can be built on it first.
- **First step**: recode the 320 negative cells into a form-level scope table. It uses only existing data, and once done it shows whether the observations above hold.

## 1. Inventory of the negative-context data in #7027

Only 320 cells in negative contexts have judgments (16%), spread over 23 languages and 157 modals; Mandarin has not a single negative cell. The figures below are my own recount from the raw tables of release 1.1.0 in the repository (`Linglib/Data/ForceFlavor/raw/*-summary.csv`), main branch as of 2026-12-17.

**Size**

| Context | Cells | Acceptable (1) | Not (0) | Untested (?) |
| --- | --- | --- | --- | --- |
| Positive | 2954 | 545 | 70 | 2339 |
| Negative | 2008 | 291 | 29 | 1688 |

- Under negation, force changes meaning: strong records non-necessity (¬□) and weak records impossibility (¬◇). Weak necessity under negation has only 1 cell.
- Rejections are very rare (29), so the data mostly say what a form can express and hardly support claims about what it cannot.
- Bouletic has only 1 cell under negation (Vietnamese *phải*), so that column is effectively empty.

**Two columns dropped by the library**: the raw tables have `full_form` (the negated form actually used, e.g. *ne možet* / *možet ne*) and `syntactically_negated` (high / low / yes / no / below). `Data.ForceFlavor.Judgments` keeps only acceptable/not, and these two columns are not in Lean. Yet the scope information is exactly in these two columns.

**Inconsistent high/low annotation**: with negation before the modal in both, Russian *ne možet* is marked high but Cantonese *m hoji* is marked low; Dutch *mag niet* 'not allowed' (¬◇) is also marked low. So the column cannot be used directly and has to be recoded on one standard.

**Scope derived from meaning**: combining a modal's force in positive contexts (necessity or possibility) with its meaning in negative contexts (non-necessity or impossibility) tells whether negation is above or below the modal, without relying on the high/low column. The table excludes lexicalized negation (e.g. Basque *ezin*, Hebrew *asur*, Russian *nel’zya*, Turkish *-ama-*).

| Derived scope | Cells | Modals | Typical examples |
| --- | --- | --- | --- |
| Negation > possibility (¬◇) | 69 | 34 | Russian *ne možet*, Hungarian *nem lehet*, Cantonese *m hoji* |
| Negation > necessity (¬□) | 63 | 34 | Russian *ne nužno*, Dutch *hoeft niet*, Turkish *gerek yok* |
| Possibility > negation (◇¬) | 29 | 21 | Russian *možet ne*, Dutch *misschien niet*, Persian *shayad … na-* |
| Necessity > negation (□¬) | 19 | 15 | Spanish *no deber*, Japanese *beki* + negation, Tagalog *NEG dapat* |
| Lexicalized negation | 20 | 12 | *ezin*, *asur*, *tilos*, *nel’zya* |
| Positive force unknown or mixed | 91 | about 50 | cannot be derived |

**Patterns worth pursuing** (all observations; small sample, one consultant per language):

- Of the 29 cells with possibility above negation (◇¬), 17 are epistemic; of the 69 with possibility below negation (¬◇), only 13 are. This points the same way as the claim that epistemic modals sit high.
- Modals with only a strong-necessity reading give only non-necessity under negation in 19 cells and only impossibility in 2; those that can also express weak necessity in positive contexts (the *should* type) give non-necessity in 10 and impossibility in 7. Weak-necessity modals are above negation more often, in the direction Iatridou & Zeijlstra predict by treating *should*/*must* as positive polarity items.
- One entry often has both scopes, told apart by different `full_form`s (Russian *možet*, Hungarian *lehet*, Spanish *poder*, Tagalog *pwede*, Persian *bayad*). Scope has to be coded at the level of the form, not the entry.

**Chinese**: all 17 Mandarin modals have only positive data; *bùbì*, *bùnéng*, *bù kěyǐ* are not in the data; *bùdébù* (budebu) appears only as a positive entry, coded as strong necessity, circumstantial. Cantonese has 11 negative cells, e.g. 唔一定 (*m jatding*, non-necessity), 唔可以 (*m hoji*, impossibility), 冇可能 (*mou honang*, impossibility), 有可能唔 (*jau honang m*, non-necessity). I converted the romanizations back to characters myself; the characters are not checked against the data. Cantonese 應該唔 (*jinggoi m*) is coded as non-necessity, which does not match the intuitive 'should not' (□¬) and needs checking against the original example.

**What the data can support**: which modal + negation combinations are used to express ¬□ or ¬◇, by language, force and flavor; existential claims of the form "some language …"; rough tendencies.

**What they cannot support**: whether a form is ambiguous; that some scope is impossible (too few rejections); variation and frequency within a language; any conclusion about negation in Mandarin.

## 2. Literature and verification

The core theory has one main line: whether a necessity modal is above or below negation depends on whether it is a positive polarity item (PPI); possibility modals are generally below negation; epistemic modals sit higher. In the table, "verified" means I opened the publisher's or institution's page and checked author, year, title and venue.

| Work | Main claim | Relation to this project | Verified |
| --- | --- | --- | --- |
| [Iatridou & Zeijlstra 2013](https://dspace.mit.edu/handle/1721.1/83897), *Linguistic Inquiry* 44(4): 529–568 | *must*/*should* are above negation and are PPIs; *have to*/*need to* are below negation; modals are generated below I⁰ and reconstruct unless that violates a PPI requirement | Main hypothesis: modals with necessity > negation in the data should cluster in the *should*/*must* type | Verified |
| [Homer 2015](https://semprag.org/index.php/sp/article/view/sp.8.4), *Semantics & Pragmatics* 8(4) | *must*/*should*/*supposed to* are PPIs; *should* is also a neg-raising predicate | Separates two sources, PPI wide scope and neg-raising; the experiment has to tell them apart | Verified |
| [Homer 2021](https://doi.org/10.1093/jos/ffaa006), *Journal of Semantics* | Domains and environments of polarity items | linglib already implements it in `Semantics/Polarity/Environment.lean`, reusable as is | In linglib's bibliography |
| [Staniszewski 2021](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/968), *Sinn und Bedeutung* 25: 805–822 | *should*/*supposed to* have variable force: universal in positive sentences, existential under negation | Competitor to the PPI analysis, with different predictions for the same data | Verified |
| [Zeijlstra 2017](https://doaj.org/article/43f965eb13d746dc82c5668e106be3fd), "Universal Quantifier PPIs", *Glossa* | Universal quantifiers can be PPIs, via a covert exhaustifier | Unifies PPI modals with universal-quantifier PPIs, linking to the quantifier-scope work | Title, journal and year verified; author page not shown |
| [de Haan 1997](https://www.routledge.com/products/9780815328926), *The Interaction of Modality and Negation: A Typological Study* | Cross-linguistic placement of negation and modal suppletion | Typological baseline; classifies the two strategies, negation placement and suppletion | Verified (bibliographic) |
| [Sparvoli 2015](https://doi.org/10.1515/caslar-2015-0010), *Chinese as a Second Language Research* 4(2): 163–193 | Two strategies for negated modals in Chinese, suppletion and negation placement, by necessity/possibility and source of norm | Direct starting point for the Chinese part | Verified (abstract only) |
| [Lin & Tang 1995](https://www1.ihp.sinica.edu.tw/en/Publications/Bulletin/114/Article/521), *Bulletin of the Institute of History and Philology* 66.1: 53–105 | Chinese modals are verbs, of raising and control types | Syntactic placement of Chinese modals | Verified |
| [Hsu 2024](https://cambridge.org/core/services/aop-cambridge-core/content/view/A1BC6B5DB0388CAF4F4A35FCD7C1F6C0/S0022226723000142a.pdf/modal-raising-and-focus-marking-in-chinese.pdf), *Journal of Linguistics* 60: 635–666 | Epistemic *yīnggāi* can be above *bù*, deontic *yīnggāi* is below it | A ready-made epistemic/deontic contrast in position relative to negation in Chinese | Verified |
| [Xie 2016](https://kb.osu.edu/items/586090d4-bb21-53b1-9a4f-df576ad92224), *Buckeye East Asian Linguistics* 2: 69–93 | Epistemic *yào* does not enter scope relations with negation, because *kěnéng bù* competes with it | Blocking and competition in Chinese, expressible as a Lean theorem | Verified |
| [Hacquard 2010](https://doi.org/10.1007/s11050-010-9056-4), *Natural Language Semantics* | Modals are relative to events; epistemic modals high, root modals low | Explains why epistemic possibility is mostly above negation; #7011 already implements this part | In linglib's bibliography |
| [Uegaki et al. 2025](https://doi.org/10.1075/lv.23057.ueg), *Linguistic Variation* | Cross-linguistic force–flavor dataset | The data source; the paper itself does not use the negative data | In linglib's bibliography |
| [Imel & Steinert-Threlkeld 2022](https://nathimel.github.io/publication/3_modals-effcomm-salt), SALT 32 | Modal universals optimize the simplicity/informativeness trade-off | Computational extension: do negated forms have an efficiency explanation too | Verified (pages not listed) |
| [Holliday, Mandelkern & Zhang 2024](https://aclanthology.org/2024.emnlp-main.222), EMNLP: 3800–3821 | 29 LLMs make basic errors in reasoning with conditionals and epistemic modals | Methodological reference for the LLM tests; the page does not show whether negated modals were tested | Verified |

**Not verified**: Cinque's 1999 functional hierarchy, Butler 2003 and Cormack & Smith 2002 are often cited works on the syntax of modals and negation; I did not open their original pages this time, and each must be checked before going into a paper. I also found no psycholinguistic experiment specifically on modal–negation scope; this area may really be thin, or my search may not have been thorough; worth another search on Google Scholar.

**Gaps in linglib's bibliography**: Iatridou & Zeijlstra 2013 and Homer 2015 are not in `references.bib` yet and need adding before writing the Lean.

## 3. Definitions and theorems to write in linglib

The key point for the formalization: ¬□p and ◇¬p have the same truth conditions (already proved as `QuantificationalForce.compl_claim`), so the meaning label "non-necessity/impossibility" alone does not determine scope; the modal's own force must be known too. The definitions below all turn on this, in four layers.

**A. Data layer (first)**

1. `Data.ForceFlavor.NegatedForm`: a negated form = `form` (i.e. `full_form`) + position of negation + judgment. The generation script `scripts/gen_force_flavor.py` currently drops `full_form` and `syntactically_negated` and has to keep them. Because the high/low annotation is inconsistent, position comes from a separate hand-recoded file, with values `above`, `below`, `lexical` (e.g. *ezin*) and `unclear`.
2. `Scope`: `negOver` (negation > modal) or `modalOver` (modal > negation).
3. `Scope.ofReading : QuantificationalForce → NegReading → Scope`, deriving scope from the modal's positive force and negated meaning (necessity + non-necessity → `negOver`, possibility + non-necessity → `modalOver`, and so on).
4. `ModalItem.negMeaning`: `ModalItem.ofExpression` in `Dataset.lean` reads only positive judgments; add a counterpart that reads negative ones.

**B. Semantic layer**

1. `Scope.denote`: given a necessity filter `N`, a proposition `p`, a force `q` and a scope, the set of worlds where it holds. Theorem `denote_negOver_eq`: `denote .negOver q p = denote .modalOver q.dual pᶜ`, directly from `compl_claim`. It states "same truth conditions, different structure" as a theorem, and shows that the data can give scope only through force.
2. Complement lemma for weak necessity: `ModalForce.claim` in `Claim.lean` has no complement theorem for `weakNecessity`; add `compl_claim_weakNecessity` (not *should* p = possibly not p under `N'`).
3. The two competing analyses, each as a definition: PPI wide scope (Iatridou & Zeijlstra; Homer) and variable force (Staniszewski: universal in positive sentences, existential under negation). The latter can be written with the existing action of `Polarity` on `QuantificationalForce` in `ForceFlavor.lean`, `Polarity.negative • q = q.dual`. Theorem: the two give the same truth conditions for "should not". Its point is that truth-value judgments alone cannot separate the two analyses, so the experiment needs another diagnostic (section 4).
4. Small theorem `budebu`: *bu de bu* = negation + possibility + negation, ¬◇¬p = □p, by `compl_claim` twice. It can be the first negation-related theorem in `Languages/Mandarin/Modals.lean`.

**C. Polarity sensitivity**

1. `ModalPolarity`: `ppi`, `npi`, `neutral`, as a property of modals, not in the data layer.
2. Licensing reuses `Semantics/Polarity/Environment.lean` (domains after Homer 2021 and `PolarityItem.Path.Licenses`): a PPI modal in an anti-licensing environment must move out of the scope of negation.
3. Theorem (the Iatridou & Zeijlstra derivation): all modals are generated below negation; if a modal is a PPI and staying low would anti-license it, the result is `modalOver`; otherwise it reconstructs, giving `negOver`.

**D. Hypotheses testable on the data (as counting theorems, after `Studies/KuhnRamdani2026.lean` with `decide +kernel`)**

- H1: possibility modals with overt negation have `negOver` more often than `modalOver` (69 vs 29 in section 1).
- H2: epistemic modals make up a larger share of `modalOver` possibility modals than of `negOver` ones (17/29 vs 13/69).
- H3: `modalOver` necessity modals are mostly ones that also express weak necessity in positive contexts. The data have counterexamples, so this is stated as counts and a list of counterexamples, not as a universal theorem.
- Each hypothesis comes with its list of counterexamples (e.g. the root readings of Greek *mpori … min* and Russian *možet ne*), keeping observation and theoretical prediction apart.

**Interfaces with existing modules**

| Existing module | Used for |
| --- | --- |
| `Semantics/Modality/Claim.lean` | `compl_claim` is the direct basis of B1 and B4; the weak-necessity complement lemma has to be added |
| `Semantics/Modality/ForceFlavor.lean` | The action of `Polarity` on force, for the variable-force analysis |
| `Semantics/Modality/Dataset.lean` | A negative version of `ModalItem.ofExpression` |
| `Semantics/Polarity/Environment.lean`, `Item.lean` | PPI/NPI licensing |
| `Semantics/Modality/Actuality.lean` (#7011), `Data/Examples/Hacquard2010` | Event-relative modality; can be borrowed to explain why epistemic modals sit high. #7011 itself proves actuality entailments and does not involve negation, so this link has to be built |
| `Studies/KuhnRamdani2026.lean` | Template for counting theorems |

## 4. Test design: human judgment experiments and LLM tests

The human experiments first fill the Mandarin gap, then use a dedicated experiment to separate PPI wide scope from neg-raising; the LLM tests use continuation log-probabilities, not the model's self-report.

**Human experiment 1: meaning judgments for negated modals in Mandarin (filling the gap)**

- Aim: add the negative cells that are entirely missing for Mandarin, in the Uegaki et al. format, so they can be contributed back to the dataset.
- Forms: *bùbì, bùyòng, yīdìng bù, bù yīdìng, bùnéng, bù kěyǐ, bù yīnggāi, yīnggāi bù, kěnéng bù, bù kěnéng*, 10 in all.
- Design: 10 forms × 4 flavors (epistemic, deontic, teleological, circumstantial) × 2 target meanings (¬□ vs □¬, or ¬◇ vs ◇¬). Each context first fixes flavor and meaning, then asks "does this sentence make sense here?" (7-point scale).
- Key manipulation: contexts in which the two scopes differ in truth value. For example, in a context where "the rules allow but do not require you to go", *bùbì qù* 'need not go' should be true and *bìxū bù qù* 'must not go' false.
- Size: Latin-square lists, about 40 participants per list, 2 items per cell. Analysis with ordinal mixed-effects models, participants and items as random effects.

**Human experiment 2: separating PPI wide scope from neg-raising (with *yīnggāi* 'should')**

- Following Homer 2015: neg-raising depends on the excluded-middle inference (either one should do it or one should not), PPI wide scope does not.
- Design: for *bù yīnggāi p*, compare two contexts, one that satisfies excluded middle (the speaker knows the rules take a clear stance on p) and one that breaks it (the speaker says the rules take no stance on p).
- Prediction: if *bù yīnggāi* is neg-raising, the □¬ reading should weaken and the ¬□ reading rise when excluded middle is broken; if it is PPI wide scope, it reads □¬ steadily in both contexts.
- The same design can use English *should* as a control. The exact contexts need refining from Homer's original paper; this is only the direction.

**LLM test 1: continuation probabilities probing scope preference**

- Add two continuations to each modal + negation sentence: one compatible with ¬□ ("need not go; going is fine too") and one compatible only with □¬ ("need not go; going would break the rules"). Compare the log-probabilities that open-weight models (e.g. the Qwen and Llama families) give the two continuations.
- Materials: the materials of experiment 1 for Mandarin; for other languages, sentences built from the dataset's `full_form`, only for cells with clear judgments.
- Measure: agreement between model preference and the scope derived from the dataset, reported by language, force and flavor, then compared with the human results of experiment 1.
- Reproducibility: fix model versions, prompt templates and random seeds; publish all log-probabilities.

**LLM test 2: calibration of the model as a "simulated consultant"**

- Have the model judge the negative cells that have clear judgments, in the Uegaki et al. format, holding out part as a test set, to see accuracy and calibration.
- Use the model's predictions for the 81% of untested cells only as hints about which cells to test first, never as data. The paper must say this explicitly, so model output is not taken as linguistic fact.

## 5. Risks and next steps

The most cost-effective first step is to recode the 320 negative cells into one form-level scope table, because all later theorems, counts and experiments build on it, and it needs only existing data.

**Risks**

| Risk | Effect | Response |
| --- | --- | --- |
| One consultant per language | Any single cell may be a personal preference | Only cross-linguistic counts, no conclusions about a single language; Mandarin gets multi-speaker data from experiment 1 |
| Sparse negative data, only 29 rejections | Almost impossible to argue that some scope does not exist | Hypotheses as tendencies with lists of counterexamples, not universal theorems |
| Inconsistent high/low annotation | Using it directly gives wrong counts | Derive scope from positive force + negated meaning, then check `full_form` by hand |
| Positive force unknown or mixed for 91 cells | Their scope cannot be derived | List them separately; go back to the original examples if needed |
| Original examples not in the repository | The tables have only example IDs (e.g. cmn-modal-evid1), so doubtful cases such as Cantonese 應該唔 cannot be rechecked | Download the full release from the dataset page (DOI 10.7488/ds/8104); I have not opened that page and do not know whether it includes the examples |
| ¬□ and ◇¬ have the same truth conditions | Truth-value experiments cannot separate PPI wide scope from variable force | Experiment 2 manipulates excluded middle; prove the two analyses equivalent in Lean first and state this |
| LLM results depend on translation and prompts | Agreement may reflect the prompt rather than linguistic knowledge | Use log-probabilities, not generation; average over several templates; treat as supplementary evidence only |

**Order of next steps**

1. Recode the negative cells: one `full_form` per row, recording positive force, negated meaning, derived scope and position of negation (hand-checked), and flagging doubtful cases. This step only reads data and does not touch Lean.
2. Write B1 (`Scope.denote` and the equivalence theorem) and B4 (*bu de bu* = □) in Lean. Both depend only on the existing `compl_claim` and suit a first small PR.
3. Use the table from step 1 to write the H1–H3 counting theorems and counterexample lists.
4. Design the materials of Mandarin experiment 1 and run a small pilot, with LLM test 1 alongside as a comparison.
5. Depending on the results, decide whether to run experiment 2 (*should* and neg-raising).

Once step 1 is done, you will know whether H1–H3 hold before deciding whether to invest in experiments.

## 6. Results of recoding the negative cells

The 320 negative cells (291 with judgment 1, 29 with judgment 0) have been recoded. 192 have a derivable scope, 26 have lexical negation, and 102 cannot be derived. The full tables, scripts and notes are in the private repository modal-negation-scope (`data/neg_scope_cells.csv` one row per cell; `data/neg_scope_forms.csv` one row per negated form, 197 forms).

**Coding rules.** Under negation, strong is coded non-necessity (¬□) and weak impossibility (¬◇). A modal's base force is the force accepted for it in positive contexts with the same flavor, or else across all flavors. Necessity + non-necessity → NEG>NEC, necessity + impossibility → NEC>NEG, possibility + impossibility → NEG>POS, possibility + non-necessity → POS>NEG. Where the annotator says negation is not a separate word, the cell is coded lexical negation and scope is not split.

| Inferred scope | Judgment 1 | Judgment 0 | Languages | Forms |
| --- | --- | --- | --- | --- |
| NEG>POS | 66 | 3 | 18 | 41 |
| NEG>NEC | 64 | 8 | 18 | 43 |
| POS>NEG | 29 | 1 | 17 | 23 |
| NEC>NEG | 17 | 4 | 12 | 16 |
| Lexical negation | 20 | 6 | 9 | 12 |
| Underivable | 95 | 7 | — | — |

**The 102 underivable cells.** 85 are expressions tested only in negative contexts, with no positive data (Mapudungun, Korean, Dutch and Persian 8 each); 17 are variable-force modals that express both necessity and possibility in positive contexts (Greek *mpori* and *prepi* 5 each). For the former, the positive contexts can be asked about; the latter need sentence-by-sentence judgment.

**Cells in conflict with the annotated position.** The first version flagged 53; after review it is 46, see section 7.

**Three working hypotheses.**

- **H1, possibility modals are mostly under negation: holds.** NEG>POS 66 vs POS>NEG 29; 13 languages have more of the former, 3 are tied, 3 go the other way.
- **H2, modals above negation are mostly epistemic: holds, for necessity too.** Epistemic is 17/29 of POS>NEG (14 languages) but only 13/66 of NEG>POS; 7/17 of NEC>NEG, 8/64 of NEG>NEC.
- **H3, modals allowing weak necessity scope over negation more easily: same direction, weak evidence.** 10 of the 16 NEC>NEG forms can express weak necessity, against 17 of the 43 NEG>NEC forms. Deontic necessity is mostly under negation (24 vs 7), and teleological necessity almost always (22 vs 1), so "necessity modals are positive polarity items" is not a general rule in this dataset.

**Also.** Three forms, Hindi *nahi ... sakte hai*, Khmer *mən treuh* and Persian *na-bayad*, have opposite scopes in different flavors, so scope has to be coded by form, not by lexical item. Each language has one consultant, so all of the above shows direction only.

**Next.** First review the 53 conflict cells by hand, then set base forces for the 85 expressions with no positive data; only then the scope theorems in Lean.

## 7. Review of the 53 conflict cells

Each form, its notes and its annotated value were checked. No conflict shows the inferred scope to be wrong: the raw `syntactically_negated` records surface position, and languages are annotated differently, so it cannot be used as semantic scope. Details are in `data/conflict_review.csv` in the repository.

| Class | Cells | Languages | Examples |
| --- | --- | --- | --- |
| A coding rule error: judgment-0 cells should not be compared | 7 | Dutch, Persian, Russian, Turkish | Russian *vozmožno net* (judgment 0) |
| B high/low marked by linear or morphological order | 21 | Japanese, Turkish, Dutch, Korean, Persian | Turkish *lazım değil* ('need not', *değil* after, marked low); Japanese *negation + temo ii* ('may not', negation first, marked high) |
| C whole language inverted | 10 | Cantonese | *m hoji* ('cannot') marked low, *jau honang m* ('may not') marked high |
| D surface high, semantically low | 10 | Russian, Spanish, Tagalog, Khmer, Persian, Hindi | *ne dolžen*, *no deber*, *hindi dapat*, *mən treuh*, *na-bayad* all read 'should not / must not'; *nahi ... sakta* reads 'may not' |
| E genuine ambiguity | 2 | Dutch | *moet niet*: the notes say negation is above only when *moet* is stressed |
| F annotator unsure | 3 | Akan | *ɛnsɛsɛ*: the notes say the scope of negation is not visible |

**Rule change.** Conflicts are computed only for judgment-1 cells, which takes 53 to 46. No inferred scope changed, so the full H1–H3 figures are unchanged.

**Rechecking without the 46 conflict cells:** the conclusions keep their direction, and H2 gets stronger.

| Hypothesis | All cells | Without conflicts |
| --- | --- | --- |
| H1: NEG>POS vs POS>NEG | 66 vs 29 | 49 vs 19 |
| H1: languages (more, tied, fewer) | 13, 3, 3 | 11, 3, 1 |
| H2: epistemic among POS>NEG | 17/29 | 14/19 |
| H2: epistemic among NEG>NEC | 8/64 | 3/50 |
| H3: NEC>NEG forms that can express weak necessity | 10/16 | 7/11 |
| H3: NEG>NEC forms that can express weak necessity | 17/43 | 14/35 |
| Deontic necessity NEG>NEC vs NEC>NEG | 24 vs 7 | 21 vs 3 |

**New lead.** The 5 necessity modals of class D all have negation first and read 'should not / must not', exactly the positive-polarity necessity modals of Iatridou & Zeijlstra (2013). They deserve a table of their own, as the first examples for the PPI theorems in Lean.

**Not yet handled.** The 15 cells of classes D, E and F are still worth taking back to the original evidence or the consultants; the 102 underivable cells have not been touched.

## 8. Lean formalization (first batch)

The Lean project in the modal-negation-scope repository depends on linglib, pinned at commit 1eb2b06 (which includes #7027), toolchain v4.36.0. `lake build` passes with no `sorry`. The counting statements are proved by `decide +kernel` and depend on no axioms; the semantic theorems use only Lean's three standard axioms.

**Definitions written.**

- `Scope` (negation above / modal above) and `Scope.denote`, built on `QuantificationalForce.claim` in linglib's `Claim.lean`.
- `NegMeaning` (non-necessity / impossibility): the strong / weak readings of the dataset's negative contexts.
- `Scope.ofReading q m`: the scope fixed by positive force `q` and negated meaning `m`, i.e. the rule of the recoding script.
- `Data.lean`: the 320 negative cells as Lean data, generated from the CSV by a script.
- `Cell.Is`, `count`, `formCount`, `langsMore`, `clean` (without the 46 conflict cells).

**Theorems proved.**

- `denote_negOver_eq`: `¬□p = ◇¬p`, `¬◇p = □¬p`, directly by `compl_claim`. So the meaning of a negated sentence alone does not fix scope.
- `denote_ofReading` and `ofReading_unique`: force plus meaning fix exactly one scope (uniqueness witnessed in a two-world model where every world is accessible).
- `ofReading_ne`: the same negated meaning comes from opposite scopes under necessity and possibility.
- `compl_claim_weakNecessity`: the negation of weak necessity (*should*) equals `◇¬p` under the further measure, adding the lemma `Claim.lean` lacks.
- `budebu_eq`: *bu de bu* = `¬◇¬p` = `□p`.
- `derived_eq_coded`: every cell's scope in the table equals the scope `ofReading` derives.
- `h1_*`, `h2_*`, `h3_*`: all the counts of section 6, over all cells and again without conflicts, matching the Python results.

**Not yet done.**

- Analyses of positive-polarity necessity modals (PPIs) and variable force: done in the second batch, see section 9.
- Polarity licensing (negative polarity items) from part C of section 3 is not formalized yet.
- linglib's `ModalItem` has no negated-meaning field yet; as agreed, linglib was not changed, and the definitions live in this repository only.
- The 102 underivable cells stay undetermined and are kept as such in Lean.

**Environment note.** The site hosting mathlib's prebuilt cache is blocked by the work environment's network, so the dependencies (about 1,450 files) were compiled from source; the result is the same, only slower.

## 9. Lean formalization (second batch): positive polarity and variable force

Both analyses derive the 13 class-D cells (negation first, modal semantically above, under the coding as fixed in section 10), and they give exactly the same proposition for each of these cells; what can separate them is the other judgments of the same form, and Russian *ne dolžen* currently supports positive polarity. For 7 of the 13 cells, the form-by-flavor combination accepts both negated meanings: scope ambiguity rather than inversion. The true inversions are the other 6 (5 'must not' cells and the 'may not' of Persian *ne-…-tavan*). New file `ModalNegationScope/Polarity.lean`, latest commit b1ad1ef; `lake build` passes with no `sorry` and no `native_decide`.

**Definitions.**

- `ModalPolarity`: neutral, positive polarity (cannot be in the scope of a clausemate negation, like English *must*), negative polarity (only under negation, like *need*).
- `ScopeTheory`: neutral modals take only surface scope (surface), or either scope (free).
- `Licenses t surf π s`: whether, under theory t, a modal with surface scope surf and polarity π can be read with scope s; `VarLicenses` is the version where force can be chosen from a set (variable force).
- `Entry`: a lexical hypothesis for a negated form, with force (one or two), surface scope and polarity per flavor; `Entry.Fits` checks every judgment it covers (judgment-1 cells must be derivable, judgment-0 cells must not).

**Theorems proved.**

- `ppi_universal`: a positive-polarity necessity modal with negation means □¬p wherever the negation is.
- `only_ppi_inverts`: under the surface-scope theory, a modal following negation is read above it if and only if it is positive-polarity.
- `ppi_eq_varForce`: a modal of force q above negation = a modal of the dual force below negation, so the two analyses give the same proposition for every negated sentence.
- `varForce_surface_both`, `ppi_reading_unique`: under surface scope a variable-force modal has two negated meanings, a fixed-force positive-polarity modal only one.
- `dCells_spec`, `dCells_forces`, `dCells_not_surface`, `dCells_ppi`, `dCells_varForce`: none of the 13 class-D cells (7 necessity, 6 possibility) can be derived with surface scope, and both positive polarity and variable force derive them.
- `dCells_ambiguous`: for 7 of the 13 cells the form and flavor accept both meanings (Hindi *nahi … sakta* in four flavors, Persian *na-bayad* teleological, Greek *den prepi* deontic, Russian *ne možet* circumstantial).
- `entries_fit_free`, `entries_fit_surface`: the entries for the 9 class-D forms cover 30 judgments. Under free scope all 9 fit; under surface scope 5 fit, and *na-bayad*, *nahi … sakta*, *den prepi* and *ne možet* do not.
- `rus_varForce_overgenerates`: the teleological 'need not' of *ne dolžen* is judged 0; variable force predicts it acceptable, positive polarity predicts it unacceptable.
- `ambiguousPairs_spec`, `ambiguous_refutes_surface`, `ambiguous_surface_varForce`: 9 form-by-flavor combinations accept both negated meanings; under the surface-scope theory this ambiguity is derivable only if both forces are available.
- `ellPrepi_varForce`: the epistemic use of Greek *den prepi* has both forces in positive sentences (2 of 4 cells), and variable force with surface scope derives its 4 cells; the fixed-force version needs free scope. `hinSakta_varForce`: Hindi *sakta* can also be fitted with variable force, but it has no necessity judgments in positive sentences.

**Lexical hypotheses for the 9 forms.** Polarity is read off the judgments, not independent evidence; for forms with a single judgment, neutral polarity with free scope fits equally well.

| Form | Force | Polarity (by flavor) | Judgments | Fits under surface scope |
| --- | --- | --- | --- | --- |
| Russian *ne dolžen* | necessity | circumstantial, teleological: positive | 2 | yes |
| Spanish *no deber* | necessity | deontic: positive | 1 | yes |
| Tagalog *hindi dapat* | necessity | deontic: positive | 1 | yes |
| Khmer *mən treuh* | necessity | deontic: positive; circumstantial: neutral | 2 | yes |
| Persian *ne-…-tavan* | possibility | epistemic: positive; circumstantial, teleological: neutral | 3 | yes |
| Persian *na-bayad* | necessity | deontic: positive; teleological: neutral; circumstantial: negative | 4 | no |
| Hindi *nahi … sakta* | possibility | all four flavors neutral | 8 | no |
| Greek *den prepi* | necessity | deontic, epistemic: neutral | 4 | no |
| Russian *ne možet* | possibility | all four flavors neutral | 5 | no |

**Not covered, and why.**

- The epistemic 'must not' of Russian *ne dolžen* is judged 0: positive and neutral polarity both predict it acceptable, and the entry makes no claim for this flavor.
- Hindi *nahi … sakta*, Greek *den prepi* and Russian *ne možet* are in class D, but they accept both meanings in the same flavor: scope ambiguity (or variable force), not positive polarity.
- Positive-sentence evidence for variable force was checked only for epistemic uses: the epistemic possibility force of *dolžen* and *deber* is judged 0 in both cases, and the flavors of the class-D cells were not tested. This evidence is not in Lean yet.
- Polarity licensing (section 3, part C) and the negation field of linglib's `ModalItem` are still not done; the data statements depend on the three standard axioms (propext, Classical.choice, Quot.sound), from string comparison.

References: Iatridou & Zeijlstra 2013, *Linguistic Inquiry* 44(4); Homer 2015, *Semantics and Pragmatics* 8(4).

## 10. Filling in the underivable cells

Of the 102 underivable cells, 16 were caused by a bug in the recoding script and become derivable once it is fixed; of the remaining 86, 77 were filled in with a force that has a source (48 at high confidence, 24 medium, 5 low), and 9 could not be. After the supplement, H1 and H2 are more robust, and H3 keeps its direction and gets slightly stronger. The supplement is kept in a separate table; not a single cell of the original coding was changed.

**Checking the original figure.** 102 = 85 with no positive data + 17 with mixed force, confirmed.

**Script bug.** `scripts/recode.py` read a modal's positive force with `set.pop()`, which emptied the set, so the second cell of the same modal and flavor fell back to "all flavors", or even to "no data". After the fix, 16 cells have a scope (NEG>POS 8, NEC>NEG 6, NEG>NEC 1, POS>NEG 1), and 12 more changed their `base_source`; no previously derived scope changed. 86 remain underivable: 74 with no positive data, 12 with mixed force. Conflicts went from 46 to 50; the 4 new ones are classified as in section 7: Greek *den prepi* (deontic) and Russian *ne možet* go to D, Dutch *kan/kunnen niet* to B, Persian *na-bayad* (teleological) to D, so class D now has 13 cells. The figures in sections 6 and 7 are from before the fix.

**Sources of the supplement.** One row per modal, giving the supplied force, confidence, type of source, the exact source, and what was checked; see `data/positive_force_supplement.csv`.

| Main source | Cells | Examples |
| --- | --- | --- |
| Positive judgments in the dataset for the same root or construction | 28 | Persian *lazem n-ist* ← *lazem ast*; Korean *swu eps-* ← *swu iss-*; Dutch *mogen* ← *mag* |
| Annotator notes | 22 | Greek *aparetito* "translated as necessary"; Hausa *babu buƙatar* "need"; Japanese *tashika* "certain" |
| Dictionaries or grammars | 15 | Greek πρέπει, μπορεί (Wiktionary); Basque *ziur* (Orotariko Euskal Hiztegia); Cantonese 應該 (jyutdictionary) |
| linglib lexicons | 7 | Dutch *hoeven* is a necessity modal that occurs only under negation (Dutch/Modals.lean); Japanese *hazu* "should, must"; Dutch *kunnen* "can" |
| Annotations of other cells of the same expression | 3 | The judgment-0 cells of Basque *ezin* and Hebrew *asur*, whose other cells are all marked lexical negation |
| Published literature | 2 | Mapudungun *duam-* "need" (Molineaux, arXiv 2502.07623, table 3) |

Confidence: **high** means a positive judgment of the same root, or a note that states the force directly; **medium** means the main force taken from a dictionary gloss when force is mixed, or a note giving only a near-synonym (e.g. Igbo "it is not the law that"), or a dictionary with two senses (Dutch *wellicht* is both 'possibly' and 'probably'); **low** means the source gives only a meaning without quantificational force, such as 'reason' or 'seems', or the form contains two modals. A further 8 cells were filled in as lexical negation (Basque *ezin*, Hebrew *asur*, Telugu *le*, *kuuda*) and do not enter the scope counts.

**H1–H3 recomputed (all cells).** "After fix" uses only the original annotations; the last three columns add the high, high plus medium, and all supplements. H3 counts only forms whose positive weak necessity is known; in brackets, the number of forms filled in only from glosses, whose weak necessity is unknown.

| Hypothesis | Before fix | After fix | +high | +high/medium | +all |
| --- | --- | --- | --- | --- | --- |
| H1 NEG>POS vs POS>NEG (cells) | 66 vs 29 | 74 vs 30 | 85 vs 33 | 91 vs 37 | 93 vs 37 |
| H1 languages (more, tied, fewer) | 13, 3, 3 | 14, 3, 2 | 17, 3, 3 | 17, 4, 2 | 17, 5, 1 |
| H2 epistemic among POS>NEG | 17/29 | 17/30 | 20/33 | 24/37 | 24/37 |
| H2 epistemic among NEG>POS | 13/66 | 14/74 | 14/85 | 17/91 | 19/93 |
| H2 epistemic among NEC>NEG | 7/17 | 7/22 | 7/24 | 9/27 | 9/27 |
| H2 epistemic among NEG>NEC | 8/64 | 8/65 | 12/92 | 14/97 | 15/100 |
| H3 NEC>NEG forms that can express weak necessity | 10/16 | 12/18 | 13/19 | 14/20 | 14/20 |
| H3 NEG>NEC forms that can express weak necessity | 17/43 | 18/44 | 20/51 (15) | 21/52 (17) | 23/54 (18) |
| Deontic necessity NEG>NEC vs NEC>NEG | 24 vs 7 | 24 vs 8 | 33 vs 9 | 34 vs 9 | 34 vs 9 |

**H1–H3 recomputed (without conflicts).** Conflicts are recomputed for each column from that column's scopes.

| Hypothesis | Before fix | After fix | +high | +high/medium | +all |
| --- | --- | --- | --- | --- | --- |
| Conflict cells removed | 46 | 50 | 53 | 55 | 57 |
| H1 NEG>POS vs POS>NEG (cells) | 49 vs 19 | 56 vs 19 | 65 vs 22 | 70 vs 26 | 71 vs 26 |
| H1 languages (more, tied, fewer) | 11, 3, 1 | 13, 1, 1 | 17, 1, 2 | 16, 2, 2 | 16, 2, 2 |
| H2 epistemic among POS>NEG | 14/19 | 14/19 | 17/22 | 21/26 | 21/26 |
| H2 epistemic among NEG>POS | 10/49 | 10/56 | 10/65 | 13/70 | 14/71 |
| H2 epistemic among NEC>NEG | 7/12 | 7/15 | 7/17 | 8/19 | 8/19 |
| H2 epistemic among NEG>NEC | 3/50 | 3/51 | 6/77 | 8/82 | 9/84 |
| H3 NEC>NEG forms that can express weak necessity | 7/11 | 8/12 | 9/13 | 10/14 | 10/14 |
| H3 NEG>NEC forms that can express weak necessity | 14/35 | 15/36 | 17/43 (14) | 18/44 (16) | 20/46 (16) |
| Deontic necessity NEG>NEC vs NEC>NEG | 21 vs 3 | 21 vs 3 | 30 vs 4 | 31 vs 4 | 31 vs 4 |

**Conclusion.** All three hypotheses keep their direction in every column. H1 is more robust: possibility-under-negation cells grow from 66 to 91 (high plus medium), and the languages showing this from 13 to 17. H2 stands: 65% of possibility modals above negation are epistemic, against only 19% of those below; for necessity it is 33% vs 14%. H3 is slightly stronger (70% vs 40%), but 17 of the newly added NEG>NEC forms have unknown weak necessity, so this one still needs positive-context data. The counterexample that deontic necessity is mostly under negation is also clearer (34 vs 9).

**Sensitivity.** The 12 mixed-force cells were given the main force from dictionaries; recomputing with all of them switched to the other force (high plus medium) leaves every direction unchanged: H1 89 vs 36; H2 possibility 23/36 vs 17/89, necessity 9/29 vs 15/98; H3 18/24 vs 23/54.

**The 9 that could not be filled in.**

- Igbo *ga* (2 cells): the related forms in the data are one necessity (*ga-v-riri*) and one possibility (*ga-v-ni*); *ga* itself is a future auxiliary.
- Japanese *naranai* (1 cell), Korean *-myeon an-toy-* (2 cells): conditional + evaluative constructions with the negation inside the evaluative. "If you V, it is not OK" can be analyzed as 'must not V' or as 'not allowed to V', and the evaluative has no use without negation (Korean *-myeon toy-* 'it is enough if …' is not in the data). linglib's Korean lexicon also says the force of *toy-* is set by the connective.
- Kiitharaka *racima* (4 cells): no positive judgments and no notes; linglib has only a copy of the dataset; nothing found online.

**The 5 at low confidence** (counted only in the "+all" column): Mapudungun *müle-la-CONJ-chi* (the same root has both necessity and possibility, with force varying by particle), Japanese *wake* and Korean *li-ka eps-* ('there is no reason', with no quantificational force of their own), Korean *kath-* (the note says "likely", closer to an evidential), Persian *momken ... hatmi nist* (the form also contains 'possible').

**Files.** `data/positive_force_supplement.csv` (the supplement), `data/neg_scope_cells_supplemented.csv` (original columns unchanged, supplement columns added), `data/conflict_review_supplemented.csv`, `scripts/supplement.py` (applies the supplement and self-checks), `scripts/hypotheses.py` (computes the two tables above). In Lean, `Data.lean` keeps the supplement in a separate field (`Cell.withSupp k`), `derived_supp_eq` checks the supplemented scopes, and `Hypotheses.lean` updates the after-fix counts and adds `supp_high`, `supp_med`, `supp_all` and their versions without conflicts.

## 11. Results of the LLM pilot

Qwen3-4B agrees with the reading derived from the data on 78 of 91 cells (86%), above the "negation always above the modal" baseline at 68 (75%). Almost all of the gain is in possibility over negation; necessity over negation is right only 3/7, which is exactly the positive-polarity necessity class of section 9. Items, scripts and raw scores are in `experiments/llm-pilot/` in the repository; results commit d0f6e19.

**Design.** 91 cells from 9 languages (Greek, Hebrew, Japanese, Dutch, Persian, Russian, Spanish, Turkish, Cantonese): 83 with judgment 1, 8 with judgment 0. All example sentences were written by Claude and not checked by native speakers (80 high confidence, 11 low). An English context fixes the flavor; the sentence is in the original language and the paraphrases in English. Two tasks: forced choice (non-necessity or impossibility, two wordings × two option orders) and yes/no (each reading asked separately). Only next-token probabilities are read; no text is generated. The models are Qwen2.5-1.5B-Instruct and Qwen3-4B, run on the Apple GPU of a MacBook in about 1 and 2 minutes respectively.

**Forced-choice agreement.** For judgment-0 cells the target is the other reading. The surface-order baseline sets scope by the order of negation and modal in the sentence.

| Group | Items | Qwen2.5-1.5B | Qwen3-4B | Negation-wide baseline | Surface-order baseline |
| --- | --- | --- | --- | --- | --- |
| All | 91 | 65 (71%) | 78 (86%) | 68 (75%) | 60 (66%) |
| NEG>POS, judgment 1 | 35 | 19 | 33 | 35 | 24 |
| NEG>NEC, judgment 1 | 30 | 28 | 28 | 30 | 20 |
| POS>NEG, judgment 1 | 11 | 10 | 10 | 0 | 8 |
| NEC>NEG, judgment 1 | 7 | 1 | 3 | 0 | 3 |
| Judgment 0 | 8 | 7 | 4 | 3 | 5 |

**Agreement with the typological data.** Qwen3-4B flips its choice with the option order on 11 items; on the other 80 it agrees on 74 (93%). It is not just reading word order: on the 31 items where surface order misleads it gets 25 right. Possibility-over-negation forms (Russian *možet ne*, Spanish *puede que no*, Dutch *misschien niet*, Cantonese 有可能唔 and others) are right on 10 of 11. For necessity over negation it gets Spanish *no debes*, Japanese はずがない and Persian *na-bayad* (deontic) right; Russian *ne dolžen* (circumstantial) is read very confidently as 'need not', while the data and section 9 both class it as 'must not'; Dutch *zal niet* is read the wrong way; Japanese べきではない and Dutch *zou niet moeten* get no preference. For the epistemic use of Persian *ne-…-tavan*, the data accept 'may not', but the model very confidently reads 'cannot'; this is the only possibility inversion of section 9 and may be the consultant's personal usage.

**Methodological problems.**

- The yes/no task answers "yes" almost always: readings the data reject still get a "yes" probability of 0.77 (4B) and 0.81 (1.5B). Always answering "yes" gets 83/91, so the 87% and 91% agreement is not informative.
- Qwen2.5-1.5B favors the second option (it picks the first only 35% of the time) and gets only 7 of 21 circumstantial items right, possibly because of how the circumstantial paraphrases are worded. Its two wordings pick the same reading on only 75/91 items (4B: 84/91).
- The sentences were written by Claude and not checked, and the data have one consultant per language. Whether a disagreement comes from the sentence, the consultant or the model cannot be told apart yet.
- The data record whether a reading is available; forced choice measures which one is preferred. Scoring forms that allow both readings (the 9 ambiguous combinations of section 9) by forced choice is unfair; there are only 8 judgment-0 items.
- The negation-wide baseline is right by construction on NEG>X cells; only the 18 judgment-1 X>NEG cells are informative.
- After the items were built, the coding fix of section 10 gave these 9 languages 5 more cells with a derivable scope, not run this time; the target readings of the existing 91 items did not change.
- LLM test 1 of section 4 (continuation probabilities in the original language) was not done: writing continuations in each language without a native-speaker check is too risky.

**Whether to scale up.** Worth scaling up, but by concentrating on the informative cells rather than adding languages.

1. Minimal pairs of negation + necessity in each language: Spanish *no debes* / *no tienes que*, Russian *ne dolžen* / *ne nado*, Dutch *zou niet moeten* / *hoeft niet*, Japanese べきではない / なくてもいい, each pair with 3 to 5 verbs and contexts, taking the informative items from 18 to about 100.
2. Have native speakers check the sentences, at least the X>NEG cells and the minimal pairs, and recheck the single-consultant judgments in the data along the way.
3. Replace the yes/no task with a contrastive one (both readings side by side, asking which does not fit), or drop it; add English controls (*must not* / *need not*) to confirm the model reads English correctly.
4. Add the 5 new cells from section 10, and the materials of Mandarin experiment 1 (Mandarin has no typological data, so only as predictions).
5. Add one or two more free local models, e.g. Qwen2.5-7B, if Tarchom has enough memory.

## 12. Design of the scaled LLM test (approved; materials built)

This is the concrete plan for "whether to scale up" in section 11. The core is to concentrate the items on minimal pairs of negation + necessity: the only clear disagreement between model and data in the pilot was necessity over negation (3/7). Peng approved it on Dec 21; progress is at the end of this section.

**Items (150, including 20 English controls).**

- 6 languages, each with a pair of necessity forms whose scope is opposite in the data: Spanish *no debes* ('must not') / *no tienes que* ('need not'), Russian *ne dolžen* / *ne nado*, Dutch *zou niet moeten* / *moet niet* (plus *hoeft niet*, which is not in the data), Japanese べきではない / なくてもいい (the latter recorded in the data as *negation + temo ii*), Thai *dong mai* / *mai dong* (the same words; moving the negation reverses the scope), Persian *na-bayad* / *lazem nist* (the latter not in the data; *na-bayad* reads 'must not' in deontic contexts in the data, and both readings in teleological ones). Greek *den prepi* has both readings in the data and is not used as a minimal pair.
- 5 propositions per pair, in deontic and teleological contexts, 20 items per language (30 for Dutch). Both forms share the same sentence frame and differ only in the modal part, so any difference can only come from the modal itself.
- English controls *must not* / *don't have to*, 20 items, to confirm the model reads English correctly; otherwise the results for the other languages cannot be trusted.
- The 5 newly derivable cells from section 10 are added too.

**Native-speaker check.** One native speaker per language looks at one sheet: each sentence is marked natural or not, and the reading chosen between non-necessity and impossibility (both may be chosen). Unnatural sentences are dropped; where the speaker's reading differs from the dataset's it is recorded separately, which also rechecks the single-consultant judgments in the data. Peng decides whom to ask; the sheets for each language are ready.

**Tasks.** Forced choice is kept (two wordings × two option orders, averaged). The yes/no task, which answered "yes" to almost everything in the pilot, becomes contrastive: both readings side by side, asking "which can this sentence not express". The main measure becomes **pair agreement**: a pair counts as right only if both forms are right; chance is 25%, which cancels position bias and the effect of context wording.

**Models.** Qwen2.5-1.5B and Qwen3-4B are kept for comparison, and Qwen2.5-7B-Instruct and Qwen3-8B added. All are Apache 2.0 and need no extra terms accepted on Hugging Face. Only next-token probabilities are read, no text is generated, and the results are reproducible.

**Where it runs.** Locally on Tarchom (Peng's MacBook) as in the pilot, free, with no paid API. The 7B and 8B models need about 16 GB of memory in half precision; if that is not enough, a 4-bit quantized version is used and noted in the results. The cloud work environment has only 4 CPU cores, too slow for 7B models.

**Criteria fixed in advance.**

- Only if a model's pair agreement on the necessity minimal pairs is clearly above 25%, and it reads the English controls correctly, do we say it "knows" necessity scope in these languages.
- If a model consistently reverses a form (e.g. Russian *ne dolžen*) and the native speaker sides with the dataset, it counts as a model error; if the native speaker sides with the model, the dataset is rechecked.

**Order.** Build the items and check sheets first (Claude), then wait for the native-speaker check, then run the models and write up the results.

**Progress (Dec 21).** Peng chose to go ahead with the design. Items, native-speaker check sheets and scoring scripts are built, in `experiments/llm-scaled/` in the repository (commit 05d4f7b): 150 items, of which 65 take their target reading from the dataset and the rest are expected from standard usage, to be confirmed by the native speakers; pair scoring covers 75 pairs (10 of them English controls). In teleological contexts the data accept both readings of Persian *na-bayad*, so those items are left out of pair scoring. Each language's sheet has 10 to 15 sentences, with English instructions. No model has been run yet: the check comes first, then the run on Tarchom.
