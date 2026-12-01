import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

/-!
# Conditional transfer of nonvanishing

These elementary deductions apply to any proposed factorization of L-functions.
All factorizations and all input nonvanishing statements are theorem arguments.
In particular, this file neither asserts a factorization for a new class of number
fields nor imports the literature axioms from `external.lean`.

Identities must concern finite-valued functions on the indicated set. For
meromorphic L-functions one must remove poles or use the punctured version and
supply the value at the removed point. An equality obtained by dividing by a
possibly zero factor is not a valid substitute for these hypotheses.
-/

namespace GeneralNumberFields

open scoped BigOperators

variable {X R ι : Type*}

/-- Pointwise nonvanishing on a specified domain. -/
def ZeroFreeOn [Zero R] (D : Set X) (f : X → R) : Prop :=
  ∀ z ∈ D, f z ≠ 0

section Monoid
variable [MonoidWithZero R] {D : Set X} {f g h : X → R}

/-- Nonvanishing descends to a factor when the product identity is supplied. -/
theorem zeroFreeOn_of_factorization
    (hfactor : ∀ z ∈ D, g z = f z * h z) (hg : ZeroFreeOn D g) :
    ZeroFreeOn D f := by
  intro z hz hf
  apply hg z hz
  rw [hfactor z hz, hf, zero_mul]

/-- A separate value at the excluded point suffices for a punctured identity. -/
theorem zeroFreeOn_of_punctured_factorization
    (a : X) (ha : f a ≠ 0)
    (hfactor : ∀ z ∈ D, z ≠ a → g z = f z * h z)
    (hg : ZeroFreeOn D g) : ZeroFreeOn D f := by
  intro z hz
  by_cases hza : z = a
  · simpa only [hza] using ha
  · intro hf
    apply hg z hz
    rw [hfactor z hz hza, hf, zero_mul]

end Monoid

section Products
variable [CommMonoidWithZero R] [Nontrivial R] [NoZeroDivisors R]
variable {D : Set X} {f a b c : X → R}

omit [Nontrivial R] in
/-- Multiplication of nonzero values preserves nonvanishing. -/
theorem zeroFreeOn_mul (hb : ZeroFreeOn D b) (hc : ZeroFreeOn D c) :
    ZeroFreeOn D (fun z ↦ b z * c z) := by
  intro z hz
  exact mul_ne_zero (hb z hz) (hc z hz)

/-- A finite product of nonvanishing functions is nonvanishing. -/
theorem zeroFreeOn_prod (t : Finset ι) (F : ι → X → R)
    (hF : ∀ i ∈ t, ZeroFreeOn D (F i)) :
    ZeroFreeOn D (fun z ↦ ∏ i ∈ t, F i z) := by
  intro z hz
  exact Finset.prod_ne_zero_iff.mpr (fun i hi ↦ hF i hi z hz)

omit [Nontrivial R] in
/-- Cross-multiplication transfers nonvanishing without division. No hypothesis
on `a` is needed: a nonzero right side forces every factor on the left nonzero. -/
theorem zeroFreeOn_of_cross_product
    (hfactor : ∀ z ∈ D, f z * a z = b z * c z)
    (hb : ZeroFreeOn D b) (hc : ZeroFreeOn D c) : ZeroFreeOn D f := by
  apply zeroFreeOn_of_factorization (g := fun z ↦ b z * c z) (h := a)
  · intro z hz
    exact (hfactor z hz).symm
  · exact zeroFreeOn_mul hb hc

/-- A finite factorization certificate, with its correction factor explicit. -/
theorem zeroFreeOn_of_product_certificate
    (t : Finset ι) (F : ι → X → R) (e : X → R)
    (hfactor : ∀ z ∈ D, f z * a z = e z * ∏ i ∈ t, F i z)
    (he : ZeroFreeOn D e) (hF : ∀ i ∈ t, ZeroFreeOn D (F i)) :
    ZeroFreeOn D f :=
  zeroFreeOn_of_cross_product hfactor he (zeroFreeOn_prod t F hF)

end Products
end GeneralNumberFields
