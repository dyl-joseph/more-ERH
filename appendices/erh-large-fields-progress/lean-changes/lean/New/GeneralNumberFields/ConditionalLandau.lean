import Lib.Analytic.Landau

/-!
# The conditional analytic closing step

This file applies the existing `New.IsPolar.landau` theorem. The polar
representation and the eventual one-sided estimate remain explicit hypotheses.
No number-field bridge or determinant estimate is asserted.

The residue sign matters: for `r(s) = n(s)/(s(1-s))`, a natural-number zero
multiplicity gives a nonnegative real residue on `0 < s < 1`. Thus the argument
needs real-axis nonvanishing only for `s >= 1`, including the exceptional point
`1`; it does not assume the desired real-axis conclusion inside the critical
strip.
-/

namespace GeneralNumberFields.ConditionalLandau

open Filter
open scoped Topology

/-- A one-sided bound eliminates natural-number multiplicities to the right
of `β`. Between `β` and `1` the sign condition in Landau's theorem follows
from the residue formula; it is not a separate zero-free assumption. -/
theorem zero_count_eq_zero_of_polar_bound
    {u : ℝ → ℝ} {r : ℂ → ℂ} (n : ℂ → ℕ) {β C : ℝ}
    (hβ : 0 ≤ β) (hpolar : New.IsPolar u r) (hrone : r 1 = 0)
    (hres : ∀ s : ℂ, 0 < s.re → s ≠ 1 → r s = (n s : ℂ) / (s * (1 - s)))
    (hright : ∀ x : ℝ, 1 ≤ x → n (x : ℂ) = 0)
    (hbound : ∀ᶠ v : ℝ in atTop, u v ≤ C * Real.exp ((β - 1) * v))
    {ρ : ℂ} (hρ : β < ρ.re) : n ρ = 0 := by
  have hsign (x : ℝ) (hx : β < x) : 0 ≤ (r (x : ℂ)).re := by
    have hxpos : 0 < x := lt_of_le_of_lt hβ hx
    by_cases hxone : x = 1
    · subst x
      simpa only [Complex.ofReal_one, hrone, Complex.zero_re] using (le_rfl : (0 : ℝ) ≤ 0)
    have hxoneC : (x : ℂ) ≠ 1 := by exact_mod_cast hxone
    rw [hres (x : ℂ) (by simpa only [Complex.ofReal_re] using hxpos) hxoneC]
    by_cases hxright : 1 ≤ x
    · rw [hright x hxright]
      simp
    · have hxlt : x < 1 := lt_of_not_ge hxright
      have hcast : (n (x : ℂ) : ℂ) / ((x : ℂ) * (1 - (x : ℂ))) =
          Complex.ofReal ((n (x : ℂ) : ℝ) / (x * (1 - x))) := by
        push_cast
        rfl
      rw [hcast, Complex.ofReal_re]
      exact div_nonneg (Nat.cast_nonneg _) (mul_nonneg hxpos.le (sub_nonneg.mpr hxlt.le))
  have hzero : r ρ = 0 := hpolar.landau hβ hsign hbound hρ
  by_cases hρone : ρ = 1
  · subst ρ
    simpa only [Complex.ofReal_one] using hright 1 le_rfl
  have hρpos : 0 < ρ.re := lt_of_le_of_lt hβ hρ
  have hρzero : ρ ≠ 0 := by
    intro h
    simp only [h, Complex.zero_re, lt_self_iff_false] at hρpos
  have hden : ρ * (1 - ρ) ≠ 0 := mul_ne_zero hρzero (sub_ne_zero.mpr (Ne.symm hρone))
  rw [hres ρ hρpos hρone] at hzero
  by_contra hn
  exact div_ne_zero (Nat.cast_ne_zero.mpr hn) hden hzero

/-- The same implication for the actual analytic order of an entire function.
Its nonvanishing on the real ray `[1, infinity)` also ensures its vanishing
orders are finite. No nonvanishing in the critical strip is assumed. -/
theorem nonvanishing_of_polar_bound
    {u : ℝ → ℝ} {r f : ℂ → ℂ} {β C : ℝ}
    (hβ : 0 ≤ β) (hf : Differentiable ℂ f)
    (hpolar : New.IsPolar u r) (hrone : r 1 = 0)
    (hres : ∀ s : ℂ, 0 < s.re → s ≠ 1 →
      r s = (analyticOrderNatAt f s : ℂ) / (s * (1 - s)))
    (hright : ∀ x : ℝ, 1 ≤ x → f (x : ℂ) ≠ 0)
    (hbound : ∀ᶠ v : ℝ in atTop, u v ≤ C * Real.exp ((β - 1) * v))
    {ρ : ℂ} (hρ : β < ρ.re) : f ρ ≠ 0 := by
  have hfinite (s : ℂ) : analyticOrderAt f s ≠ ⊤ := by
    intro htop
    have hfun : f = 0 :=
      (AnalyticOnNhd.analyticOrderAt_eq_top_iff_eq_zero s (fun z ↦ hf.analyticAt z)).mp htop
    exact hright 2 (by norm_num) (by simpa using congrFun hfun (2 : ℂ))
  have hiff (s : ℂ) : analyticOrderNatAt f s = 0 ↔ f s ≠ 0 := by
    rw [← (hf.analyticAt s).analyticOrderAt_eq_zero,
      ← Nat.cast_analyticOrderNatAt (hfinite s), Nat.cast_eq_zero]
  apply (hiff ρ).mp
  exact zero_count_eq_zero_of_polar_bound (analyticOrderNatAt f) hβ hpolar hrone hres
    (fun x hx ↦ (hiff x).mpr (hright x hx)) hbound hρ

/-- Bounds of exponent `-1/2 + ε` for every positive `ε` imply nonvanishing
throughout `Re s > 1/2`, once the polar representation has been supplied. -/
theorem nonvanishing_right_half_of_polar_bounds
    {u : ℝ → ℝ} {r f : ℂ → ℂ}
    (hf : Differentiable ℂ f) (hpolar : New.IsPolar u r) (hrone : r 1 = 0)
    (hres : ∀ s : ℂ, 0 < s.re → s ≠ 1 →
      r s = (analyticOrderNatAt f s : ℂ) / (s * (1 - s)))
    (hright : ∀ x : ℝ, 1 ≤ x → f (x : ℂ) ≠ 0)
    (hbounds : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ,
      ∀ᶠ v : ℝ in atTop, u v ≤ C * Real.exp ((-(1 / 2 : ℝ) + ε) * v))
    {ρ : ℂ} (hρ : 1 / 2 < ρ.re) : f ρ ≠ 0 := by
  let ε : ℝ := (ρ.re - 1 / 2) / 2
  have hε : 0 < ε := by dsimp [ε]; linarith
  obtain ⟨C, hC⟩ := hbounds ε hε
  let β : ℝ := 1 / 2 + ε
  have hβ : 0 ≤ β := by dsimp [β]; linarith
  have hρβ : β < ρ.re := by dsimp [β, ε]; linarith
  have hexponent : -(1 / 2 : ℝ) + ε = β - 1 := by dsimp [β]; ring
  apply nonvanishing_of_polar_bound hβ hf hpolar hrone hres hright
    (C := C) (ρ := ρ) (hρ := hρβ)
  simpa only [hexponent] using hC

end GeneralNumberFields.ConditionalLandau
