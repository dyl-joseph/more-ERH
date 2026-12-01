import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

/-!
# The numerical error budget for a determinant comparison

This is a conditional inequality between real numbers. Constructing a nonzero
arithmetic determinant, proving its divisibility bound, and identifying its
archimedean main term are separate obligations. No such construction is asserted
by this file.
-/

namespace GeneralNumberFields

/-- Matching the main terms turns upper and lower determinant estimates into
an upper bound for the residual `R`. The sum `U + V` is the remaining error. -/
theorem determinant_error_budget (B H M U V c R : ℝ)
    (hc : 0 < c) (hBH : B ≤ H) (hupper : H ≤ M + U)
    (hlower : M + c * R - V ≤ B) : R ≤ (U + V) / c := by
  apply (le_div_iff₀ hc).mpr
  nlinarith

/-- A specified tolerance follows only after bounding both errors at that scale. -/
theorem determinant_residual_le (B H M U V c R ε : ℝ)
    (hc : 0 < c) (hBH : B ≤ H) (hupper : H ≤ M + U)
    (hlower : M + c * R - V ≤ B) (herror : U + V ≤ c * ε) : R ≤ ε := by
  have h := determinant_error_budget B H M U V c R hc hBH hupper hlower
  have hdiv : (U + V) / c ≤ ε := (div_le_iff₀ hc).mpr (by nlinarith)
  exact h.trans hdiv

end GeneralNumberFields
