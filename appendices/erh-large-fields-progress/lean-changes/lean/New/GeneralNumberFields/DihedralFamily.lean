import Mathlib.GroupTheory.SpecificGroups.Dihedral
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
# The degree-n dihedral permutation character

This file uses Mathlib's actual `DihedralGroup n` and constructs its action on
`ZMod n`. For odd n, every reflection fixes one vertex, every nonidentity
rotation fixes no vertex, and the identity fixes all n vertices. The resulting
permutation character and its augmentation cannot be rational combinations of
the trivial and orientation characters when n > 1.

The results are group-theoretic. No Hilbert class field, Galois action, Artin
L-function, or analytic bound is constructed or postulated here.
-/

noncomputable section

namespace GeneralNumberFields.DihedralFamily

variable {n : ℕ}

/-- Rotation of the actual vertices by an element of `ZMod n`. -/
def rotation (i : ZMod n) : Equiv.Perm (ZMod n) where
  toFun x := x + i
  invFun x := x - i
  left_inv x := by simp
  right_inv x := by simp

/-- Reflection corresponding to Mathlib's convention `sr i = s * r i`. -/
def reflection (i : ZMod n) : Equiv.Perm (ZMod n) where
  toFun x := -x - i
  invFun x := -x - i
  left_inv x := by ring
  right_inv x := by ring

/-- The vertex action of the actual dihedral group, including its multiplication law. -/
def vertexAction : DihedralGroup n →* Equiv.Perm (ZMod n) where
  toFun
    | .r i => rotation i
    | .sr i => reflection i
  map_one' := by ext x; change x + (0 : ZMod n) = x; simp
  map_mul' := by
    rintro (i | i) (j | j) <;> ext x <;>
      simp [DihedralGroup.r_mul_r, DihedralGroup.r_mul_sr,
        DihedralGroup.sr_mul_r, DihedralGroup.sr_mul_sr,
        rotation, reflection, Equiv.Perm.mul_apply] <;> ring

@[simp] theorem vertexAction_rotation (i x : ZMod n) :
    vertexAction (.r i) x = x + i := rfl

@[simp] theorem vertexAction_reflection (i x : ZMod n) :
    vertexAction (.sr i) x = -x - i := rfl

/-- The quotient character for the rotation subgroup of index two. -/
def orientationCharacter : DihedralGroup n →* ℚ where
  toFun
    | .r _ => 1
    | .sr _ => -1
  map_one' := rfl
  map_mul' := by rintro (i | i) (j | j) <;> norm_num

@[simp] theorem orientation_rotation (i : ZMod n) :
    orientationCharacter (.r i) = 1 := rfl

@[simp] theorem orientation_reflection (i : ZMod n) :
    orientationCharacter (.sr i) = -1 := rfl

/-- Fixed points counted in the actual vertex action. -/
def fixedPointCount [NeZero n] (g : DihedralGroup n) : ℕ :=
  (Finset.univ.filter fun x : ZMod n ↦ vertexAction g x = x).card

/-- The natural degree-n permutation character. -/
def permutationCharacter [NeZero n] (g : DihedralGroup n) : ℚ := fixedPointCount g

/-- The character after removing the constant summand. -/
def augmentationCharacter [NeZero n] (g : DihedralGroup n) : ℚ :=
  permutationCharacter g - 1

@[simp] theorem fixedPointCount_one [NeZero n] :
    fixedPointCount (1 : DihedralGroup n) = n := by
  simp [fixedPointCount, ZMod.card]

theorem fixedPointCount_rotation [NeZero n] (i : ZMod n) (hi : i ≠ 0) :
    fixedPointCount (.r i) = 0 := by
  simp [fixedPointCount, hi]

/-- Doubling is a bijection of the vertices for every odd modulus. -/
theorem doubling_bijective [NeZero n] (hn : Odd n) :
    Function.Bijective (fun x : ZMod n ↦ x + x) := by
  have hinj : Function.Injective (fun x : ZMod n ↦ x + x) := by
    intro x y hxy
    apply sub_eq_zero.mp
    apply (ZMod.add_self_eq_zero_iff_eq_zero hn).mp
    linear_combination hxy
  exact ⟨hinj, Finite.surjective_of_injective hinj⟩

/-- A reflection has exactly one fixed vertex when n is odd. -/
theorem fixedPointCount_reflection [NeZero n] (hn : Odd n) (i : ZMod n) :
    fixedPointCount (.sr i) = 1 := by
  obtain ⟨a, ha⟩ := (doubling_bijective hn).surjective (-i)
  have hfixed (x : ZMod n) : vertexAction (.sr i) x = x ↔ x = a := by
    simp only [vertexAction_reflection]
    constructor
    · intro hx
      apply sub_eq_zero.mp
      apply (ZMod.add_self_eq_zero_iff_eq_zero hn).mp
      linear_combination -hx - ha
    · rintro rfl
      linear_combination -ha
  simp only [fixedPointCount, hfixed]
  apply Finset.card_eq_one.mpr
  refine ⟨a, ?_⟩
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]

@[simp] theorem permutationCharacter_one [NeZero n] :
    permutationCharacter (1 : DihedralGroup n) = n := by
  simp [permutationCharacter]

theorem permutationCharacter_rotation [NeZero n] (i : ZMod n) (hi : i ≠ 0) :
    permutationCharacter (.r i) = 0 := by
  simp [permutationCharacter, fixedPointCount_rotation i hi]

theorem permutationCharacter_reflection [NeZero n] (hn : Odd n) (i : ZMod n) :
    permutationCharacter (.sr i) = 1 := by
  simp [permutationCharacter, fixedPointCount_reflection hn i]

@[simp] theorem augmentationCharacter_one [NeZero n] :
    augmentationCharacter (1 : DihedralGroup n) = (n : ℚ) - 1 := by
  simp [augmentationCharacter]

theorem augmentationCharacter_rotation [NeZero n] (i : ZMod n) (hi : i ≠ 0) :
    augmentationCharacter (.r i) = -1 := by
  simp [augmentationCharacter, permutationCharacter_rotation i hi]

theorem augmentationCharacter_reflection [NeZero n] (hn : Odd n) (i : ZMod n) :
    augmentationCharacter (.sr i) = 0 := by
  simp [augmentationCharacter, permutationCharacter_reflection hn i]

/-- The local trace at every power of a nonidentity rotation for prime n. -/
theorem augmentationCharacter_rotation_pow [Fact n.Prime]
    (i : ZMod n) (hi : i ≠ 0) (m : ℕ) :
    augmentationCharacter ((.r i : DihedralGroup n) ^ m) =
      if n ∣ m then (n : ℚ) - 1 else -1 := by
  rw [DihedralGroup.r_pow]
  by_cases hm : n ∣ m
  · have hmzero : (m : ZMod n) = 0 := (ZMod.natCast_eq_zero_iff m n).mpr hm
    simp [hmzero, hm]
  · have hmzero : (m : ZMod n) ≠ 0 := by
      exact fun hzero ↦ hm ((ZMod.natCast_eq_zero_iff m n).mp hzero)
    simp [augmentationCharacter_rotation _ (mul_ne_zero hi hmzero), hm]

/-- The reflection is an involution in the actual group. -/
theorem reflection_sq (i : ZMod n) : (.sr i : DihedralGroup n) ^ 2 = 1 := by
  simp [pow_two]

theorem augmentationCharacter_reflection_even [NeZero n]
    (i : ZMod n) (k : ℕ) :
    augmentationCharacter ((.sr i : DihedralGroup n) ^ (2 * k)) = (n : ℚ) - 1 := by
  simp [pow_mul, reflection_sq]

theorem augmentationCharacter_reflection_odd [NeZero n]
    (hn : Odd n) (i : ZMod n) (k : ℕ) :
    augmentationCharacter ((.sr i : DihedralGroup n) ^ (2 * k + 1)) = 0 := by
  simp [pow_add, pow_mul, reflection_sq, augmentationCharacter_reflection hn i]

/-- The identity and any nonidentity rotation distinguish the permutation
character from every combination of the two quotient characters. -/
theorem scaled_permutation_span_forces_zero [NeZero n]
    (hn : 1 < n) (m a b : ℚ)
    (h : ∀ g : DihedralGroup n,
      m * permutationCharacter g = a + b * orientationCharacter g) : m = 0 := by
  have : Fact (1 < n) := ⟨hn⟩
  have hidentity := h 1
  have hrotation := h (.r 1)
  simp only [permutationCharacter_one, map_one, mul_one] at hidentity
  simp only [permutationCharacter_rotation 1 one_ne_zero,
    orientation_rotation, mul_zero, mul_one] at hrotation
  have hdegree : (n : ℚ) ≠ 0 := by exact_mod_cast hn.ne_zero
  have hm : m * (n : ℚ) = 0 := by linarith
  exact (mul_eq_zero.mp hm).resolve_right hdegree

theorem no_nonzero_permutation_span [NeZero n]
    (hn : 1 < n) (m : ℚ) (hm : m ≠ 0) :
    ¬ ∃ a b : ℚ, ∀ g : DihedralGroup n,
      m * permutationCharacter g = a + b * orientationCharacter g := by
  rintro ⟨a, b, h⟩
  exact hm (scaled_permutation_span_forces_zero hn m a b h)

theorem scaled_augmentation_span_forces_zero [NeZero n]
    (hn : 1 < n) (m a b : ℚ)
    (h : ∀ g : DihedralGroup n,
      m * augmentationCharacter g = a + b * orientationCharacter g) : m = 0 := by
  apply scaled_permutation_span_forces_zero hn m (a + m) b
  intro g
  have hg := h g
  unfold augmentationCharacter at hg
  linarith

/-- The dihedral relation in the actual group. -/
theorem reflection_conjugates_rotation (i : ZMod n) :
    DihedralGroup.sr 0 * .r i * .sr 0 = (.r i : DihedralGroup n)⁻¹ := by
  simp

/-- Making the reflection commute with a rotation kills that rotation when
the modulus is odd. This applies in particular to quotients with central
complex-conjugation image. -/
theorem map_rotation_eq_one_of_commute {G : Type*} [Group G]
    (hn : Odd n) (φ : DihedralGroup n →* G) (i : ZMod n)
    (hcomm : Commute (φ (.sr 0)) (φ (.r i))) : φ (.r i) = 1 := by
  have hsquare : φ (.sr 0) * φ (.sr 0) = 1 := by
    rw [← map_mul]
    simp
  have hconj : φ (.sr 0) * φ (.r i) * φ (.sr 0) = (φ (.r i))⁻¹ := by
    simpa only [map_mul, map_inv] using congrArg φ (reflection_conjugates_rotation i)
  have hcenter : φ (.sr 0) * φ (.r i) * φ (.sr 0) = φ (.r i) := by
    rw [hcomm.eq, mul_assoc, hsquare, mul_one]
  have hinv : φ (.r i) = (φ (.r i))⁻¹ := hcenter.symm.trans hconj
  have htwo : φ (.r i) ^ 2 = 1 := by
    calc
      φ (.r i) ^ 2 = φ (.r i) * φ (.r i) := pow_two _
      _ = φ (.r i) * (φ (.r i))⁻¹ := congrArg (fun x ↦ φ (.r i) * x) hinv
      _ = 1 := mul_inv_cancel _
  have horder : φ (.r i) ^ n = 1 := by
    rw [← map_pow]
    simp
  obtain ⟨k, hk⟩ := hn
  have horder' := (congrArg (fun m : ℕ ↦ φ (.r i) ^ m) hk).symm.trans horder
  simpa only [pow_add, pow_mul, htwo, one_pow, pow_one, one_mul] using horder'

/-- The reflection in every nontrivial odd dihedral group is noncentral. -/
theorem reflection_not_central (hn : Odd n) (hne : n ≠ 1) :
    (.sr 0 : DihedralGroup n) ∉ Subgroup.center (DihedralGroup n) := by
  rw [DihedralGroup.center_eq_bot_of_odd_ne_one hn hne]
  simp only [Subgroup.mem_bot, DihedralGroup.one_def]
  intro h
  cases h

end GeneralNumberFields.DihedralFamily
