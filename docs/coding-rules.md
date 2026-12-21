# Recoding the negative cells: rules and results

English · [中文](coding-rules.zh.md)

> **Correction, 2026-12-20.** `scripts/recode.py` read the positive force with `set.pop()`, which emptied the set, so later cells of the same modal and flavor fell back to "all flavors" or "no data". After the fix, 16 cells moved from UNDETERMINED to derivable (NEG>POS 8, NEC>NEG 6, NEG>NEC 1, POS>NEG 1) and no derived scope changed; underivable cells went from 102 to 86 (74 with no positive data, 12 with mixed force), and conflicts from 46 to 50. The figures below, from "Results overview" to "Rechecking without the conflict cells", are from before the fix. The fixed figures, the supplement for the 86 cells (`data/positive_force_supplement.csv`) and H1–H3 under the three levels of the supplement are in section 10 of the research plan, or run `scripts/hypotheses.py`.

Data: the negative-context cells of release 1.1.0 of the Uegaki et al. (2026) dataset with judgment 1 or 0, 320 in all (291 acceptable, 29 not), covering 23 languages (Mandarin has no negative data). Cells marked `?` are left out.

## Coding rules

1. **Meaning under negation.** In negative contexts, force `strong` is coded as non-necessity (notNec, ¬□p), `weak` as impossibility (impos, ¬◇p), and `weak necessity` as notWeakNec (only 1 cell in the whole dataset, Dutch *moet niet*, judgment 0).
2. **Base force of the modal.** First the forces accepted for the same expression in positive contexts with the same flavor; if that cell is missing, its forces in positive contexts across all flavors. Strong and weak necessity count as necessity (NEC), weak as possibility (POS). Both is MIXED; no positive data at all is NONE. The `base_source` column says which was used.
3. **Inferred scope.**
   - NEC + notNec → NEG>NEC (negation over necessity: 'need not')
   - NEC + impos → NEC>NEG (necessity over negation: 'must not')
   - POS + impos → NEG>POS (negation over possibility: 'cannot')
   - POS + notNec → POS>NEG (possibility over negation: 'may not')
4. **Lexical negation.** Where the annotator gives `syntactically_negated = no` (negation is not a separate word), the cell is coded LEXICAL and scope is not split, e.g. Basque *ezin*, Russian *nel'zya*, Thai *harm*, Turkish *-ama-(z)*.
5. **Underivable scope.** Base force MIXED or NONE is coded UNDETERMINED, with the reason.
6. **Annotated position.** The raw `syntactically_negated` is normalized: high→above, low/below→below, yes→overt (negation present, no position given), no→none, low/high→both, empty→missing.
7. **Conflict flag.** Only for judgment-1 cells: inferred NEG>X with the annotator writing below, or inferred X>NEG with the annotator writing above, is a conflict. A judgment-0 cell says the form cannot have that scope, so it is not compared with the form's annotated position. (The first version included judgment-0 cells and flagged 7 too many; see the review below.)

Judgment-0 cells are coded too; they mean "this form cannot express this scope".

## Results overview

| Inferred scope | Judgment 1 | Judgment 0 | Languages (judgment 1) | Forms (judgment 1) |
|---|---|---|---|---|
| NEG>POS | 66 | 3 | 18 | 41 |
| NEG>NEC | 64 | 8 | 18 | 43 |
| POS>NEG | 29 | 1 | 17 | 23 |
| NEC>NEG | 17 | 4 | 12 | 16 |
| LEXICAL | 20 | 6 | 9 | 12 |
| UNDETERMINED | 95 | 7 | — | — |

Cells with a derivable scope: 176 + 16 = 192 (judgment 1 / 0), plus 26 with lexical negation.

## Cells whose scope cannot be derived (102)

- **No positive data (85 cells: 80 judgment 1, 5 judgment 0).** These expressions were tested only in negative contexts, mostly Mapudungun arn, Korean kor, Dutch nld, Persian pes (8 each), Igbo ibo, Telugu tel and Kiitharaka thk (7 each). Remedy: ask for these expressions' force in positive contexts, or set the base force by hand from the source notes.
- **Mixed positive force (17 cells: 15 judgment 1, 2 judgment 0).** Greek *mpori* and *prepi* (5 each), Dutch *kan/kunnen* and *zou ... kunnen*, Basque *V + potential izan*, Japanese *hazu*, Vietnamese *có thể*, Cantonese *jinggoi*. These are variable-force modals themselves (see Staniszewski 2021) and have to be judged sentence by sentence.

Note: 109 cells have no positive data in all; 24 of them have lexical negation and are coded LEXICAL by rule 4.

## Conflicts with the annotated position, reviewed one by one (53 → 46)

The first version flagged 53 conflicts. After looking at each form, its notes and the annotated value (details in `data/conflict_review.csv`, classification code in `scripts/conflict_review.py`), none shows the meaning-under-negation column or the inferred scope to be wrong. The conflicts fall into six classes:

| Class | Cells | Languages | What it is | Examples |
|---|---|---|---|---|
| A coding rule error | 7 | nld, pes, rus, tur | Judgment-0 cells should not be compared | rus *vozmožno net* (judgment 0) |
| B linear or morphological order | 21 | jpn, tur, nld, kor, pes | Suffixal negation on the verb, V2 *niet*, negation on the embedded verb, marked high/low by order rather than hierarchy | tur *lazım değil* ('need not', *değil* after, marked low); jpn *negation + temo ii* ('may not', negation first, marked high) |
| C whole language inverted | 10 | yue | Cantonese annotations are the reverse of both order and meaning | *m hoji* ('cannot', negation first) marked low; *jau honang m* ('may not', negation after) marked high |
| D surface high, semantically low | 10 | rus, spa, tgl, khm, pes, hin | Negation is above the modal on the surface, but the meaning has the modal above. This is the phenomenon under study | rus *ne dolžen*, spa *no deber*, tgl *hindi dapat*, khm *mən treuh*, pes *na-bayad* all mean 'should not / must not'; hin *nahi ... sakta* and pes *ne-...-tavan* read 'may not' |
| E genuine ambiguity | 2 | nld | The notes say negation is above only when *moet* is stressed; the annotation gives the default reading | nld *moet niet* |
| F annotator unsure | 3 | aka | The notes say "the scope of negation is not visible", against the accepted judgment | aka *ɛnsɛsɛ* |

Conclusion: `syntactically_negated` records surface position, and languages are annotated differently, so it cannot be used as semantic scope. One rule changed: conflicts are computed only for judgment-1 cells (53 → 46). No inferred scope changed, so the full H1–H3 figures are unchanged.

Class D is itself a new lead: 5 necessity modals (Russian, Spanish, Tagalog, Khmer, Persian) have negation first and read 'should not / must not', exactly the positive-polarity necessity modals of Iatridou & Zeijlstra (2013); 2 possibility modals (Hindi, Persian) have negation first yet read 'may not'.

## One form, two scopes

3 forms give opposite scopes in different flavors: Hindi *nahi ... sakte hai* (NEG>POS and POS>NEG), Khmer *mən treuh* and Persian *na-bayad* (NEG>NEC and NEC>NEG). By expression there are 14, which shows that scope has to be coded at the level of the form, not the lexical item.

## Checking the three working hypotheses

**H1: possibility modals are mostly under negation.** Holds. NEG>POS 66 cells (41 forms, 18 languages) against POS>NEG 29 (23 forms, 17 languages). By language, 13 languages have more NEG>POS than POS>NEG, 3 are tied, and 3 go the other way.

**H2: possibility over negation is mostly epistemic.** Holds, and also for necessity. Epistemic modals are 17/29 of POS>NEG (14 languages) but only 13/66 of NEG>POS. Likewise for necessity: 7/17 of NEC>NEG, 8/64 of NEG>NEC. This fits Hacquard's (2010) claim that epistemic modals sit high.

**H3: modals that allow a weak-necessity reading scope over negation more easily.** Same direction, weak evidence. Of the 16 NEC>NEG forms, 10 can also express weak necessity in positive contexts (e.g. *zou niet moeten*, *no deber*, *beki + negation*), against 17 of the 43 NEG>NEC forms. On the other hand, deontic necessity is mostly under negation (NEG>NEC 24 vs NEC>NEG 7), and teleological necessity almost always (22 vs 1). So "necessity modals are positive polarity items" (Iatridou & Zeijlstra 2013) is not a general rule in this dataset; it looks more like a property of weak and epistemic necessity.

## Rechecking without the conflict cells

Without the 46 conflict cells the conclusions keep their direction, and H2 gets stronger:

| Hypothesis | All cells | Without conflicts |
|---|---|---|
| H1: NEG>POS vs POS>NEG (cells) | 66 vs 29 | 49 vs 19 |
| H1: languages (more, tied, fewer) | 13, 3, 3 | 11, 3, 1 |
| H2: epistemic among POS>NEG | 17/29 | 14/19 |
| H2: epistemic among NEG>POS | 13/66 | 10/49 |
| H2: epistemic among NEC>NEG | 7/17 | 7/12 |
| H2: epistemic among NEG>NEC | 8/64 | 3/50 |
| H3: NEC>NEG forms that can express weak necessity | 10/16 | 7/11 |
| H3: NEG>NEC forms that can express weak necessity | 17/43 | 14/35 |
| Deontic necessity NEG>NEC vs NEC>NEG | 24 vs 7 | 21 vs 3 |

## Limitations

- Each language has only one consultant and few cells, so the figures above show direction only.
- The source data give evidence IDs but no example sentences; the inferred scope rests on the combination of base force and meaning under negation, not on a sentence-by-sentence check.
- For the same reason the conflict review relies on forms, notes and the known word order of each language; classes D, E and F (15 cells) are still worth taking back to the original evidence or to the consultants. The 102 underivable cells were not handled here (see research plan section 10 for the later supplement).
