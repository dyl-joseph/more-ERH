import Mathlib.FieldTheory.KummerPolynomial
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.NumberTheory.NumberField.Basic
import Mathlib.NumberTheory.NumberField.CMField
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Nat.Prime.Infinite
import Mathlib.Tactic

/-!
# Actual prime-degree pure number fields

This file constructs `Q(2^(1/p))` as `AdjoinRoot (X^p - 2)` for every prime p.
The defining polynomial is proved irreducible over Q using the 2-adic
valuation and Mathlib's prime-degree binomial irreducibility theorem. The
degree and the relation satisfied by the adjoined root are then proved.

No Galois group or zeta-function statement is assumed or proved in this file.
-/

noncomputable section

namespace GeneralNumberFields.PureField

open Polynomial

/-- A rational number cannot have a power of exponent greater than one equal to 2. -/
theorem rat_pow_ne_two (n : ℕ) (hn : 1 < n) (x : ℚ) : x ^ n ≠ 2 := by
  intro h
  have hv := congrArg (padicValRat 2) h
  rw [padicValRat.pow] at hv
  have htwo : padicValRat 2 (2 : ℚ) = 1 := by
    exact_mod_cast padicValRat.self (by norm_num : 1 < 2)
  rw [htwo] at hv
  have hdiv : (n : ℤ) ∣ 1 := ⟨padicValRat 2 x, hv.symm⟩
  have hnat : n ∣ 1 := by exact_mod_cast hdiv
  have hone := Nat.dvd_one.mp hnat
  omega

def definingPolynomial (p : ℕ) : ℚ[X] := X ^ p - C 2

theorem definingPolynomial_irreducible (p : ℕ) (hp : p.Prime) :
    Irreducible (definingPolynomial p) := by
  exact irreducible_X_pow_sub_C_of_prime hp (rat_pow_ne_two p hp.one_lt)

instance irreducible_fact (p : ℕ) [Fact p.Prime] :
    Fact (Irreducible (definingPolynomial p)) := ⟨definingPolynomial_irreducible p Fact.out⟩

/-- The actual quotient field adjoining a root of `X^p - 2`. -/
abbrev FieldOfDegree (p : ℕ) := AdjoinRoot (definingPolynomial p)

/-- The distinguished generator of the pure field. -/
def root (p : ℕ) : FieldOfDegree p := AdjoinRoot.root (definingPolynomial p)

set_option backward.isDefEq.respectTransparency false in
theorem root_pow (p : ℕ) : root p ^ p = 2 := by
  have h := root_X_pow_sub_C_pow p (2 : ℚ)
  simpa only [FieldOfDegree, definingPolynomial, root, map_ofNat] using h

theorem field_degree (p : ℕ) [Fact p.Prime] :
    Module.finrank ℚ (FieldOfDegree p) = p := by
  calc
    Module.finrank ℚ (FieldOfDegree p) =
        (AdjoinRoot.powerBasis (definingPolynomial_irreducible p Fact.out).ne_zero).dim :=
      (AdjoinRoot.powerBasis (definingPolynomial_irreducible p Fact.out).ne_zero).finrank
    _ = (definingPolynomial p).natDegree := rfl
    _ = p := Polynomial.natDegree_X_pow_sub_C 2

/-- In particular the concrete field used in the note is a genuine number field. -/
theorem is_number_field (p : ℕ) [Fact p.Prime] : NumberField (FieldOfDegree p) := by
  infer_instance

/-- A concrete real root, used to construct an actual real embedding. -/
def positiveRealRoot (p : ℕ) : ℝ := Real.rpow 2 (p : ℝ)⁻¹

theorem positiveRealRoot_pow (p : ℕ) (hp : p ≠ 0) : positiveRealRoot p ^ p = 2 :=
  Real.rpow_inv_natCast_pow (by norm_num) hp

/-- Evaluation at the positive real root gives an actual Q-algebra homomorphism. -/
def realEmbedding (p : ℕ) (hp : p ≠ 0) : FieldOfDegree p →ₐ[ℚ] ℝ :=
  AdjoinRoot.liftAlgHom (definingPolynomial p) (Algebra.ofId ℚ ℝ) (positiveRealRoot p) (by
    change Polynomial.eval₂ _ _ (X ^ p - C (2 : ℚ)) = 0
    rw [eval₂_sub, eval₂_X_pow, eval₂_C, positiveRealRoot_pow p hp]
    norm_num)

/-- For odd p there is only one real embedding; this uses injectivity of the
odd power function, not a numerical root count. -/
theorem realEmbedding_unique (p : ℕ) (hp : Odd p)
    (σ τ : FieldOfDegree p →ₐ[ℚ] ℝ) : σ = τ := by
  apply AdjoinRoot.algHom_ext
  apply hp.pow_injective
  have hσ := congrArg σ (root_pow p)
  have hτ := congrArg τ (root_pow p)
  simp only [map_pow, map_ofNat] at hσ hτ
  exact hσ.trans hτ.symm

/-- Every odd prime-degree pure field in this family has exactly one real place. -/
theorem nrRealPlaces_eq_one (p : ℕ) [Fact p.Prime] (hp : Odd p) :
    NumberField.InfinitePlace.nrRealPlaces (FieldOfDegree p) = 1 := by
  classical
  have : Subsingleton {w : NumberField.InfinitePlace (FieldOfDegree p) // w.IsReal} := by
    refine ⟨fun v w ↦ ?_⟩
    apply Subtype.ext
    apply NumberField.InfinitePlace.ext
    intro x
    have hσ := realEmbedding_unique p hp
      (NumberField.InfinitePlace.embedding_of_isReal v.property).toRatAlgHom
      (NumberField.InfinitePlace.embedding_of_isReal w.property).toRatAlgHom
    have hval := congrArg (fun σ : FieldOfDegree p →ₐ[ℚ] ℝ ↦ ‖σ x‖) hσ
    simpa only [RingHom.toRatAlgHom_apply,
      NumberField.InfinitePlace.norm_embedding_of_isReal] using hval
  have hle : NumberField.InfinitePlace.nrRealPlaces (FieldOfDegree p) ≤ 1 :=
    Fintype.card_le_one_iff_subsingleton.mpr inferInstance
  have hpos : 0 < NumberField.InfinitePlace.nrRealPlaces (FieldOfDegree p) :=
    NumberField.InfinitePlace.nrRealPlaces_pos_of_odd_finrank (by simpa [field_degree] using hp)
  omega

theorem nrComplexPlaces_eq (p : ℕ) [Fact p.Prime] (hp : Odd p) :
    NumberField.InfinitePlace.nrComplexPlaces (FieldOfDegree p) = (p - 1) / 2 := by
  have h := NumberField.InfinitePlace.card_add_two_mul_card_eq_rank (FieldOfDegree p)
  rw [nrRealPlaces_eq_one p hp, field_degree] at h
  omega

theorem not_totally_real (p : ℕ) [Fact p.Prime] (hp : Odd p) :
    ¬ NumberField.IsTotallyReal (FieldOfDegree p) := by
  intro h
  have := h
  have hdegree := NumberField.IsTotallyReal.finrank (K := FieldOfDegree p)
  rw [field_degree, nrRealPlaces_eq_one p hp] at hdegree
  exact (Fact.out : p.Prime).ne_one hdegree

theorem not_totally_complex (p : ℕ) [Fact p.Prime] (hp : Odd p) :
    ¬ NumberField.IsTotallyComplex (FieldOfDegree p) := by
  intro h
  have := h
  have hzero := NumberField.IsTotallyComplex.nrRealPlaces_eq_zero (FieldOfDegree p)
  rw [nrRealPlaces_eq_one p hp] at hzero
  exact Nat.one_ne_zero hzero

theorem not_cm (p : ℕ) [Fact p.Prime] (hp : Odd p) :
    ¬ NumberField.IsCMField (FieldOfDegree p) := by
  intro h
  have := h
  exact not_totally_complex p hp inferInstance

instance prime_101 : Fact (Nat.Prime 101) := ⟨by norm_num⟩

theorem field_degree_101 : Module.finrank ℚ (FieldOfDegree 101) = 101 := by
  exact field_degree 101

theorem signature_101 :
    NumberField.InfinitePlace.nrRealPlaces (FieldOfDegree 101) = 1 ∧
    NumberField.InfinitePlace.nrComplexPlaces (FieldOfDegree 101) = 50 := by
  have hodd : Odd 101 := by decide
  constructor
  · exact nrRealPlaces_eq_one 101 hodd
  · exact nrComplexPlaces_eq 101 hodd

instance prime_1009 : Fact (Nat.Prime 1009) := ⟨by norm_num⟩

theorem field_degree_1009 : Module.finrank ℚ (FieldOfDegree 1009) = 1009 := by
  exact field_degree 1009

theorem signature_1009 :
    NumberField.InfinitePlace.nrRealPlaces (FieldOfDegree 1009) = 1 ∧
    NumberField.InfinitePlace.nrComplexPlaces (FieldOfDegree 1009) = 504 := by
  have hodd : Odd 1009 := by decide
  constructor
  · exact nrRealPlaces_eq_one 1009 hodd
  · exact nrComplexPlaces_eq 1009 hodd

/-- This explicit family contains non-totally-real, non-CM number fields of
arbitrarily large degree. It makes no assertion about their zeta zeros. -/
theorem arbitrarily_large_nonCM_fields (N : ℕ) :
    ∃ (p : ℕ) (hp : p.Prime),
      letI : Fact p.Prime := ⟨hp⟩
      N < Module.finrank ℚ (FieldOfDegree p) ∧
      ¬ NumberField.IsTotallyReal (FieldOfDegree p) ∧
      ¬ NumberField.IsCMField (FieldOfDegree p) := by
  obtain ⟨p, hpbound, hp⟩ := Nat.exists_infinite_primes (N + 3)
  refine ⟨p, hp, ?_⟩
  have : Fact p.Prime := ⟨hp⟩
  have hodd : Odd p := hp.odd_of_ne_two (by omega)
  refine ⟨?_, not_totally_real p hodd, not_cm p hodd⟩
  rw [field_degree]
  omega

end GeneralNumberFields.PureField
