import ModalNegationScope.Data

/-!
# Positive polarity and variable force: negation that precedes a modal and scopes under it

In thirteen accepted cells of the dataset negation comes before the modal, yet the accepted
reading puts the modal over negation: Russian *ne dolžen*, Spanish *no deber*, Tagalog
*hindi dapat*, Khmer *mən treuh*, Greek *den prepi* and Persian *na-bayad* 'must not', Persian
*ne-…-tavan* 'might not', Hindi *nahi … sakta* and Russian *ne možet* 'may not' (class D of
`data/conflict_review.csv`). Seven of the thirteen are in a form and flavor that also accept the
other reading, so they are scope ambiguity, not inversion; six are not. This file gives two accounts of
them and proves what each derives.

* **Positive polarity** [iatridou-zeijlstra-2013], [homer-2015]: the modal may not be read in the
  scope of a clausemate negation, so it is read over the negation that precedes it.
* **Variable force**: the modal keeps its surface scope under negation but has the dual force
  there, `¬◇p` in place of `□¬p`.

By `Scope.denote_negOver_eq` the two give the same proposition for every negated sentence
(`ppi_eq_varForce`), so the negated cell they are meant for cannot tell them apart. They differ in
what else they predict: variable force at the surface scope makes both negated readings available
(`varForce_surface_both`), while a positive polarity modal has exactly one. The Russian cells
decide between them: *ne dolžen* is accepted as 'must not' and rejected as 'need not'.

Scope is assigned by one of two theories. Under `ScopeTheory.surface` a modal of no polarity takes
the scope its surface order gives it; under `ScopeTheory.free` it can take either. Under the
surface theory a modal that follows negation is read over it only if it is a positive polarity
item (`only_ppi_inverts`), and every polarity gives exactly one scope (`licenses_surface_unique`),
so a form accepted with both negated readings in one flavor refutes the surface theory.

## Main definitions

* `ScopeTheory`: surface scope or free scope for a modal of no polarity.
* `ModalPolarity`: neutral, positive polarity, negative polarity.
* `ModalPolarity.Licenses t surf π s`: whether, under theory `t`, a modal of polarity `π` whose
  surface scope is `surf` can be read in scope `s`.
* `ModalNegationScope.Entry`: a lexical hypothesis for one negated form, its force, its surface
  scope and its polarity in each flavor it is claimed for; `Entry.fits` checks it against every
  judged cell of the form in those flavors.

## Main statements

* `ModalPolarity.ppi_universal`: a positive polarity necessity modal with negation means
  impossibility, `□¬p`, wherever negation stands.
* `ModalPolarity.only_ppi_inverts`: under the surface theory, a modal that follows negation is
  read over it only if it is a positive polarity item.
* `ModalPolarity.ppi_eq_varForce`: a modal of force `q` over negation is the dual-force modal
  under negation.
* `ModalPolarity.varForce_surface_both`: a variable-force modal at its surface scope under
  negation has both negated readings.
* `ModalNegationScope.dCells_ppi`, `dCells_varForce`: both accounts derive every class D cell.
* `ModalNegationScope.entries_fit_free`, `entries_fit_surface`: the nine lexical entries match
  every judged cell of their forms under free scope, and five of them under surface scope.
* `ModalNegationScope.dCells_ambiguous`: seven of the thirteen class D cells are in a form and
  flavor accepted with both readings.
* `ModalNegationScope.rus_varForce_overgenerates`: variable force at the surface scope predicts
  the rejected Russian 'need not' reading.
* `ModalNegationScope.ambiguous_refutes_surface`: nine form-flavor pairs are accepted with both
  negated readings, which no polarity derives under the surface theory.

## References

* [iatridou-zeijlstra-2013] Sabine Iatridou and Hedde Zeijlstra, Negation, polarity, and deontic
  modals, *Linguistic Inquiry* 44(4), 2013, 529–568.
* [homer-2015] Vincent Homer, Neg-raising and positive polarity: the view from modals,
  *Semantics and Pragmatics* 8(4), 2015, 1–88.
-/

open Filter

variable {W : Type*}

/-- How a theory assigns scope to a modal of no polarity relative to a clausemate negation. -/
inductive ScopeTheory where
  /-- The modal takes the scope its surface order gives it. -/
  | surface
  /-- The modal can take either scope. -/
  | free
  deriving DecidableEq, Repr

/-- How a modal stands to a clausemate negation. -/
inductive ModalPolarity where
  /-- No restriction of its own. -/
  | neutral
  /-- Positive polarity: not read in the scope of a clausemate negation (English *must*). -/
  | ppi
  /-- Negative polarity: read only in the scope of negation (English *need*). -/
  | npi
  deriving DecidableEq, Repr

namespace ModalPolarity

/-- The three polarities. -/
def all : List ModalPolarity := [neutral, ppi, npi]

theorem mem_all (π : ModalPolarity) : π ∈ all := by cases π <;> decide

/-- Whether, under theory `t`, a modal of polarity `π` whose surface scope relative to negation is
`surf` can be read in scope `s`. -/
def Licenses (t : ScopeTheory) (surf : Scope) : ModalPolarity → Scope → Bool
  | neutral, s => match t with
    | .surface => s == surf
    | .free => true
  | ppi, s => s == .modalOver
  | npi, s => s == .negOver

@[simp] theorem licenses_ppi {t : ScopeTheory} {surf s : Scope} :
    Licenses t surf ppi s = true ↔ s = .modalOver := by
  cases s <;> simp [Licenses]

@[simp] theorem licenses_npi {t : ScopeTheory} {surf s : Scope} :
    Licenses t surf npi s = true ↔ s = .negOver := by
  cases s <;> simp [Licenses]

/-- Under the surface theory, a modal that follows negation is read over it only if it is a
positive polarity item. -/
theorem only_ppi_inverts (π : ModalPolarity) :
    Licenses .surface .negOver π .modalOver = true ↔ π = ppi := by
  cases π <;> decide

/-- Under the surface theory every polarity gives exactly one scope. -/
theorem licenses_surface_unique (surf : Scope) (π : ModalPolarity) {s₁ s₂ : Scope}
    (h₁ : Licenses .surface surf π s₁ = true) (h₂ : Licenses .surface surf π s₂ = true) :
    s₁ = s₂ := by
  cases π <;> cases surf <;> cases s₁ <;> cases s₂ <;> simp_all [Licenses]

variable (N : W → Filter W) (p : Set W)

/-- A positive polarity modal means what it means over negation, wherever negation stands. -/
theorem denote_of_licenses_ppi {t : ScopeTheory} {surf s : Scope} (q : QuantificationalForce)
    (h : Licenses t surf ppi s = true) : Scope.denote N p q s = Scope.denote N p q .modalOver := by
  rw [licenses_ppi.1 h]

/-- A positive polarity necessity modal with negation means impossibility, `□¬p`: *must not*. -/
theorem ppi_universal {t : ScopeTheory} {surf s : Scope} (h : Licenses t surf ppi s = true) :
    Scope.denote N p .universal s = NegMeaning.impos.denote N p := by
  rw [licenses_ppi.1 h]
  exact Scope.denote_ofReading N p .universal .impos

/-- A positive polarity possibility modal with negation means non-necessity, `◇¬p`:
*might not*. -/
theorem ppi_existential {t : ScopeTheory} {surf s : Scope} (h : Licenses t surf ppi s = true) :
    Scope.denote N p .existential s = NegMeaning.notNec.denote N p := by
  rw [licenses_ppi.1 h]
  exact Scope.denote_ofReading N p .existential .notNec

/-- A negative polarity necessity modal with negation means non-necessity: *need not*. -/
theorem npi_universal {t : ScopeTheory} {surf s : Scope} (h : Licenses t surf npi s = true) :
    Scope.denote N p .universal s = NegMeaning.notNec.denote N p := by
  rw [licenses_npi.1 h]
  exact Scope.denote_ofReading N p .universal .notNec

/-- A modal of force `q` over negation is the modal of the dual force under negation, so a
positive polarity analysis and a variable-force analysis that keeps the surface scope give every
negated sentence the same proposition. -/
theorem ppi_eq_varForce (q : QuantificationalForce) :
    Scope.denote N p q .modalOver = Scope.denote N p q.dual .negOver := by
  rw [Scope.denote_negOver_eq, QuantificationalForce.dual_dual]

/-- Every negated meaning comes from either scope, with one force or the other. -/
theorem exists_force_ofReading (m : NegMeaning) (s : Scope) :
    ∃ q, Scope.ofReading q m = s := by
  cases m <;> cases s
  exacts [⟨.universal, rfl⟩, ⟨.existential, rfl⟩, ⟨.existential, rfl⟩, ⟨.universal, rfl⟩]

/-- The dual force gives a negated meaning in the opposite scope. -/
theorem ofReading_dual_ne (q : QuantificationalForce) (m : NegMeaning) :
    Scope.ofReading q.dual m ≠ Scope.ofReading q m := by
  cases q <;> cases m <;> decide

/-- Whether, under theory `t`, a modal of polarity `π` and surface scope `surf` whose force can be
any of `qs` has the negated meaning `m`. -/
def VarLicenses (t : ScopeTheory) (surf : Scope) (π : ModalPolarity)
    (qs : List QuantificationalForce) (m : NegMeaning) : Bool :=
  qs.any fun q => π.Licenses t surf (Scope.ofReading q m)

/-- A variable-force modal at its surface scope under negation has both negated readings. -/
theorem varForce_surface_both (m : NegMeaning) :
    VarLicenses .surface .negOver neutral [.universal, .existential] m = true := by
  cases m <;> decide

/-- A positive polarity modal of fixed force has exactly one negated reading. -/
theorem ppi_reading_unique {t : ScopeTheory} {surf : Scope} (q : QuantificationalForce)
    {m₁ m₂ : NegMeaning} (h₁ : Licenses t surf ppi (Scope.ofReading q m₁) = true)
    (h₂ : Licenses t surf ppi (Scope.ofReading q m₂) = true) : m₁ = m₂ := by
  rw [licenses_ppi] at h₁ h₂
  cases q <;> cases m₁ <;> cases m₂ <;> simp_all [Scope.ofReading]

end ModalPolarity

namespace ModalNegationScope

open ModalPolarity

/-! ### The class D cells -/

/-- The class D cells of the conflict review: negation precedes the modal and the accepted
reading puts the modal over it. Identified by language, form, flavor and meaning. -/
def dKeys : List (Lang × String × ModalFlavor × Meaning) :=
  [(.hin, "nahi ... sakte/sakti/sakta hai", .circumstantial, .notNec),
   (.hin, "nahi ... sakte/sakti/sakta hai", .deontic, .notNec),
   (.hin, "nahi ... sakte/sakti/sakta hai", .epistemic, .notNec),
   (.hin, "nahi ... sakte/sakti/sakta hai", .teleological, .notNec),
   (.ell, "den prepi", .deontic, .impos),
   (.khm, "mən treuh", .deontic, .impos),
   (.pes, "ne- ... -tavan-", .epistemic, .notNec),
   (.pes, "na-bayad", .deontic, .impos),
   (.pes, "na-bayad", .teleological, .impos),
   (.rus, "ne možet", .circumstantial, .notNec),
   (.rus, "ne dolžen", .circumstantial, .impos),
   (.spa, "no deber", .deontic, .impos),
   (.tgl, "NEG dapat + V", .deontic, .impos)]

/-- Whether a cell is in class D. -/
def Cell.isD (c : Cell) : Bool :=
  dKeys.contains (c.lang, c.form, c.flavor, c.meaning)

/-- The class D cells. -/
def dCells : List Cell := cells.filter Cell.isD

/-- There are thirteen, all accepted, all flagged as conflicting with the annotated position, all with
the modal over negation; none has weak necessity in its meaning. -/
theorem dCells_spec :
    dCells.length = 13 ∧
    dCells.all (fun c => c.accepted && c.conflict && !c.lexical &&
      (c.scope?.map (·.2) == some .modalOver)) = true := by
  decide +kernel

/-- Seven of the thirteen are necessity modals read as *must not*; six are possibility modals
read as *may not* or *might not*. -/
theorem dCells_forces :
    (dCells.filter (fun c => c.scope? == some (.universal, .modalOver))).length = 7 ∧
    (dCells.filter (fun c => c.scope? == some (.existential, .modalOver))).length = 6 := by
  decide +kernel

/-- The surface scope does not give the accepted reading of any class D cell: negation precedes
the modal, and the reading needs the modal over negation. -/
theorem dCells_not_surface :
    dCells.all (fun c => match c.scope? with
      | some (q, _) => Scope.ofReading q c.meaning.toNeg != .negOver
      | none => false) = true := by
  decide +kernel

/-- Positive polarity derives every class D cell: under either theory, a positive polarity modal
following negation is read in the scope the cell's reading needs. -/
theorem dCells_ppi (t : ScopeTheory) :
    dCells.all (fun c => match c.scope? with
      | some (q, _) => ppi.Licenses t .negOver (Scope.ofReading q c.meaning.toNeg)
      | none => false) = true := by
  cases t <;> decide +kernel

/-- Variable force derives every class D cell too: with the dual of its positive force, the modal
gives the accepted reading at its surface scope, under negation. -/
theorem dCells_varForce :
    dCells.all (fun c => match c.scope? with
      | some (q, _) => Scope.ofReading q.dual c.meaning.toNeg == .negOver
      | none => false) = true := by
  decide +kernel

/-! ### Lexical entries for the class D forms -/

/-- A lexical hypothesis for one negated form: its language and spellings in the dataset, the
forces it can have (one, or both for a variable-force modal), the scope its surface order gives
negation, and its polarity in each flavor it is claimed for. Flavors not listed are not
claimed. -/
structure Entry where
  lang : Lang
  forms : List String
  forces : List QuantificationalForce
  surface : Scope
  polarity : List (ModalFlavor × ModalPolarity)

namespace Entry

/-- The polarity an entry gives a flavor, if it claims the flavor. -/
def pol? (e : Entry) (fl : ModalFlavor) : Option ModalPolarity :=
  (e.polarity.find? (·.1 == fl)).map (·.2)

/-- The cells an entry speaks for: its language and form, a flavor it claims, negation not
lexical. -/
def Covers (e : Entry) (c : Cell) : Bool :=
  c.lang == e.lang && e.forms.contains c.form && (e.pol? c.flavor).isSome && !c.lexical

/-- Whether, under theory `t`, an entry predicts the reading of a cell to be available. -/
def predicts (t : ScopeTheory) (e : Entry) (c : Cell) : Bool :=
  match e.pol? c.flavor with
  | some π => VarLicenses t e.surface π e.forces c.meaning.toNeg
  | none => false

/-- The judged cells an entry speaks for. -/
def cellsOf (e : Entry) : List Cell := cells.filter e.Covers

/-- Whether an entry matches every judged cell it speaks for: an accepted reading is predicted
and a rejected one is not. -/
def Fits (t : ScopeTheory) (e : Entry) : Bool :=
  e.cellsOf.all fun c => c.accepted == e.predicts t c

end Entry

/-- Russian *ne dolžen*: a positive polarity necessity modal in the circumstantial and
teleological flavors. The epistemic cell (*ne dolžen* rejected as 'must not') is not claimed. -/
def rusDolzhen : Entry :=
  ⟨.rus, ["ne dolžen"], [.universal], .negOver, [(.circumstantial, .ppi), (.teleological, .ppi)]⟩

/-- Spanish *no deber*: positive polarity in the deontic flavor. -/
def spaDeber : Entry := ⟨.spa, ["no deber"], [.universal], .negOver, [(.deontic, .ppi)]⟩

/-- Tagalog *hindi dapat*: positive polarity in the deontic flavor. -/
def tglDapat : Entry := ⟨.tgl, ["NEG dapat + V"], [.universal], .negOver, [(.deontic, .ppi)]⟩

/-- Khmer *mən treuh*: positive polarity in the deontic flavor, none in the circumstantial,
where it is accepted as 'need not'. -/
def khmTreuh : Entry :=
  ⟨.khm, ["mən treuh"], [.universal], .negOver, [(.deontic, .ppi), (.circumstantial, .neutral)]⟩

/-- Persian *ne-…-tavan*: positive polarity as an epistemic possibility modal ('might not'),
none as a root one ('cannot'). -/
def pesTavan : Entry :=
  ⟨.pes, ["ne- ... -tavan-", "ne-...-tavan-"], [.existential], .negOver,
    [(.epistemic, .ppi), (.circumstantial, .neutral), (.teleological, .neutral)]⟩

/-- Persian *na-bayad*: positive polarity in the deontic flavor; no polarity in the teleological,
where it has both readings; negative polarity in the circumstantial, where 'must not' is
rejected. -/
def pesBayad : Entry :=
  ⟨.pes, ["na-bayad"], [.universal], .negOver,
    [(.deontic, .ppi), (.teleological, .neutral), (.circumstantial, .npi)]⟩

/-- Hindi *nahi … sakta*: a possibility modal of no polarity, accepted with both readings in every
flavor. -/
def hinSakta : Entry :=
  ⟨.hin, ["nahi ... sakte/sakti/sakta hai"], [.existential], .negOver,
    [(.circumstantial, .neutral), (.deontic, .neutral), (.epistemic, .neutral),
     (.teleological, .neutral)]⟩

/-- Greek *den prepi* as a necessity modal of fixed force and no polarity, accepted with both
readings in the deontic and epistemic flavors. -/
def ellPrepiFixed : Entry :=
  ⟨.ell, ["den prepi"], [.universal], .negOver, [(.deontic, .neutral), (.epistemic, .neutral)]⟩

/-- Russian *ne možet*: a possibility modal of no polarity, accepted with both readings in the
circumstantial flavor and as 'cannot' in the others. -/
def rusMozhet : Entry :=
  ⟨.rus, ["ne možet"], [.existential], .negOver,
    [(.circumstantial, .neutral), (.deontic, .neutral), (.epistemic, .neutral),
     (.teleological, .neutral)]⟩

/-- The nine entries, one for each class D form. -/
def entries : List Entry :=
  [rusDolzhen, spaDeber, tglDapat, khmTreuh, pesTavan, pesBayad, hinSakta, ellPrepiFixed, rusMozhet]

/-- The entries speak for 30 judged cells, including all thirteen class D cells. -/
theorem entries_cover :
    (entries.map fun e => e.cellsOf.length) = [2, 1, 1, 2, 3, 4, 8, 4, 5] ∧
    dCells.all (fun c => entries.any (·.Covers c)) = true := by
  decide +kernel

/-- Under free scope every entry matches every judged cell it speaks for. -/
theorem entries_fit_free : entries.all (·.Fits .free) = true := by
  decide +kernel

/-- Under surface scope the five entries without both readings in one flavor match every judged
cell they speak for; Persian *na-bayad*, Hindi *nahi … sakta*, Greek *den prepi* and Russian
*ne možet* do not. -/
theorem entries_fit_surface :
    (entries.map (·.Fits .surface)) =
      [true, true, true, true, true, false, false, false, false] := by
  decide +kernel

/-- Variable force at the surface scope predicts Russian *ne dolžen* to be accepted as 'need not'
in the teleological flavor, where it is rejected; the positive polarity entry rejects it. -/
theorem rus_varForce_overgenerates :
    (rusDolzhen.cellsOf.filter (fun c => c.flavor == .teleological)).all (fun c =>
      !c.accepted && c.meaning.toNeg == .notNec &&
      VarLicenses .surface .negOver .neutral [.universal, .existential] c.meaning.toNeg &&
      !rusDolzhen.predicts .surface c) = true ∧
    (rusDolzhen.cellsOf.filter (fun c => c.flavor == .teleological)).length = 1 := by
  decide +kernel

/-! ### Forms with both readings -/

/-- Whether, among the accepted cells, the form `formId` of language `l` has both negated
readings in flavor `fl`. -/
def Ambiguous (l : Lang) (formId : Nat) (fl : ModalFlavor) : Bool :=
  let acc := cells.filter fun c =>
    c.accepted && !c.lexical && c.lang == l && c.formId == formId && c.flavor == fl
  acc.any (·.meaning.toNeg == .notNec) && acc.any (·.meaning.toNeg == .impos)

/-- The form-flavor pairs accepted with both negated readings, without repetition. -/
def ambiguousPairs : List (Lang × Nat × ModalFlavor) :=
  ((cells.map fun c => (c.lang, c.formId, c.flavor)).filter
    fun k => Ambiguous k.1 k.2.1 k.2.2).dedup

/-- Nine form-flavor pairs, in five forms of four languages, are accepted with both negated
readings: Greek *prepi* (two forms), Hindi *nahi … sakta*, Persian *na-bayad* and Russian
*ne možet*. -/
theorem ambiguousPairs_spec :
    ambiguousPairs.length = 9 ∧
    (ambiguousPairs.map fun k => (k.1, k.2.1)).dedup.length = 5 ∧
    (ambiguousPairs.map (·.1)).dedup = [.ell, .hin, .pes, .rus] := by
  decide +kernel

/-- Seven of the thirteen class D cells are in a form and flavor accepted with both readings
(Hindi *nahi … sakta* in all four flavors, Persian *na-bayad* teleological, Greek *den prepi*
deontic, Russian *ne možet* circumstantial); the other six, the five *must not* cells of
*ne dolžen*, *no deber*, *hindi dapat*, *mən treuh* and deontic *na-bayad* and the *might not* cell
of *ne-…-tavan*, are not. -/
theorem dCells_ambiguous :
    (dCells.filter fun c => Ambiguous c.lang c.formId c.flavor).length = 7 := by
  decide +kernel

/-- A form accepted with both negated readings in one flavor has no lexical entry under the
surface theory: whatever its force, polarity and surface scope, one of the two readings is not
predicted. -/
theorem ambiguous_refutes_surface (q : QuantificationalForce) (π : ModalPolarity) (surf : Scope) :
    ¬ (π.Licenses .surface surf (Scope.ofReading q .notNec) = true ∧
      π.Licenses .surface surf (Scope.ofReading q .impos) = true) := by
  rintro ⟨h₁, h₂⟩
  have := ModalPolarity.licenses_surface_unique surf π h₁ h₂
  cases q <;> simp [Scope.ofReading] at this

/-- Under the surface theory, a form with both negated readings in one flavor needs both forces:
with either force alone one reading is missing (`ambiguous_refutes_surface`), and with both every
reading is derived at the surface scope (`ModalPolarity.varForce_surface_both`). -/
theorem ambiguous_surface_varForce (qs : List QuantificationalForce) (π : ModalPolarity)
    (surf : Scope) (hqs : qs.Nodup) :
    (VarLicenses .surface surf π qs .notNec = true ∧ VarLicenses .surface surf π qs .impos = true) →
      qs.length = 2 := by
  rintro ⟨h₁, h₂⟩
  simp only [VarLicenses, List.any_eq_true] at h₁ h₂
  obtain ⟨q₁, hq₁, l₁⟩ := h₁
  obtain ⟨q₂, hq₂, l₂⟩ := h₂
  have hne : q₁ ≠ q₂ := by
    rintro rfl
    exact ambiguous_refutes_surface q₁ π surf ⟨l₁, l₂⟩
  have hsub : (qs.length = 2) := by
    have h2 : 2 ≤ qs.length := by
      have := List.Nodup.length_le_of_subset (l₁ := [q₁, q₂]) (by simp [hne])
        (by intro x hx; simp at hx; rcases hx with rfl | rfl <;> assumption)
      simpa using this
    have hle : qs.length ≤ 2 := by
      have := List.Nodup.length_le_of_subset (l₁ := qs) (l₂ := [.existential, .universal]) hqs
        (by intro x _; cases x <;> simp)
      simpa using this
    omega
  exact hsub

/-! ### Variable force -/

/-- Greek *den prepi* as a variable-force necessity modal of no polarity: in positive contexts
*prepi* is accepted with necessity and with possibility. -/
def ellPrepiVar : Entry :=
  ⟨.ell, ["den prepi"], [.universal, .existential], .negOver,
    [(.deontic, .neutral), (.epistemic, .neutral)]⟩

/-- Hindi *nahi … sakta* as a variable-force modal at its surface scope. -/
def hinSaktaVar : Entry :=
  ⟨.hin, ["nahi ... sakte/sakti/sakta hai"], [.universal, .existential], .negOver,
    [(.circumstantial, .neutral), (.deontic, .neutral), (.epistemic, .neutral),
     (.teleological, .neutral)]⟩

/-- Greek *den prepi* is accepted with both negated readings in the deontic and epistemic
flavors, and two of its four cells (the epistemic ones) have a modal with both forces in positive
contexts. Variable force derives all four at the surface scope; the fixed-force entry needs free
scope. -/
theorem ellPrepi_varForce :
    ellPrepiVar.cellsOf.length = 4 ∧
    (ellPrepiVar.cellsOf.filter (·.base == .mixed)).length = 2 ∧
    ellPrepiVar.Fits .surface = true ∧
    ellPrepiFixed.Fits .surface = false ∧
    ellPrepiFixed.Fits .free = true := by
  decide +kernel

/-- Hindi *nahi … sakta* fits at the surface scope as a variable-force modal, but its cells give
that no support: none has a modal accepted with necessity in positive contexts. Free scope with
a fixed possibility force (`hinSakta`) fits as well. -/
theorem hinSakta_varForce :
    hinSaktaVar.Fits .surface = true ∧
    hinSaktaVar.cellsOf.all (fun c => c.base != .nec && c.base != .mixed) = true := by
  decide +kernel

end ModalNegationScope
