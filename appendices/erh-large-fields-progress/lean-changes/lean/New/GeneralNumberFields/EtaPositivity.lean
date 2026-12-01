import Mathlib.NumberTheory.ModularForms.DedekindEta
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Algebra.InfiniteSum.Order

/-!
# Positivity of the level-23 eta kernel

The eta function is Mathlib's actual Dedekind eta function. We identify its
restriction to the positive imaginary axis with a positive real product.
The Mellin-integral result has an explicit integrability hypothesis. Neither
the modular transformation, the Mellin/L-series identity, nor ERH is asserted
as a formal theorem here.
-/

noncomputable section

open scoped Real
open Set MeasureTheory

namespace GeneralNumberFields.EtaPositivity

def etaReal (y : ℝ) : ℝ :=
  Real.exp (-Real.pi * y / 12) *
    ∏' n : ℕ, (1 - Real.exp (-2 * Real.pi * y) ^ (n + 1))

theorem eta_imaginary_eq (y : ℝ) :
    ModularForm.eta ((y : ℂ) * Complex.I) = (etaReal y : ℂ) := by
  have hprod :
      ((∏' n : ℕ, (1 - Real.exp (-2 * Real.pi * y) ^ (n + 1)) : ℝ) : ℂ) =
        ∏' n : ℕ, ((1 - Real.exp (-2 * Real.pi * y) ^ (n + 1) : ℝ) : ℂ) :=
    Complex.isometry_ofReal.isClosedEmbedding.map_tprod
      (g := Complex.ofRealHom) _
  have hexp :
      2 * (Real.pi : ℂ) * Complex.I * ((y : ℂ) * Complex.I) =
        ((-2 * Real.pi * y : ℝ) : ℂ) := by
    push_cast
    calc
      _ = 2 * (Real.pi : ℂ) * (y : ℂ) * (Complex.I * Complex.I) := by ring
      _ = _ := by rw [Complex.I_mul_I]; ring
  have hexp24 :
      2 * (Real.pi : ℂ) * Complex.I * ((y : ℂ) * Complex.I) / 24 =
        ((-Real.pi * y / 12 : ℝ) : ℂ) := by
    rw [hexp]
    push_cast
    ring
  have hq24 : Function.Periodic.qParam 24 ((y : ℂ) * Complex.I) =
      (Real.exp (-Real.pi * y / 12) : ℂ) := by
    unfold Function.Periodic.qParam
    norm_num only [Complex.ofReal_ofNat]
    rw [hexp24, ← Complex.ofReal_exp]
  have hq1 : Function.Periodic.qParam 1 ((y : ℂ) * Complex.I) =
      (Real.exp (-2 * Real.pi * y) : ℂ) := by
    unfold Function.Periodic.qParam
    norm_num only [Complex.ofReal_one, div_one]
    rw [hexp, ← Complex.ofReal_exp]
  unfold ModularForm.eta
  change Function.Periodic.qParam 24 ((y : ℂ) * Complex.I) *
    (∏' n : ℕ, (1 - Function.Periodic.qParam 1 ((y : ℂ) * Complex.I) ^ (n + 1))) = _
  rw [hq24, hq1]
  change _ = ((Real.exp (-Real.pi * y / 12) *
    ∏' n : ℕ, (1 - Real.exp (-2 * Real.pi * y) ^ (n + 1)) : ℝ) : ℂ)
  rw [Complex.ofReal_mul, hprod]
  congr 1
  apply tprod_congr
  intro n
  push_cast
  rfl

theorem etaReal_nonneg {y : ℝ} (hy : 0 < y) : 0 ≤ etaReal y := by
  apply mul_nonneg (Real.exp_pos _).le
  apply tprod_nonneg
  intro n
  apply sub_nonneg.mpr
  apply pow_le_one₀ (Real.exp_pos _).le
  exact (Real.exp_le_one_iff).mpr (by nlinarith [Real.pi_pos])

theorem etaReal_pos {y : ℝ} (hy : 0 < y) : 0 < etaReal y := by
  have hz : (y : ℂ) * Complex.I ∈ UpperHalfPlane.upperHalfPlaneSet := by
    simpa using hy
  have hn := ModularForm.eta_ne_zero hz
  rw [eta_imaginary_eq] at hn
  exact lt_of_le_of_ne (etaReal_nonneg hy) (fun h => hn (by simp [← h]))

def level23Kernel (y : ℝ) : ℝ := etaReal y * etaReal (23 * y)

theorem level23Kernel_pos {y : ℝ} (hy : 0 < y) : 0 < level23Kernel y :=
  mul_pos (etaReal_pos hy) (etaReal_pos (by positivity))

theorem level23Kernel_eq_eta_product (y : ℝ) :
    (level23Kernel y : ℂ) =
      ModularForm.eta ((y : ℂ) * Complex.I) *
        ModularForm.eta (((23 * y : ℝ) : ℂ) * Complex.I) := by
  change ((etaReal y * etaReal (23 * y) : ℝ) : ℂ) = _
  rw [Complex.ofReal_mul]
  exact congrArg₂ (fun a b : ℂ => a * b)
    (eta_imaginary_eq y).symm (eta_imaginary_eq (23 * y)).symm

def realMellin (s : ℝ) : ℝ :=
  ∫ y in Ioi (0 : ℝ), level23Kernel y * y ^ (s - 1)

theorem realMellin_pos (s : ℝ)
    (hi : IntegrableOn (fun y : ℝ => level23Kernel y * y ^ (s - 1)) (Ioi 0)) :
    0 < realMellin s := by
  have hp : ∀ y ∈ Ioi (0 : ℝ), 0 < level23Kernel y * y ^ (s - 1) := by
    intro y hy
    exact mul_pos (level23Kernel_pos hy) (Real.rpow_pos_of_pos hy _)
  have ha : 0 ≤ᵐ[volume.restrict (Ioi (0 : ℝ))]
      fun y : ℝ => level23Kernel y * y ^ (s - 1) :=
    (ae_restrict_mem measurableSet_Ioi).mono (fun y hy => (hp y hy).le)
  apply (setIntegral_pos_iff_support_of_nonneg_ae ha hi).mpr
  have hs : Function.support (fun y : ℝ => level23Kernel y * y ^ (s - 1)) ∩ Ioi 0 =
      Ioi 0 := by
    apply Set.inter_eq_right.mpr
    intro y hy
    exact ne_of_gt (hp y hy)
  rw [hs]
  simp

theorem realMellin_ne_zero (s : ℝ)
    (hi : IntegrableOn (fun y : ℝ => level23Kernel y * y ^ (s - 1)) (Ioi 0)) :
    realMellin s ≠ 0 := ne_of_gt (realMellin_pos s hi)

end GeneralNumberFields.EtaPositivity
