import Std

/-! The elementary certificate for the alternating-group transfer.
This file checks the local Klein-four character relation and the zero-order
inequality; identification with number fields is in the accompanying proof. -/
namespace ERHRealPlace

inductive V4 where
  | unit | c | x | y
  deriving DecidableEq, Repr

open V4

def mul : V4 → V4 → V4
  | unit, a | a, unit => a
  | c, c | x, x | y, y => unit
  | c, x | x, c => y
  | c, y | y, c => x
  | x, y | y, x => c

theorem mul_comm (a b : V4) : mul a b = mul b a := by
  cases a <;> cases b <;> rfl

theorem mul_assoc (a b z : V4) : mul (mul a b) z = mul a (mul b z) := by
  cases a <;> cases b <;> cases z <;> rfl

def regChar (v : V4) : Nat := if v = unit then 4 else 0

-- For an involution w, this is the permutation character on V4/⟨w⟩.
def quotientChar (w v : V4) : Nat := if v = unit ∨ v = w then 2 else 0

theorem kleinPermutationRelation (v : V4) :
    regChar v + 2 = quotientChar c v + quotientChar x v + quotientChar y v := by
  cases v <;> decide

-- Model a set of blocks of four points and any number of unused points.
-- Nonidentity left translations on each block are double transpositions.
def act {Blocks Spare : Type} (a : V4) :
    (Blocks × V4 ⊕ Spare) → (Blocks × V4 ⊕ Spare)
  | .inl (block, b) => .inl (block, mul a b)
  | .inr k => .inr k

theorem action_comp {Blocks Spare : Type} (a b : V4)
    (t : Blocks × V4 ⊕ Spare) :
    act a (act b t) = act (mul a b) t := by
  cases t with
  | inl p =>
    obtain ⟨block, z⟩ := p
    simp only [act, mul_assoc]
  | inr k => rfl

theorem translations_square (a : V4) (b : V4) : mul a (mul a b) = b := by
  cases a <;> cases b <;> rfl

theorem no_fixed_coordinate (a b : V4) (h : a ≠ unit) : mul a b ≠ b := by
  cases a <;> cases b <;> first | exact False.elim (h rfl) | decide

theorem zeroOrderBound (top kleinField realField : Int)
    (identity : top + 2 * kleinField = 3 * realField)
    (kleinFieldHolomorphic : 0 ≤ kleinField) : top ≤ 3 * realField := by omega

end ERHRealPlace

#print axioms ERHRealPlace.kleinPermutationRelation
#print axioms ERHRealPlace.action_comp
#print axioms ERHRealPlace.no_fixed_coordinate
#print axioms ERHRealPlace.zeroOrderBound
