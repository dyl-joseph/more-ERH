import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic

/-!
# Conditional finite-height zero classification

These theorems formalize the analytic closing argument for a positive imaginary-
part quotient and a negative derivative on the critical line. They concern actual
functions on C and actual `HasDerivAt` statements, rather than a label for RH.

The quotient identity, positivity on the rectangle, real-axis nonvanishing,
derivative identity, and endpoint signs remain explicit hypotheses. No particular
Hecke L-function, Mellin integral, interval certificate, or zero count for a number
field is instantiated here. The complex analytic multiplicity of a critical zero
is also outside this module; the real derivative is proved nonzero.
-/

noncomputable section
open Set

namespace GeneralNumberFields.FiniteHeight

/-- Coordinates centered on the critical line. -/
def point (δ τ : ℝ) : ℂ := ((1 / 2 + δ : ℝ) : ℂ) + (τ : ℂ) * Complex.I

/-- The actual real part of a function on the critical line. -/
def criticalValue (F : ℂ → ℂ) (τ : ℝ) : ℝ := (F (point 0 τ)).re

/-- A positive imaginary-part quotient excludes zeros away from the critical
line, once real-axis zeros have separately been excluded. -/
theorem zero_on_critical_line (F : ℂ → ℂ) (Q : ℝ → ℝ → ℝ) (T : ℝ)
    (hidentity : ∀ δ τ, |δ| ≤ 1 / 2 → |τ| ≤ T →
      (F (point δ τ)).im = δ * τ * Q δ τ)
    (hpositive : ∀ δ τ, |δ| ≤ 1 / 2 → |τ| ≤ T → 0 < Q δ τ)
    (hreal : ∀ σ : ℝ, 0 ≤ σ → σ ≤ 1 → F (σ : ℂ) ≠ 0)
    {s : ℂ} (hs0 : 0 ≤ s.re) (hs1 : s.re ≤ 1) (hsT : |s.im| ≤ T)
    (hzero : F s = 0) : s.re = 1 / 2 := by
  have hδ : |s.re - 1 / 2| ≤ 1 / 2 := by
    apply abs_le.mpr
    constructor <;> linarith
  have hs : point (s.re - 1 / 2) s.im = s := by
    apply Complex.ext <;> simp [point]
  have hτ : s.im ≠ 0 := by
    intro h
    have hcast : (s.re : ℂ) = s := by
      apply Complex.ext <;> simp [h]
    exact hreal s.re hs0 hs1 (hcast ▸ hzero)
  have hprod := hidentity (s.re - 1 / 2) s.im hδ hsT
  rw [hs, hzero, Complex.zero_im] at hprod
  have hQ := (hpositive (s.re - 1 / 2) s.im hδ hsT).ne'
  have hδzero : s.re - 1 / 2 = 0 :=
    (mul_eq_zero.mp ((mul_eq_zero.mp hprod.symm).resolve_right hQ)).resolve_right hτ
  linarith

/-- The derivative identity `f'(t)=-t*q(t)`, with positive q, gives strict
monotonicity on the whole closed interval, including its endpoint at zero. -/
theorem strictAntiOn_of_quotient_derivative (f q : ℝ → ℝ) (T : ℝ)
    (hderiv : ∀ t ∈ Icc 0 T, HasDerivAt f (-t * q t) t)
    (hpositive : ∀ t ∈ Ioc 0 T, 0 < q t) : StrictAntiOn f (Icc 0 T) := by
  apply strictAntiOn_of_deriv_neg (convex_Icc 0 T)
  · intro t ht
    exact (hderiv t ht).continuousAt.continuousWithinAt
  · intro t ht
    rw [interior_Icc] at ht
    rw [(hderiv t ⟨ht.1.le, ht.2.le⟩).deriv]
    have hq := hpositive t ⟨ht.1, ht.2.le⟩
    exact mul_neg_of_neg_of_pos (neg_neg_of_pos ht.1) hq

/-- In particular the actual real derivative is nonzero at every positive
height in the certified interval. -/
theorem derivative_neg_at_positive_height (f q : ℝ → ℝ) (T : ℝ)
    (hderiv : ∀ t ∈ Icc 0 T, HasDerivAt f (-t * q t) t)
    (hpositive : ∀ t ∈ Ioc 0 T, 0 < q t)
    {t : ℝ} (ht : t ∈ Ioc 0 T) : deriv f t < 0 := by
  rw [(hderiv t ⟨ht.1.le, ht.2⟩).deriv]
  exact mul_neg_of_neg_of_pos (neg_neg_of_pos ht.1) (hpositive t ht)

/-- Opposite strict endpoint signs imply exactly one real zero in the open
positive-height interval. Continuity and strict monotonicity are derived from
actual derivative hypotheses. -/
theorem exists_unique_zero_of_endpoint_signs (f q : ℝ → ℝ) (T : ℝ)
    (hT : 0 < T)
    (hderiv : ∀ t ∈ Icc 0 T, HasDerivAt f (-t * q t) t)
    (hpositive : ∀ t ∈ Ioc 0 T, 0 < q t)
    (hzero : 0 < f 0) (hend : f T < 0) :
    ∃! t : ℝ, t ∈ Ioo 0 T ∧ f t = 0 := by
  have hcont : ContinuousOn f (Icc 0 T) :=
    fun t ht ↦ (hderiv t ht).continuousAt.continuousWithinAt
  obtain ⟨t, ht, hft⟩ := intermediate_value_Icc' hT.le hcont
    (show (0 : ℝ) ∈ Icc (f T) (f 0) from ⟨hend.le, hzero.le⟩)
  have ht0 : 0 < t := by
    apply lt_of_le_of_ne ht.1
    intro h
    subst t
    linarith
  have htT : t < T := by
    apply lt_of_le_of_ne ht.2
    intro h
    subst t
    linarith
  have hanti := strictAntiOn_of_quotient_derivative f q T hderiv hpositive
  refine ⟨t, ⟨⟨ht0, htT⟩, hft⟩, ?_⟩
  intro u hu
  exact hanti.injOn ⟨hu.1.1.le, hu.1.2.le⟩ ht (hu.2.trans hft.symm)

/-- A positive last endpoint excludes zeros on the whole interval. -/
theorem positive_of_positive_endpoint (f q : ℝ → ℝ) (T : ℝ)
    (hderiv : ∀ t ∈ Icc 0 T, HasDerivAt f (-t * q t) t)
    (hpositive : ∀ t ∈ Ioc 0 T, 0 < q t) (hend : 0 < f T)
    {t : ℝ} (ht : t ∈ Icc 0 T) : 0 < f t := by
  have hanti := strictAntiOn_of_quotient_derivative f q T hderiv hpositive
  exact hend.trans_le (hanti.antitoneOn ht ⟨ht.1.trans ht.2, le_rfl⟩ ht.2)

/-- When the imaginary part is zero, a critical-line zero is exactly a zero
of the actual real-part function. -/
theorem critical_zero_iff (F : ℂ → ℂ) (t : ℝ) (him : (F (point 0 t)).im = 0) :
    F (point 0 t) = 0 ↔ criticalValue F t = 0 := by
  constructor
  · intro h
    simp [criticalValue, h]
  · intro h
    exact Complex.ext h him

/-- The generic real zero theorem applies to the actual critical-line values
of a complex function, with no separately assumed monotonicity. -/
theorem exists_unique_critical_zero (F : ℂ → ℂ) (q : ℝ → ℝ) (T : ℝ)
    (hT : 0 < T)
    (him : ∀ t ∈ Icc 0 T, (F (point 0 t)).im = 0)
    (hderiv : ∀ t ∈ Icc 0 T, HasDerivAt (criticalValue F) (-t * q t) t)
    (hpositive : ∀ t ∈ Ioc 0 T, 0 < q t)
    (hzero : 0 < criticalValue F 0) (hend : criticalValue F T < 0) :
    ∃! t : ℝ, t ∈ Ioo 0 T ∧ F (point 0 t) = 0 := by
  obtain ⟨t, ht, hunique⟩ := exists_unique_zero_of_endpoint_signs
    (criticalValue F) q T hT hderiv hpositive hzero hend
  refine ⟨t, ⟨ht.1, (critical_zero_iff F t (him t ⟨ht.1.1.le, ht.1.2.le⟩)).mpr ht.2⟩, ?_⟩
  intro u hu
  exact hunique u ⟨hu.1,
    (critical_zero_iff F u (him u ⟨hu.1.1.le, hu.1.2.le⟩)).mp hu.2⟩

/-- Positive critical endpoint implies no complex zero on that critical
segment; the quotient theorem separately excludes off-line zeros. -/
theorem critical_nonzero_of_positive_endpoint (F : ℂ → ℂ) (q : ℝ → ℝ) (T : ℝ)
    (hderiv : ∀ t ∈ Icc 0 T, HasDerivAt (criticalValue F) (-t * q t) t)
    (hpositive : ∀ t ∈ Ioc 0 T, 0 < q t) (hend : 0 < criticalValue F T)
    {t : ℝ} (ht : t ∈ Icc 0 T) : F (point 0 t) ≠ 0 := by
  intro hz
  have hpos := positive_of_positive_endpoint (criticalValue F) q T hderiv hpositive hend ht
  simp [criticalValue, hz] at hpos

end GeneralNumberFields.FiniteHeight
