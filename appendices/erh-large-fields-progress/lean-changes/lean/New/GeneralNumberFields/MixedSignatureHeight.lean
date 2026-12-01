import New.GeneralNumberFields.FiniteHeight
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Calculus.Taylor
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

/-! Bounded-height factor transfer and the polynomial guard for the
signed Mellin certificate. The analytic identities and integral bounds
for concrete fields are not assumed as global axioms. -/

noncomputable section
open scoped BigOperators

namespace GeneralNumberFields.MixedSignatureHeight

open FiniteHeight (point)

def InStrip (T : ℝ) (s : ℂ) : Prop :=
  0 < s.re ∧ s.re < 1 ∧ |s.im| ≤ T

def RHThrough (F : ℂ → ℂ) (T : ℝ) : Prop :=
  ∀ ⦃s : ℂ⦄, InStrip T s → F s = 0 → s.re = 1 / 2

theorem rhThrough_mono {F : ℂ → ℂ} {S T : ℝ} (hST : S ≤ T)
    (h : RHThrough F T) : RHThrough F S := by
  intro s hs hz
  exact h ⟨hs.1, hs.2.1, hs.2.2.trans hST⟩ hz

theorem rhThrough_of_completion {F C M : ℂ → ℂ} {T : ℝ}
    (hC : RHThrough C T)
    (hcomplete : ∀ s, InStrip T s → C s = M s * F s) :
    RHThrough F T := by
  intro s hs hz
  exact hC hs (by simp [hcomplete s hs, hz])

theorem rhThrough_class_factor (F C M : ℂ → ℂ) (Q : ℝ → ℝ → ℝ) (T : ℝ)
    (hcomplete : ∀ s, InStrip T s → C s = M s * F s)
    (hidentity : ∀ δ τ, |δ| ≤ 1 / 2 → |τ| ≤ T →
      (C (point δ τ)).im = δ * τ * Q δ τ)
    (hpositive : ∀ δ τ, |δ| ≤ 1 / 2 → |τ| ≤ T → 0 < Q δ τ)
    (hreal : ∀ σ : ℝ, 0 ≤ σ → σ ≤ 1 → C (σ : ℂ) ≠ 0) :
    RHThrough F T := by
  apply rhThrough_of_completion _ hcomplete
  intro s hs hz
  exact FiniteHeight.zero_on_critical_line C Q T hidentity hpositive hreal
    hs.1.le hs.2.1.le hs.2.2 hz

theorem rhThrough_factorization_iff {ι : Type*} (J : Finset ι)
    (Z B : ℂ → ℂ) (L : ι → ℂ → ℂ) (T : ℝ) (m : ℕ) (hm : 0 < m)
    (hfactor : ∀ s, InStrip T s → Z s = B s * (∏ j ∈ J, L j s) ^ m) :
    RHThrough Z T ↔ RHThrough B T ∧ ∀ j ∈ J, RHThrough (L j) T := by
  classical
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · intro s hs hz
      exact h hs (by simp [hfactor s hs, hz])
    · intro j hj s hs hz
      have hp : (∏ k ∈ J, L k s) = 0 := Finset.prod_eq_zero hj hz
      exact h hs (by simp [hfactor s hs, hp, Nat.ne_of_gt hm])
  · rintro ⟨hB, hL⟩ s hs hz
    rw [hfactor s hs] at hz
    rcases mul_eq_zero.mp hz with h | h
    · exact hB hs h
    · have hp : (∏ j ∈ J, L j s) = 0 := by
        by_contra hne
        exact (pow_ne_zero m hne) h
      obtain ⟨j, hj, hzj⟩ := Finset.prod_eq_zero_iff.mp hp
      exact hL j hj hs hzj

theorem rhThrough_pair_of_factors {ι : Type*} (J : Finset ι)
    (E H A B : ℂ → ℂ) (L : ι → ℂ → ℂ) (T : ℝ)
    (hE : ∀ s, InStrip T s → E s = A s * ∏ j ∈ J, L j s)
    (hH : ∀ s, InStrip T s → H s = B s * (∏ j ∈ J, L j s) ^ 2)
    (hA : RHThrough A T) (hB : RHThrough B T)
    (hL : ∀ j ∈ J, RHThrough (L j) T) :
    RHThrough E T ∧ RHThrough H T := by
  refine ⟨?_, (rhThrough_factorization_iff J H B L T 2 (by decide) hH).mpr ⟨hB, hL⟩⟩
  apply (rhThrough_factorization_iff J E A L T 1 (by decide) ?_).mpr ⟨hA, hL⟩
  intro s hs
  simpa using hE s hs

def sincLowerSquared (z : ℝ) : ℝ :=
  1 - z / 6 + z ^ 2 / 120 - z ^ 3 / 5040

theorem sincLowerSquared_antitone {x y : ℝ} (hx : 0 ≤ x)
    (hxy : x ≤ y) (hy : y ≤ 196 / 25) :
    sincLowerSquared y ≤ sincLowerSquared x := by
  have hsum : x + y ≤ 392 / 25 := by linarith
  have hy0 : 0 ≤ y := hx.trans hxy
  have hmul : 0 ≤ x * y := mul_nonneg hx hy0
  have hterm : 0 ≤ (1/6 : ℝ) - (x+y)/120 + (x^2+x*y+y^2)/5040 := by
    nlinarith [sq_nonneg x, sq_nonneg y]
  have hm := mul_nonneg (sub_nonneg.mpr hxy) hterm
  unfold sincLowerSquared
  linarith only [hm, show (y-x)*((1/6 : ℝ)-(x+y)/120+(x^2+x*y+y^2)/5040) =
    (1-x/6+x^2/120-x^3/5040) - (1-y/6+y^2/120-y^3/5040) by ring]

theorem sincLower_bounds {x : ℝ} (hx : |x| ≤ 14/5) :
    (1/10 : ℝ) < sincLowerSquared (x^2) ∧ sincLowerSquared (x^2) ≤ 1 := by
  have hx2 : x^2 ≤ (196/25 : ℝ) := by
    obtain ⟨hl, hu⟩ := abs_le.mp hx
    nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ (14/5 : ℝ)+x by linarith)]
  refine ⟨lt_of_lt_of_le ?_ (sincLowerSquared_antitone (sq_nonneg x) hx2 le_rfl), ?_⟩
  · norm_num [sincLowerSquared]
  · simpa [sincLowerSquared] using sincLowerSquared_antitone (x := 0)
      (y := x ^ 2) (by norm_num) (sq_nonneg x) hx2

theorem sincLower_le_sin_div {x : ℝ} (hx : x ≠ 0) (hπ : |x| ≤ Real.pi) :
    sincLowerSquared (x^2) ≤ Real.sin x / x := by
  let u := |x|
  have hu : 0 < u := abs_pos.mpr hx
  have huπ : u ≤ Real.pi := hπ
  have h0 : (0 : ℝ) ≠ u := ne_of_lt hu
  have hsmooth : ContDiffOn ℝ (7 + 1 : ℕ) Real.sin (Set.uIcc 0 u) :=
    Real.contDiff_sin.contDiffOn
  obtain ⟨z, hz, hrem⟩ :=
    taylor_mean_remainder_lagrange_iteratedDeriv (n := 7) h0 hsmooth
  have hz' : z ∈ Set.Ioo 0 u := by
    simpa [Set.uIoo_of_le hu.le] using hz
  have hzsin := Real.sin_nonneg_of_nonneg_of_le_pi hz'.1.le (hz'.2.le.trans huπ)
  have h8 : iteratedDeriv 8 Real.sin = Real.sin := by
    ext w
    norm_num [show (8 : ℕ) = 2 * 4 by decide, Real.iteratedDeriv_even_sin, Pi.neg_apply]
  have hTaylor : taylorWithinEval Real.sin 7 (Set.uIcc 0 u) 0 u =
      u * sincLowerSquared (u^2) := by
    have hz0 : (0 : ℝ) ∈ Set.Icc 0 u := ⟨le_rfl, hu.le⟩
    have hwithin (n : ℕ) :
        iteratedDerivWithin n Real.sin (Set.Icc 0 u) 0 =
          iteratedDeriv n Real.sin 0 := Real.iteratedDerivWithin_sin_Icc n hu hz0
    rw [Set.uIcc_of_le hu.le]
    rw [taylorWithinEval_succ Real.sin 6, taylorWithinEval_succ Real.sin 5,
      taylorWithinEval_succ Real.sin 4, taylorWithinEval_succ Real.sin 3,
      taylorWithinEval_succ Real.sin 2, taylorWithinEval_succ Real.sin 1,
      taylorWithinEval_succ Real.sin 0, taylor_within_zero_eval]
    simp only [hwithin]
    norm_num [iteratedDeriv_succ, Real.sin_zero, Real.cos_zero, Nat.factorial,
      sincLowerSquared, smul_eq_mul, Pi.neg_apply, deriv.neg']; ring
  rw [hTaylor] at hrem
  have hn : 0 ≤ Real.sin u - u * sincLowerSquared (u^2) := by
    rw [hrem]
    change 0 ≤ iteratedDeriv 8 Real.sin z * (u - 0)^8 / (↑((8:ℕ).factorial) : ℝ)
    rw [h8]
    positivity
  have huineq : sincLowerSquared (u^2) ≤ Real.sin u / u := by
    apply (le_div_iff₀ hu).mpr
    linarith
  rcases le_or_gt 0 x with h | h
  · simpa [u, abs_of_nonneg h] using huineq
  · simpa [u, abs_of_neg h, Real.sin_neg] using huineq

theorem sinc_positive_lower {x : ℝ} (hx : x ≠ 0) (h : |x| ≤ 14/5) :
    (1/10 : ℝ) < Real.sin x / x :=
  (sincLower_bounds h).1.trans_le (sincLower_le_sin_div hx
    (h.trans (by linarith [Real.pi_gt_three])))

def sincWithOrigin (x : ℝ) : ℝ :=
  if x = 0 then 1 else Real.sin x / x

theorem sincLower_le_sincWithOrigin {x : ℝ} (h : |x| ≤ Real.pi) :
    sincLowerSquared (x^2) ≤ sincWithOrigin x := by
  by_cases hx : x = 0
  · simp [hx, sincWithOrigin, sincLowerSquared]
  · simpa [sincWithOrigin, hx] using sincLower_le_sin_div hx h

theorem reduced_form_a_bound {a b c d : ℤ}
    (ha : 0 ≤ a) (hab : -a ≤ b) (hba : b ≤ a) (hac : a ≤ c)
    (hd : d = 4*a*c-b^2) : 3*a^2 ≤ d := by
  nlinarith [mul_nonneg ha (sub_nonneg.mpr hac),
    mul_nonneg (sub_nonneg.mpr hba) (show 0 ≤ a+b by linarith)]

def reducedFormCount (d : ℕ) : ℕ :=
  ((List.range (Nat.sqrt (d / 3))).flatMap fun i =>
    let a := i + 1
    (List.range (2 * a + 1)).filter fun j =>
      let b : ℤ := (j : ℤ) - a
      let n := b.natAbs ^ 2 + d
      let c := n / (4*a)
      n % (4*a) == 0 && a ≤ c &&
        Nat.gcd (Nat.gcd a b.natAbs) c == 1 &&
        (0 ≤ b || !(b.natAbs == a || a == c))).length

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem reduced_form_counts :
    ([39, 87, 95, 335, 3863, 5879] : List ℕ).map reducedFormCount =
      [4, 6, 8, 18, 61, 101] := by decide +kernel

end GeneralNumberFields.MixedSignatureHeight
