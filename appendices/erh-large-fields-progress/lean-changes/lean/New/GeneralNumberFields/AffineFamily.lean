import Mathlib.LinearAlgebra.AffineSpace.AffineEquiv
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.GroupWithZero.Units.Fintype
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-!
# Fixed-point characters of the full affine group over a finite field

The group is Mathlib's actual `AffineEquiv K K K`, acting on the field K.
The statements apply to every finite field, including `ZMod p` for prime p.
They do not identify this group with the Galois group of any number field.
-/

noncomputable section

namespace GeneralNumberFields.AffineFamily

variable {K : Type*} [Field K]

/-- The full affine group of the one-dimensional affine space over K. -/
abbrev AffineGroup (K : Type*) [Field K] := K ≃ᵃ[K] K

/-- The scalar by which the linear part acts. -/
def slope (g : AffineGroup K) : K := g.linear 1

/-- The translation component. -/
def intercept (g : AffineGroup K) : K := g 0

/-- An actual affine equivalence acts by its slope and intercept. -/
theorem affine_formula (g : AffineGroup K) (x : K) :
    g x = slope g * x + intercept g := by
  have hlinear := g.linear.map_smul x (1 : K)
  simp only [smul_eq_mul, mul_one] at hlinear
  have h := g.map_vadd (0 : K) x
  simpa [slope, intercept, hlinear, mul_comm] using h

theorem slope_ne_zero (g : AffineGroup K) : slope g ≠ 0 := by
  intro h
  have hzero : g.linear 1 = g.linear 0 := by simpa only [slope, map_zero] using h
  exact one_ne_zero (g.linear.injective hzero)

/-- Translation as an element of the actual affine group. -/
def translation (b : K) : AffineGroup K := AffineEquiv.constVAdd K K b

@[simp] theorem translation_apply (b x : K) : translation b x = b + x := rfl

@[simp] theorem translation_linear (b : K) :
    (translation b).linear = LinearEquiv.refl K K := rfl

@[simp] theorem slope_translation (b : K) : slope (translation b) = 1 := rfl

@[simp] theorem intercept_translation (b : K) : intercept (translation b) = b := by
  simp [intercept]

/-- Construct an affine transformation from its invertible slope and intercept. -/
def affine (a : Kˣ) (b : K) : AffineGroup K :=
  translation b * AffineEquiv.homothetyUnitsMulHom (0 : K) a

@[simp] theorem affine_apply (a : Kˣ) (b x : K) : affine a b x = (a : K) * x + b := by
  change b + AffineMap.homothety (0 : K) (a : K) x = (a : K) * x + b
  simp [AffineMap.homothety_apply, smul_eq_mul, add_comm]

@[simp] theorem intercept_affine (a : Kˣ) (b : K) : intercept (affine a b) = b := by
  simp [intercept]

@[simp] theorem slope_affine (a : Kˣ) (b : K) : slope (affine a b) = (a : K) := by
  have h := affine_formula (affine a b) (1 : K)
  simp only [affine_apply, mul_one, intercept_affine] at h
  exact add_right_cancel h.symm

/-- The actual affine group is in bijection with its slope/intercept pairs. -/
def coefficientEquiv : AffineGroup K ≃ Kˣ × K where
  toFun g := (Units.mk0 (slope g) (slope_ne_zero g), intercept g)
  invFun p := affine p.1 p.2
  left_inv g := by
    ext x
    simpa only [affine_apply, Units.val_mk0] using (affine_formula g x).symm
  right_inv := by
    rintro ⟨a, b⟩
    apply Prod.ext
    · apply Units.ext
      simp
    · simp

theorem nat_card_affine_group :
    Nat.card (AffineGroup K) = Nat.card K * (Nat.card K - 1) := by
  rw [Nat.card_congr coefficientEquiv, Nat.card_prod, Nat.card_units]
  exact Nat.mul_comm _ _

/-- For every prime p, the full affine group has order p(p-1). -/
theorem nat_card_affine_zmod (p : ℕ) [Fact p.Prime] :
    Nat.card (AffineGroup (ZMod p)) = p * (p - 1) := by
  simp [nat_card_affine_group]

/-- Negation, modeled as the actual affine reflection about zero. -/
def reflection : AffineGroup K := AffineEquiv.pointReflection K (0 : K)

@[simp] theorem reflection_apply (x : K) : reflection x = -x := by
  change (0 - x) + 0 = -x
  simp

theorem reflection_sq : (reflection : AffineGroup K) ^ 2 = 1 := by
  ext x
  change reflection (reflection x) = x
  simp

theorem reflection_conjugates_translation (b : K) :
    reflection * translation b * reflection = translation (-b) := by
  ext x
  change reflection (translation b (reflection x)) = translation (-b) x
  simp [add_comm]

/-- In odd characteristic the reflection fails to commute with every
nonidentity translation, so it cannot be a central complex-conjugation image. -/
theorem reflection_not_commute_translation (hchar : (2 : K) ≠ 0)
    (b : K) (hb : b ≠ 0) : ¬ Commute reflection (translation b) := by
  intro hcomm
  have h := congrArg (fun g : AffineGroup K ↦ g 0) hcomm.eq
  change reflection (translation b 0) = translation b (reflection 0) at h
  simp only [reflection_apply, translation_apply, neg_zero, add_zero] at h
  have htwob : (2 : K) * b = 0 := by linear_combination -h
  exact (mul_ne_zero hchar hb) htwob

/-- The number of fixed points of the actual action on K. -/
def fixedPointCount [Fintype K] (g : AffineGroup K) : ℕ := by
  classical
  exact (Finset.univ.filter fun x : K ↦ g x = x).card

def permutationCharacter [Fintype K] (g : AffineGroup K) : ℚ := fixedPointCount g

def augmentationCharacter [Fintype K] (g : AffineGroup K) : ℚ :=
  permutationCharacter g - 1

@[simp] theorem fixedPointCount_one [Fintype K] :
    fixedPointCount (1 : AffineGroup K) = Fintype.card K := by
  classical
  simp [fixedPointCount]

/-- Every nonidentity translation has no fixed point. -/
theorem fixedPointCount_translation [Fintype K] (b : K) (hb : b ≠ 0) :
    fixedPointCount (translation b) = 0 := by
  classical
  simp [fixedPointCount, hb]

/-- Every affine map whose slope differs from one has exactly one fixed point. -/
theorem fixedPointCount_slope_ne_one [Fintype K]
    (g : AffineGroup K) (ha : slope g ≠ 1) : fixedPointCount g = 1 := by
  classical
  let z : K := intercept g / (1 - slope g)
  have hden : 1 - slope g ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  have hfixed (x : K) : g x = x ↔ x = z := by
    rw [affine_formula]
    constructor
    · intro hx
      apply (eq_div_iff hden).mpr
      linear_combination -hx
    · intro hx
      have hz : z * (1 - slope g) = intercept g := by
        dsimp [z]
        exact div_mul_cancel₀ _ hden
      rw [← hx] at hz
      linear_combination -hz
  simp only [fixedPointCount, hfixed]
  apply Finset.card_eq_one.mpr
  refine ⟨z, ?_⟩
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]

@[simp] theorem permutationCharacter_one [Fintype K] :
    permutationCharacter (1 : AffineGroup K) = Fintype.card K := by
  simp [permutationCharacter]

theorem permutationCharacter_translation [Fintype K] (b : K) (hb : b ≠ 0) :
    permutationCharacter (translation b) = 0 := by
  simp [permutationCharacter, fixedPointCount_translation b hb]

theorem permutationCharacter_slope_ne_one [Fintype K]
    (g : AffineGroup K) (ha : slope g ≠ 1) : permutationCharacter g = 1 := by
  simp [permutationCharacter, fixedPointCount_slope_ne_one g ha]

@[simp] theorem augmentationCharacter_one [Fintype K] :
    augmentationCharacter (1 : AffineGroup K) = (Fintype.card K : ℚ) - 1 := by
  simp [augmentationCharacter]

theorem augmentationCharacter_translation [Fintype K] (b : K) (hb : b ≠ 0) :
    augmentationCharacter (translation b) = -1 := by
  simp [augmentationCharacter, permutationCharacter_translation b hb]

theorem augmentationCharacter_slope_ne_one [Fintype K]
    (g : AffineGroup K) (ha : slope g ≠ 1) : augmentationCharacter g = 0 := by
  simp [augmentationCharacter, permutationCharacter_slope_ne_one g ha]

/-- No nonzero multiple of the permutation character depends only on the
linear part. This covers arbitrary combinations of characters inflated from
the multiplicative quotient, without a bound on the number of summands. -/
theorem scaled_permutation_linear_factor_forces_zero [Fintype K]
    (m : ℚ) (A : (K ≃ₗ[K] K) → ℚ)
    (h : ∀ g : AffineGroup K, m * permutationCharacter g = A g.linear) : m = 0 := by
  have hidentity := h 1
  have htranslation := h (translation (1 : K))
  simp only [permutationCharacter_one] at hidentity
  simp only [permutationCharacter_translation (1 : K) one_ne_zero, mul_zero,
    translation_linear] at htranslation
  have hdegree : (Fintype.card K : ℚ) ≠ 0 := by
    exact_mod_cast Fintype.card_ne_zero
  have hm : m * (Fintype.card K : ℚ) = 0 := by
    exact hidentity.trans htranslation.symm
  exact (mul_eq_zero.mp hm).resolve_right hdegree

theorem scaled_augmentation_linear_factor_forces_zero [Fintype K]
    (m : ℚ) (A : (K ≃ₗ[K] K) → ℚ)
    (h : ∀ g : AffineGroup K, m * augmentationCharacter g = A g.linear) : m = 0 := by
  apply scaled_permutation_linear_factor_forces_zero m (fun L ↦ A L + m)
  intro g
  have hg := h g
  unfold augmentationCharacter at hg
  linarith

end GeneralNumberFields.AffineFamily
