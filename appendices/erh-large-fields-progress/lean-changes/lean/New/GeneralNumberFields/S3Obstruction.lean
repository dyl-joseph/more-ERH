import Mathlib.GroupTheory.Perm.Sign
import Mathlib.Tactic.Linarith

/-!
# The explicit S3 obstruction to a two-character factorization

The group here is the actual permutation group `Equiv.Perm (Fin 3)`. Its
permutation character is defined by counting fixed points, and the sign
character uses `Equiv.Perm.sign`. The identity and a three-cycle have the
same sign but different numbers of fixed points. Consequently no nonzero
rational multiple of this permutation character, or its standard summand,
is a rational linear combination of the trivial and sign characters.

A separate certificate shows that the chosen transposition does not commute
with the three-cycle. Under any group homomorphism where their images do
commute, the three-cycle must be killed. This is an exact group-theoretic
obstruction; no Galois group, number field, Artin L-function, or zeta
factorization is constructed or identified by this file.
-/

noncomputable section

namespace GeneralNumberFields.S3Obstruction

abbrev S3 := Equiv.Perm (Fin 3)

/-- The transposition exchanging the first two letters. -/
def transposition : S3 := Equiv.swap 0 1

/-- The cycle sending `0` to `1`, `1` to `2`, and `2` to `0`. -/
def threeCycle : S3 := Equiv.swap 0 1 * Equiv.swap 1 2

/-- The fixed-point count of the actual action on three letters. -/
def fixedPointCount (σ : S3) : ℕ :=
  (Finset.univ.filter fun i : Fin 3 ↦ σ i = i).card

/-- The rational-valued permutation character, given by its fixed-point count. -/
def permutationCharacter (σ : S3) : ℚ := fixedPointCount σ

/-- The rational-valued sign character of the actual permutation. -/
def signCharacter (σ : S3) : ℚ := ((Equiv.Perm.sign σ : ℤˣ) : ℤ)

/-- The character obtained by removing the constant subspace. -/
def standardCharacter (σ : S3) : ℚ := permutationCharacter σ - 1

@[simp] theorem fixedPointCount_one : fixedPointCount 1 = 3 := by decide

@[simp] theorem fixedPointCount_transposition : fixedPointCount transposition = 1 := by decide

@[simp] theorem fixedPointCount_threeCycle : fixedPointCount threeCycle = 0 := by decide

@[simp] theorem permutationCharacter_one : permutationCharacter 1 = 3 := by
  simp [permutationCharacter]

@[simp] theorem permutationCharacter_transposition : permutationCharacter transposition = 1 := by
  simp [permutationCharacter]

@[simp] theorem permutationCharacter_threeCycle : permutationCharacter threeCycle = 0 := by
  simp [permutationCharacter]

@[simp] theorem signCharacter_one : signCharacter 1 = 1 := by
  simp [signCharacter]

@[simp] theorem signCharacter_transposition : signCharacter transposition = -1 := by
  norm_num [signCharacter, transposition, Equiv.Perm.sign_swap]

@[simp] theorem signCharacter_threeCycle : signCharacter threeCycle = 1 := by
  norm_num [signCharacter, threeCycle, Equiv.Perm.sign_swap]

/-- Even the identity and the three-cycle rule out a nonzero scaled
permutation character in the span of the trivial and sign characters. -/
theorem scaled_permutation_span_forces_zero (n a b : ℚ)
    (h : ∀ σ : S3, n * permutationCharacter σ = a + b * signCharacter σ) : n = 0 := by
  have hidentity := h 1
  have hcycle := h threeCycle
  simp only [permutationCharacter_one, signCharacter_one, mul_one] at hidentity
  simp only [permutationCharacter_threeCycle, signCharacter_threeCycle,
    mul_zero, mul_one] at hcycle
  linarith

/-- There is no finite signed-power identity at the level of these characters
with a nonzero coefficient on the cubic permutation character. -/
theorem no_nonzero_permutation_span (n : ℚ) (hn : n ≠ 0) :
    ¬ ∃ a b : ℚ, ∀ σ : S3,
      n * permutationCharacter σ = a + b * signCharacter σ := by
  rintro ⟨a, b, h⟩
  exact hn (scaled_permutation_span_forces_zero n a b h)

/-- Removing the trivial summand does not remove the obstruction. -/
theorem scaled_standard_span_forces_zero (n a b : ℚ)
    (h : ∀ σ : S3, n * standardCharacter σ = a + b * signCharacter σ) : n = 0 := by
  apply scaled_permutation_span_forces_zero n (a + n) b
  intro σ
  have hσ := h σ
  unfold standardCharacter at hσ
  linarith

/-- The selected transposition has order two. -/
theorem transposition_sq : transposition ^ 2 = 1 := by decide

/-- The selected three-cycle has order dividing three. -/
theorem threeCycle_cube : threeCycle ^ 3 = 1 := by decide

/-- Conjugation by the transposition reverses the three-cycle. -/
theorem conjugation_reverses_threeCycle :
    transposition * threeCycle * transposition = threeCycle⁻¹ := by decide

/-- Complex conjugation modeled by this transposition is not central in S3. -/
theorem transposition_not_commute_threeCycle : ¬ Commute transposition threeCycle := by
  change transposition * threeCycle ≠ threeCycle * transposition
  decide

/-- Any homomorphism making these two images commute kills the three-cycle.
In particular this holds whenever the image of the transposition is central. -/
theorem map_threeCycle_eq_one_of_commute {G : Type*} [Group G]
    (φ : S3 →* G) (hcomm : Commute (φ transposition) (φ threeCycle)) :
    φ threeCycle = 1 := by
  have hsquare : φ transposition * φ transposition = 1 := by
    have h := congrArg φ transposition_sq
    simpa only [map_pow, map_one, pow_two, map_mul] using h
  have hconj : φ transposition * φ threeCycle * φ transposition =
      (φ threeCycle)⁻¹ := by
    have h := congrArg φ conjugation_reverses_threeCycle
    simpa only [map_mul, map_inv] using h
  have hcenter : φ transposition * φ threeCycle * φ transposition = φ threeCycle := by
    rw [hcomm.eq, mul_assoc, hsquare, mul_one]
  have hinv : φ threeCycle = (φ threeCycle)⁻¹ := hcenter.symm.trans hconj
  have hsquare_cycle : (φ threeCycle) ^ 2 = 1 := by
    calc
      (φ threeCycle) ^ 2 = φ threeCycle * φ threeCycle := pow_two _
      _ = φ threeCycle * (φ threeCycle)⁻¹ := congrArg (fun x ↦ φ threeCycle * x) hinv
      _ = 1 := mul_inv_cancel _
  have hcube : (φ threeCycle) ^ 3 = 1 := by
    have h := congrArg φ threeCycle_cube
    simpa only [map_pow, map_one] using h
  calc
    φ threeCycle = (φ threeCycle) ^ 2 * φ threeCycle := by rw [hsquare_cycle, one_mul]
    _ = (φ threeCycle) ^ 3 := (pow_succ _ 2).symm
    _ = 1 := hcube

end GeneralNumberFields.S3Obstruction
