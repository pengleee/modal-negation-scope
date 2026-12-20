import ModalNegationScope.Data

/-!
# Three working hypotheses, as counts over the recoded cells

The hypotheses are tendencies, not laws: each has counterexamples in the data, so each is stated
as the counts that support it, checked by the kernel, not as a universal statement. Every count is
also given for the cells left after removing the 50 whose annotated position conflicts with the
derived scope, to show that the tendency does not rest on them. The last section counts again
with the supplement of `Data.lean` applied at each confidence level.

* H1: possibility modals take scope under negation more often than over it.
* H2: a modal over negation is more often epistemic than a modal under negation.
* H3: necessity modals over negation more often also express weak necessity.
-/

namespace ModalNegationScope

/-- Whether an accepted cell has force `q` and scope `s`. -/
def Cell.Is (q : QuantificationalForce) (s : Scope) (c : Cell) : Bool :=
  c.accepted && c.scope? == some (q, s)

/-- The number of cells, among `cs`, satisfying `P`. -/
def count (cs : List Cell) (P : Cell → Bool) : Nat := cs.countP P

/-- The cells whose annotated position does not conflict with the derived scope. -/
def clean : List Cell := cells.filter (!·.conflict)

theorem clean_length : clean.length = 320 - 50 := by decide +kernel

/-- The number of distinct forms among the cells, in `cs`, satisfying `P`. -/
def formCount (cs : List Cell) (P : Cell → Bool) : Nat :=
  ((cs.filter P).map (·.formId)).dedup.length

/-- The number of languages in which, among `cs`, more cells satisfy `P` than `Q`. -/
def langsMore (cs : List Cell) (P Q : Cell → Bool) : Nat :=
  Lang.all.countP fun l =>
    count cs (fun c => c.lang == l && Q c) < count cs (fun c => c.lang == l && P c)

/-! ### H1: possibility under negation -/

/-- Accepted possibility cells: 74 with negation over the modal (*cannot*), 30 with the modal
over negation (*may not*). -/
theorem h1_cells :
    count cells (Cell.Is .existential .negOver) = 74 ∧
    count cells (Cell.Is .existential .modalOver) = 30 := by
  decide +kernel

/-- In 14 of the 23 languages the possibility modals are more often under negation, in 2 more
often over it. -/
theorem h1_langs :
    langsMore cells (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 14 ∧
    langsMore cells (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 2 := by
  decide +kernel

theorem h1_clean :
    count clean (Cell.Is .existential .negOver) = 56 ∧
    count clean (Cell.Is .existential .modalOver) = 19 ∧
    langsMore clean (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 13 ∧
    langsMore clean (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 1 := by
  decide +kernel

/-! ### H2: epistemic modals over negation -/

/-- Whether a cell is epistemic. -/
def Cell.epistemic (c : Cell) : Bool := c.flavor == .epistemic

/-- Possibility: 17 of the 30 cells over negation are epistemic, 14 of the 74 under it. -/
theorem h2_possibility :
    count cells (fun c => c.Is .existential .modalOver && c.epistemic) = 17 ∧
    count cells (fun c => c.Is .existential .negOver && c.epistemic) = 14 := by
  decide +kernel

/-- Necessity: 7 of the 22 cells over negation are epistemic, 8 of the 65 under it. -/
theorem h2_necessity :
    count cells (Cell.Is .universal .modalOver) = 22 ∧
    count cells (Cell.Is .universal .negOver) = 65 ∧
    count cells (fun c => c.Is .universal .modalOver && c.epistemic) = 7 ∧
    count cells (fun c => c.Is .universal .negOver && c.epistemic) = 8 := by
  decide +kernel

theorem h2_clean :
    count clean (fun c => c.Is .existential .modalOver && c.epistemic) = 14 ∧
    count clean (fun c => c.Is .existential .negOver && c.epistemic) = 10 ∧
    count clean (fun c => c.Is .universal .modalOver && c.epistemic) = 7 ∧
    count clean (Cell.Is .universal .modalOver) = 15 ∧
    count clean (fun c => c.Is .universal .negOver && c.epistemic) = 3 ∧
    count clean (Cell.Is .universal .negOver) = 51 := by
  decide +kernel

/-! ### H3: weak necessity over negation -/

/-- Forms: 12 of the 18 necessity forms over negation also express weak necessity in positive
contexts, 18 of the 44 under it. -/
theorem h3_forms :
    formCount cells (fun c => c.Is .universal .modalOver && c.weakNec) = 12 ∧
    formCount cells (Cell.Is .universal .modalOver) = 18 ∧
    formCount cells (fun c => c.Is .universal .negOver && c.weakNec) = 18 ∧
    formCount cells (Cell.Is .universal .negOver) = 44 := by
  decide +kernel

/-- The counterweight to H3: deontic necessity is mostly under negation, 24 cells to 8. -/
theorem h3_deontic :
    count cells (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 24 ∧
    count cells (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 8 := by
  decide +kernel

theorem h3_clean :
    formCount clean (fun c => c.Is .universal .modalOver && c.weakNec) = 8 ∧
    formCount clean (Cell.Is .universal .modalOver) = 12 ∧
    formCount clean (fun c => c.Is .universal .negOver && c.weakNec) = 15 ∧
    formCount clean (Cell.Is .universal .negOver) = 36 := by
  decide +kernel

/-! ### With the supplement

`cellsAt k` applies the supplement of `Data.lean` up to confidence `k` (1 high, 2 medium, 3 low);
`cleanAt k` then drops the cells whose annotated position conflicts with the scope. H3 counts
only forms whose weak necessity is known (`wnKnown`): a form filled in from a gloss alone has it
unknown. -/

/-- The cells with the supplement applied up to confidence `k`. -/
def cellsAt (k : Nat) : List Cell := cells.map (Cell.withSupp k)

/-- Those cells, without the ones whose annotated position conflicts with the scope. -/
def cleanAt (k : Nat) : List Cell := (cellsAt k).filter (!·.conflict)

/-- Supplement up to high confidence, all cells: H1 85 to 33, H2 20/33 and 7/24 epistemic over negation against 14/85
and 12/92 under it, H3 13/19 against 20/51 forms with weak necessity. -/
theorem supp_high :
    count (cellsAt 1) (Cell.Is .existential .negOver) = 85 ∧
    count (cellsAt 1) (Cell.Is .existential .modalOver) = 33 ∧
    langsMore (cellsAt 1) (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 17 ∧
    langsMore (cellsAt 1) (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 3 ∧
    count (cellsAt 1) (fun c => c.Is .existential .modalOver && c.epistemic) = 20 ∧
    count (cellsAt 1) (fun c => c.Is .existential .negOver && c.epistemic) = 14 ∧
    count (cellsAt 1) (Cell.Is .universal .modalOver) = 24 ∧
    count (cellsAt 1) (fun c => c.Is .universal .modalOver && c.epistemic) = 7 ∧
    count (cellsAt 1) (Cell.Is .universal .negOver) = 92 ∧
    count (cellsAt 1) (fun c => c.Is .universal .negOver && c.epistemic) = 12 ∧
    formCount (cellsAt 1) (fun c => c.Is .universal .modalOver && c.wnKnown && c.weakNec) = 13 ∧
    formCount (cellsAt 1) (fun c => c.Is .universal .modalOver && c.wnKnown) = 19 ∧
    formCount (cellsAt 1) (fun c => c.Is .universal .negOver && c.wnKnown && c.weakNec) = 20 ∧
    formCount (cellsAt 1) (fun c => c.Is .universal .negOver && c.wnKnown) = 51 ∧
    count (cellsAt 1) (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 33 ∧
    count (cellsAt 1) (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 9 := by
  decide +kernel

/-- Supplement up to high confidence, conflicts removed: H1 65 to 22, H2 17/22 and 7/17 epistemic over negation against 10/65
and 6/77 under it, H3 9/13 against 17/43 forms with weak necessity. -/
theorem supp_high_clean :
    count (cleanAt 1) (Cell.Is .existential .negOver) = 65 ∧
    count (cleanAt 1) (Cell.Is .existential .modalOver) = 22 ∧
    langsMore (cleanAt 1) (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 17 ∧
    langsMore (cleanAt 1) (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 2 ∧
    count (cleanAt 1) (fun c => c.Is .existential .modalOver && c.epistemic) = 17 ∧
    count (cleanAt 1) (fun c => c.Is .existential .negOver && c.epistemic) = 10 ∧
    count (cleanAt 1) (Cell.Is .universal .modalOver) = 17 ∧
    count (cleanAt 1) (fun c => c.Is .universal .modalOver && c.epistemic) = 7 ∧
    count (cleanAt 1) (Cell.Is .universal .negOver) = 77 ∧
    count (cleanAt 1) (fun c => c.Is .universal .negOver && c.epistemic) = 6 ∧
    formCount (cleanAt 1) (fun c => c.Is .universal .modalOver && c.wnKnown && c.weakNec) = 9 ∧
    formCount (cleanAt 1) (fun c => c.Is .universal .modalOver && c.wnKnown) = 13 ∧
    formCount (cleanAt 1) (fun c => c.Is .universal .negOver && c.wnKnown && c.weakNec) = 17 ∧
    formCount (cleanAt 1) (fun c => c.Is .universal .negOver && c.wnKnown) = 43 ∧
    count (cleanAt 1) (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 30 ∧
    count (cleanAt 1) (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 4 := by
  decide +kernel

theorem cleanAt_1_length : (cleanAt 1).length = 320 - 53 := by decide +kernel

/-- Supplement up to medium confidence, all cells: H1 91 to 37, H2 24/37 and 9/27 epistemic over negation against 17/91
and 14/97 under it, H3 14/20 against 21/52 forms with weak necessity. -/
theorem supp_med :
    count (cellsAt 2) (Cell.Is .existential .negOver) = 91 ∧
    count (cellsAt 2) (Cell.Is .existential .modalOver) = 37 ∧
    langsMore (cellsAt 2) (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 17 ∧
    langsMore (cellsAt 2) (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 2 ∧
    count (cellsAt 2) (fun c => c.Is .existential .modalOver && c.epistemic) = 24 ∧
    count (cellsAt 2) (fun c => c.Is .existential .negOver && c.epistemic) = 17 ∧
    count (cellsAt 2) (Cell.Is .universal .modalOver) = 27 ∧
    count (cellsAt 2) (fun c => c.Is .universal .modalOver && c.epistemic) = 9 ∧
    count (cellsAt 2) (Cell.Is .universal .negOver) = 97 ∧
    count (cellsAt 2) (fun c => c.Is .universal .negOver && c.epistemic) = 14 ∧
    formCount (cellsAt 2) (fun c => c.Is .universal .modalOver && c.wnKnown && c.weakNec) = 14 ∧
    formCount (cellsAt 2) (fun c => c.Is .universal .modalOver && c.wnKnown) = 20 ∧
    formCount (cellsAt 2) (fun c => c.Is .universal .negOver && c.wnKnown && c.weakNec) = 21 ∧
    formCount (cellsAt 2) (fun c => c.Is .universal .negOver && c.wnKnown) = 52 ∧
    count (cellsAt 2) (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 34 ∧
    count (cellsAt 2) (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 9 := by
  decide +kernel

/-- Supplement up to medium confidence, conflicts removed: H1 70 to 26, H2 21/26 and 8/19 epistemic over negation against 13/70
and 8/82 under it, H3 10/14 against 18/44 forms with weak necessity. -/
theorem supp_med_clean :
    count (cleanAt 2) (Cell.Is .existential .negOver) = 70 ∧
    count (cleanAt 2) (Cell.Is .existential .modalOver) = 26 ∧
    langsMore (cleanAt 2) (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 16 ∧
    langsMore (cleanAt 2) (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 2 ∧
    count (cleanAt 2) (fun c => c.Is .existential .modalOver && c.epistemic) = 21 ∧
    count (cleanAt 2) (fun c => c.Is .existential .negOver && c.epistemic) = 13 ∧
    count (cleanAt 2) (Cell.Is .universal .modalOver) = 19 ∧
    count (cleanAt 2) (fun c => c.Is .universal .modalOver && c.epistemic) = 8 ∧
    count (cleanAt 2) (Cell.Is .universal .negOver) = 82 ∧
    count (cleanAt 2) (fun c => c.Is .universal .negOver && c.epistemic) = 8 ∧
    formCount (cleanAt 2) (fun c => c.Is .universal .modalOver && c.wnKnown && c.weakNec) = 10 ∧
    formCount (cleanAt 2) (fun c => c.Is .universal .modalOver && c.wnKnown) = 14 ∧
    formCount (cleanAt 2) (fun c => c.Is .universal .negOver && c.wnKnown && c.weakNec) = 18 ∧
    formCount (cleanAt 2) (fun c => c.Is .universal .negOver && c.wnKnown) = 44 ∧
    count (cleanAt 2) (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 31 ∧
    count (cleanAt 2) (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 4 := by
  decide +kernel

theorem cleanAt_2_length : (cleanAt 2).length = 320 - 55 := by decide +kernel

/-- Supplement up to all confidence, all cells: H1 93 to 37, H2 24/37 and 9/27 epistemic over negation against 19/93
and 15/100 under it, H3 14/20 against 23/54 forms with weak necessity. -/
theorem supp_all :
    count (cellsAt 3) (Cell.Is .existential .negOver) = 93 ∧
    count (cellsAt 3) (Cell.Is .existential .modalOver) = 37 ∧
    langsMore (cellsAt 3) (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 17 ∧
    langsMore (cellsAt 3) (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 1 ∧
    count (cellsAt 3) (fun c => c.Is .existential .modalOver && c.epistemic) = 24 ∧
    count (cellsAt 3) (fun c => c.Is .existential .negOver && c.epistemic) = 19 ∧
    count (cellsAt 3) (Cell.Is .universal .modalOver) = 27 ∧
    count (cellsAt 3) (fun c => c.Is .universal .modalOver && c.epistemic) = 9 ∧
    count (cellsAt 3) (Cell.Is .universal .negOver) = 100 ∧
    count (cellsAt 3) (fun c => c.Is .universal .negOver && c.epistemic) = 15 ∧
    formCount (cellsAt 3) (fun c => c.Is .universal .modalOver && c.wnKnown && c.weakNec) = 14 ∧
    formCount (cellsAt 3) (fun c => c.Is .universal .modalOver && c.wnKnown) = 20 ∧
    formCount (cellsAt 3) (fun c => c.Is .universal .negOver && c.wnKnown && c.weakNec) = 23 ∧
    formCount (cellsAt 3) (fun c => c.Is .universal .negOver && c.wnKnown) = 54 ∧
    count (cellsAt 3) (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 34 ∧
    count (cellsAt 3) (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 9 := by
  decide +kernel

/-- Supplement up to all confidence, conflicts removed: H1 71 to 26, H2 21/26 and 8/19 epistemic over negation against 14/71
and 9/84 under it, H3 10/14 against 20/46 forms with weak necessity. -/
theorem supp_all_clean :
    count (cleanAt 3) (Cell.Is .existential .negOver) = 71 ∧
    count (cleanAt 3) (Cell.Is .existential .modalOver) = 26 ∧
    langsMore (cleanAt 3) (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 16 ∧
    langsMore (cleanAt 3) (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 2 ∧
    count (cleanAt 3) (fun c => c.Is .existential .modalOver && c.epistemic) = 21 ∧
    count (cleanAt 3) (fun c => c.Is .existential .negOver && c.epistemic) = 14 ∧
    count (cleanAt 3) (Cell.Is .universal .modalOver) = 19 ∧
    count (cleanAt 3) (fun c => c.Is .universal .modalOver && c.epistemic) = 8 ∧
    count (cleanAt 3) (Cell.Is .universal .negOver) = 84 ∧
    count (cleanAt 3) (fun c => c.Is .universal .negOver && c.epistemic) = 9 ∧
    formCount (cleanAt 3) (fun c => c.Is .universal .modalOver && c.wnKnown && c.weakNec) = 10 ∧
    formCount (cleanAt 3) (fun c => c.Is .universal .modalOver && c.wnKnown) = 14 ∧
    formCount (cleanAt 3) (fun c => c.Is .universal .negOver && c.wnKnown && c.weakNec) = 20 ∧
    formCount (cleanAt 3) (fun c => c.Is .universal .negOver && c.wnKnown) = 46 ∧
    count (cleanAt 3) (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 31 ∧
    count (cleanAt 3) (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 4 := by
  decide +kernel

theorem cleanAt_3_length : (cleanAt 3).length = 320 - 57 := by decide +kernel


end ModalNegationScope
