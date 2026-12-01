import Mathlib.NumberTheory.NumberField.InfinitePlace.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
# Denominator-cleared algebraic norm bounds

These results use the actual field norm and complex embeddings of a number
field. They express the lower bound that follows from a nonzero algebraic
integer, including the loss from an explicit rational denominator. They do
not assert integrality or nonvanishing of any proposed special-value
determinant; those are hypotheses that must be established separately.
-/

open scoped NumberField
open Finset

namespace GeneralNumberFields
namespace NormBound

variable {K : Type*} [Field K] [NumberField K]

/-- The rational field norm of a nonzero algebraic integer has absolute value
at least one, viewed in `ℝ`. -/
theorem one_le_abs_norm_of_integral {a : K} (ha : a ≠ 0)
    (hIntegral : IsIntegral ℤ a) :
    (1 : ℝ) ≤ |(Algebra.norm ℚ a : ℝ)| := by
  let x : 𝓞 K := ⟨a, hIntegral⟩
  have hx : x ≠ 0 := by
    intro h
    exact ha (congrArg Subtype.val h)
  change (1 : ℝ) ≤ |(Algebra.norm ℚ (x : K) : ℝ)|
  rw [← Algebra.coe_norm_int, Rat.cast_intCast, ← Int.cast_one,
    ← Int.cast_abs, Int.cast_le]
  exact Int.one_le_abs (Algebra.norm_ne_zero_iff.mpr hx)

/-- Clearing a positive integer denominator contributes its field-degree
power to the norm lower bound. -/
theorem denominator_cleared_abs_norm {a : K} (ha : a ≠ 0)
    (D : ℕ) (hD : 0 < D) (hIntegral : IsIntegral ℤ ((D : K) * a)) :
    ((D : ℝ) ^ Module.finrank ℚ K)⁻¹ ≤ |(Algebra.norm ℚ a : ℝ)| := by
  have hDreal : (0 : ℝ) < D := Nat.cast_pos.mpr hD
  have hpow : (0 : ℝ) < (D : ℝ) ^ Module.finrank ℚ K := pow_pos hDreal _
  have hnorm := one_le_abs_norm_of_integral
    (mul_ne_zero (Nat.cast_ne_zero.mpr (Nat.ne_of_gt hD)) ha) hIntegral
  have hscale : (Algebra.norm ℚ ((D : K) * a) : ℝ) =
      (D : ℝ) ^ Module.finrank ℚ K * (Algebra.norm ℚ a : ℝ) := by
    rw [map_mul, Algebra.norm_natCast]
    norm_cast
  rw [hscale, abs_mul, abs_of_pos hpow] at hnorm
  have hdiv : (1 : ℝ) / ((D : ℝ) ^ Module.finrank ℚ K) ≤
      |(Algebra.norm ℚ a : ℝ)| := (div_le_iff₀ hpow).mpr (by
    simpa only [mul_comm] using hnorm)
  simpa only [one_div] using hdiv

/-- The archimedean product uses all complex embeddings, so a conjugate pair
is counted twice, exactly as in the algebraic field norm. -/
theorem abs_norm_eq_prod_embeddings (a : K) :
    |(Algebra.norm ℚ a : ℝ)| = ∏ σ : K →ₐ[ℚ] ℂ, ‖σ a‖ := by
  classical
  calc
    |(Algebra.norm ℚ a : ℝ)| = ‖algebraMap ℚ ℂ (Algebra.norm ℚ a)‖ := by
      rw [eq_ratCast, Complex.norm_ratCast]
    _ = ‖∏ σ : K →ₐ[ℚ] ℂ, σ a‖ :=
      congrArg norm (Algebra.norm_eq_prod_embeddings ℚ ℂ a)
    _ = ∏ σ : K →ₐ[ℚ] ℂ, ‖σ a‖ := norm_prod _ _

/-- The denominator-cleared lower bound for the product over every complex
embedding, without any assumption that the field is totally real or CM. -/
theorem denominator_cleared_prod_embeddings {a : K} (ha : a ≠ 0)
    (D : ℕ) (hD : 0 < D) (hIntegral : IsIntegral ℤ ((D : K) * a)) :
    ((D : ℝ) ^ Module.finrank ℚ K)⁻¹ ≤ ∏ σ : K →ₐ[ℚ] ℂ, ‖σ a‖ := by
  rw [← abs_norm_eq_prod_embeddings]
  exact denominator_cleared_abs_norm ha D hD hIntegral

/-- The same lower bound in logarithmic form, with the denominator and field
degree both present in the error term. -/
theorem denominator_cleared_log_sum {a : K} (ha : a ≠ 0)
    (D : ℕ) (hD : 0 < D) (hIntegral : IsIntegral ℤ ((D : K) * a)) :
    -((Module.finrank ℚ K : ℝ) * Real.log D) ≤
      ∑ σ : K →ₐ[ℚ] ℂ, Real.log ‖σ a‖ := by
  classical
  have hpos : (0 : ℝ) < ((D : ℝ) ^ Module.finrank ℚ K)⁻¹ :=
    inv_pos.mpr (pow_pos (Nat.cast_pos.mpr hD) _)
  have hlog := Real.log_le_log hpos (denominator_cleared_prod_embeddings ha D hD hIntegral)
  rw [Real.log_inv, Real.log_pow, Real.log_prod] at hlog
  · exact hlog
  · intro σ _
    exact norm_ne_zero_iff.mpr ((map_ne_zero σ).mpr ha)

end NormBound
end GeneralNumberFields
