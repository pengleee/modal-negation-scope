import ModalNegationScope.Data

/-!
# Three working hypotheses, as counts over the recoded cells

The hypotheses are tendencies, not laws: each has counterexamples in the data, so each is stated
as the counts that support it, checked by the kernel, not as a universal statement. Every count is
also given for the cells left after removing the 46 whose annotated position conflicts with the
derived scope, to show that the tendency does not rest on them.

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

theorem clean_length : clean.length = 320 - 46 := by decide +kernel

/-- The number of distinct forms among the cells, in `cs`, satisfying `P`. -/
def formCount (cs : List Cell) (P : Cell → Bool) : Nat :=
  ((cs.filter P).map (·.formId)).dedup.length

/-- The number of languages in which, among `cs`, more cells satisfy `P` than `Q`. -/
def langsMore (cs : List Cell) (P Q : Cell → Bool) : Nat :=
  Lang.all.countP fun l =>
    count cs (fun c => c.lang == l && Q c) < count cs (fun c => c.lang == l && P c)

/-! ### H1: possibility under negation -/

/-- Accepted possibility cells: 66 with negation over the modal (*cannot*), 29 with the modal
over negation (*may not*). -/
theorem h1_cells :
    count cells (Cell.Is .existential .negOver) = 66 ∧
    count cells (Cell.Is .existential .modalOver) = 29 := by
  decide +kernel

/-- In 13 of the 23 languages the possibility modals are more often under negation, in 3 more
often over it. -/
theorem h1_langs :
    langsMore cells (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 13 ∧
    langsMore cells (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 3 := by
  decide +kernel

theorem h1_clean :
    count clean (Cell.Is .existential .negOver) = 49 ∧
    count clean (Cell.Is .existential .modalOver) = 19 ∧
    langsMore clean (Cell.Is .existential .negOver) (Cell.Is .existential .modalOver) = 11 ∧
    langsMore clean (Cell.Is .existential .modalOver) (Cell.Is .existential .negOver) = 1 := by
  decide +kernel

/-! ### H2: epistemic modals over negation -/

/-- Whether a cell is epistemic. -/
def Cell.epistemic (c : Cell) : Bool := c.flavor == .epistemic

/-- Possibility: 17 of the 29 cells over negation are epistemic, 13 of the 66 under it. -/
theorem h2_possibility :
    count cells (fun c => c.Is .existential .modalOver && c.epistemic) = 17 ∧
    count cells (fun c => c.Is .existential .negOver && c.epistemic) = 13 := by
  decide +kernel

/-- Necessity: 7 of the 17 cells over negation are epistemic, 8 of the 64 under it. -/
theorem h2_necessity :
    count cells (Cell.Is .universal .modalOver) = 17 ∧
    count cells (Cell.Is .universal .negOver) = 64 ∧
    count cells (fun c => c.Is .universal .modalOver && c.epistemic) = 7 ∧
    count cells (fun c => c.Is .universal .negOver && c.epistemic) = 8 := by
  decide +kernel

theorem h2_clean :
    count clean (fun c => c.Is .existential .modalOver && c.epistemic) = 14 ∧
    count clean (fun c => c.Is .existential .negOver && c.epistemic) = 10 ∧
    count clean (fun c => c.Is .universal .modalOver && c.epistemic) = 7 ∧
    count clean (Cell.Is .universal .modalOver) = 12 ∧
    count clean (fun c => c.Is .universal .negOver && c.epistemic) = 3 ∧
    count clean (Cell.Is .universal .negOver) = 50 := by
  decide +kernel

/-! ### H3: weak necessity over negation -/

/-- Forms: 10 of the 16 necessity forms over negation also express weak necessity in positive
contexts, 17 of the 43 under it. -/
theorem h3_forms :
    formCount cells (fun c => c.Is .universal .modalOver && c.weakNec) = 10 ∧
    formCount cells (Cell.Is .universal .modalOver) = 16 ∧
    formCount cells (fun c => c.Is .universal .negOver && c.weakNec) = 17 ∧
    formCount cells (Cell.Is .universal .negOver) = 43 := by
  decide +kernel

/-- The counterweight to H3: deontic necessity is mostly under negation, 24 cells to 7. -/
theorem h3_deontic :
    count cells (fun c => c.Is .universal .negOver && c.flavor == .deontic) = 24 ∧
    count cells (fun c => c.Is .universal .modalOver && c.flavor == .deontic) = 7 := by
  decide +kernel

theorem h3_clean :
    formCount clean (fun c => c.Is .universal .modalOver && c.weakNec) = 7 ∧
    formCount clean (Cell.Is .universal .modalOver) = 11 ∧
    formCount clean (fun c => c.Is .universal .negOver && c.weakNec) = 14 ∧
    formCount clean (Cell.Is .universal .negOver) = 35 := by
  decide +kernel

end ModalNegationScope
