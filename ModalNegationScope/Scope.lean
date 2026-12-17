import Linglib.Semantics.Modality.Claim

/-!
# The scope of negation relative to a modal

A negated modal sentence has two parses: negation over the modal (`¬□p`, `¬◇p`) or the modal
over negation (`□¬p`, `◇¬p`). By `QuantificationalForce.compl_claim` the two parses of a
force are the two parses of the dual force with the prejacent negated, so a negated sentence's
truth conditions alone never fix the scope: `¬□p` and `◇¬p` are the same proposition. Scope is
fixed only together with the force the modal has in positive sentences. This is the rule by
which the negative cells of the force-flavor dataset are coded.

## Main definitions

* `Scope`: negation over the modal, or the modal over negation.
* `Scope.denote N p q s`: the proposition a modal of force `q` and negation express in scope `s`.
* `NegMeaning`: what the dataset records of a negated modal, non-necessity or impossibility.
* `Scope.ofReading q m`: the scope in which a modal of positive force `q` yields meaning `m`.

## Main statements

* `Scope.denote_negOver_eq`: negation over a modal is the dual modal over negation.
* `Scope.denote_ofReading`: in the scope `ofReading q m`, a modal of force `q` means `m`.
* `Scope.ofReading_unique`: and in no other scope, so force and meaning determine scope.
* `Scope.ofReading_ne`: the same meaning comes from opposite scopes with the two forces.
* `ModalForce.compl_claim_weakNecessity`: not *should* `p` is possibly not `p` by the
  further measure.
* `budebu_eq`: Mandarin *bu de bu* 'not able not to', negation over possibility over negation,
  is necessity.
-/

open Filter

variable {W : Type*}

/-- The scope of negation relative to a modal. -/
inductive Scope where
  /-- Negation over the modal: *need not*, *cannot*. -/
  | negOver
  /-- The modal over negation: *must not*, *may not*. -/
  | modalOver
  deriving DecidableEq, Repr

/-- What a negated modal sentence means, as the force-flavor dataset records it: force `strong`
under negation is non-necessity and force `weak` impossibility. -/
inductive NegMeaning where
  /-- Not necessarily `p`: `¬□p`, equivalently `◇¬p`. -/
  | notNec
  /-- Not possibly `p`: `¬◇p`, equivalently `□¬p`. -/
  | impos
  deriving DecidableEq, Repr

namespace NegMeaning

variable (N : W → Filter W) (p : Set W)

/-- The proposition a negated modal meaning expresses. -/
def denote : NegMeaning → Set W
  | notNec => (QuantificationalForce.claim N p .universal)ᶜ
  | impos => (QuantificationalForce.claim N p .existential)ᶜ

end NegMeaning

namespace Scope

variable (N : W → Filter W) (p : Set W)

/-- The proposition a modal of force `q` and a negation express about `p` in scope `s`. -/
def denote (q : QuantificationalForce) : Scope → Set W
  | negOver => (QuantificationalForce.claim N p q)ᶜ
  | modalOver => QuantificationalForce.claim N pᶜ q

/-- Negation over a modal is the dual modal over negation: `¬□p = ◇¬p` and `¬◇p = □¬p`. -/
theorem denote_negOver_eq (q : QuantificationalForce) :
    denote N p q negOver = denote N p q.dual modalOver :=
  QuantificationalForce.compl_claim N p q

/-- The scope in which a modal whose positive force is `q` yields the negated meaning `m`. -/
def ofReading : QuantificationalForce → NegMeaning → Scope
  | .universal, .notNec => negOver
  | .universal, .impos => modalOver
  | .existential, .impos => negOver
  | .existential, .notNec => modalOver

/-- In the scope `ofReading q m`, a modal of force `q` and negation mean `m`. -/
theorem denote_ofReading (q : QuantificationalForce) (m : NegMeaning) :
    denote N p q (ofReading q m) = m.denote N p := by
  cases q <;> cases m
  case existential.notNec => exact (QuantificationalForce.compl_claim N p .universal).symm
  case universal.impos => exact (QuantificationalForce.compl_claim N p .existential).symm
  all_goals rfl

/-- The same meaning comes from opposite scopes with the two forces, so a negated meaning
alone does not determine scope. -/
theorem ofReading_ne (m : NegMeaning) : ofReading .universal m ≠ ofReading .existential m := by
  cases m <;> decide

/-- Force and meaning determine scope: if a scope gives a modal of force `q` the meaning `m` in
every model, it is `ofReading q m`. The witness is two worlds, every one of which is accessible. -/
theorem ofReading_unique (q : QuantificationalForce) (m : NegMeaning) (s : Scope)
    (h : ∀ p : Set Bool, denote (fun _ => (⊤ : Filter Bool)) p q s =
      m.denote (fun _ => ⊤) p) :
    s = ofReading q m := by
  have h' := congrArg (true ∈ ·) (h {true})
  cases q <;> cases m <;> cases s <;>
    simp [denote, NegMeaning.denote, ofReading, frequently_top] at h' ⊢ <;>
    simp [Set.ext_iff] at h'

end Scope

namespace ModalForce

variable (N N' : W → Filter W) (p : Set W)

/-- Not *should* `p` is possibly not `p` by the further measure that weak necessity brings in:
the complement lemma `Claim.lean` has for the two quantificational forces, for weak necessity. -/
theorem compl_claim_weakNecessity :
    (claim N N' p .weakNecessity)ᶜ = QuantificationalForce.claim N' pᶜ .existential := by
  ext w
  exact not_eventually

end ModalForce

/-- Mandarin *bu de bu* 'not able not to' stacks negation, possibility and negation: it is
negation over a possibility modal whose prejacent is negated, and it means necessity,
`¬◇¬p = □p`. -/
theorem budebu_eq (N : W → Filter W) (p : Set W) :
    Scope.denote N pᶜ .existential .negOver = QuantificationalForce.claim N p .universal := by
  simp only [Scope.denote, QuantificationalForce.compl_claim, compl_compl]
  rfl
