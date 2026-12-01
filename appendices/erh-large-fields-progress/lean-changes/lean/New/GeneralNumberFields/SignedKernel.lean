import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap
import Mathlib.Tactic.Linarith

/-!
# Lower envelopes for signed Mellin kernels

A positive Mellin transform need not have a positive kernel. This module proves
the comparison principle used in the degree-101 real-axis certificate, for real
and complex Bochner integrals, and the uniform real-parameter cosh bounds.

The actual class-character theta series, its Mellin identity, the finite interval
certificate, and its quadrature estimates are not formalized in this module.
Integrability and the positive integral of the lower envelope are explicit
hypotheses, not axioms.
-/

noncomputable section
open MeasureTheory

namespace GeneralNumberFields.SignedKernel

/-- The lower envelope works for either sign of the kernel value. -/
theorem min_mul_le_mul (a b w v : ℝ) (ha : a ≤ w) (hb : w ≤ b) :
    min (a * v) (b * v) ≤ w * v := by
  by_cases hv : 0 ≤ v
  · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_right ha hv)
  · exact (min_le_right _ _).trans
      (mul_le_mul_of_nonpos_right hb (le_of_not_ge hv))

/-- The same signed envelope can control the real part of a complex weight. -/
theorem min_mul_le_re_mul (a b v : ℝ) (w : ℂ)
    (ha : a ≤ w.re) (hb : w.re ≤ b) :
    min (a * v) (b * v) ≤ (w * (v : ℂ)).re := by
  simpa using min_mul_le_mul a b w.re v ha hb

/-- A positive lower-envelope integral forces a positive weighted integral. -/
theorem integral_pos_of_envelope {X : Type*} [MeasurableSpace X]
    (μ : Measure X) (a b w f : X → ℝ)
    (ha : ∀ᵐ x ∂μ, a x ≤ w x) (hb : ∀ᵐ x ∂μ, w x ≤ b x)
    (he : Integrable (fun x ↦ min (a x * f x) (b x * f x)) μ)
    (hw : Integrable (fun x ↦ w x * f x) μ)
    (hpos : 0 < ∫ x, min (a x * f x) (b x * f x) ∂μ) :
    0 < ∫ x, w x * f x ∂μ := by
  apply hpos.trans_le
  apply integral_mono_ae he hw
  filter_upwards [ha, hb] with x hax hbx
  exact min_mul_le_mul _ _ _ _ hax hbx

/-- Positivity of a lower bound for the real part excludes a complex zero. -/
theorem integral_ne_zero_of_re_lower {X : Type*} [MeasurableSpace X]
    (μ : Measure X) (lower : X → ℝ) (F : X → ℂ)
    (hl : Integrable lower μ) (hF : Integrable F μ)
    (hle : ∀ᵐ x ∂μ, lower x ≤ (F x).re)
    (hpos : 0 < ∫ x, lower x ∂μ) : (∫ x, F x ∂μ) ≠ 0 := by
  have hreal : 0 < (∫ x, F x ∂μ).re := by
    change 0 < RCLike.re (∫ x, F x ∂μ)
    rw [← integral_re hF]
    exact hpos.trans_le (integral_mono_ae hl hF.re hle)
  intro hz
  simp [hz] at hreal

/-- Uniform bounds for the real Mellin parameter after logarithmic substitution. -/
theorem cosh_strip_bounds (σ u : ℝ) (hσ0 : 0 ≤ σ) (hσ1 : σ ≤ 1)
    (hu : 0 ≤ u) :
    1 ≤ Real.cosh ((σ - 1 / 2) * u) ∧
      Real.cosh ((σ - 1 / 2) * u) ≤ Real.cosh (u / 2) := by
  refine ⟨Real.one_le_cosh _, Real.cosh_le_cosh.mpr ?_⟩
  rw [abs_of_nonneg (div_nonneg hu (by norm_num : (0 : ℝ) ≤ 2))]
  apply abs_le.mpr
  constructor <;> nlinarith

/-- A signed kernel is controlled uniformly for every real parameter in [0,1]. -/
theorem real_kernel_envelope (σ u v : ℝ) (hσ0 : 0 ≤ σ) (hσ1 : σ ≤ 1)
    (hu : 0 ≤ u) :
    min v (Real.cosh (u / 2) * v) ≤ Real.cosh ((σ - 1 / 2) * u) * v := by
  simpa using min_mul_le_mul 1 (Real.cosh (u / 2))
    (Real.cosh ((σ - 1 / 2) * u)) v
    (cosh_strip_bounds σ u hσ0 hσ1 hu).1
    (cosh_strip_bounds σ u hσ0 hσ1 hu).2

end GeneralNumberFields.SignedKernel
