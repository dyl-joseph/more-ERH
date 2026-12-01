import New.GeneralNumberFields.PureField
import Mathlib.NumberTheory.Cyclotomic.PrimitiveRoots
import Mathlib.FieldTheory.KummerExtension

/-!
# The degree-p(p-1) cyclotomic Kummer field

For every prime p, this file adjoins a p-th root of 2 to the actual field
`CyclotomicField p Q`. A norm/valuation obstruction proves irreducibility
over that base, hence relative degree p and absolute degree p(p-1).

The field is proved to be a splitting field of `X^p - 2` over Q, hence Galois.
For odd primes its signature is `(0,p(p-1)/2)` and it is not CM. The proof of
non-CM status uses the actual CM conjugation and the previously proved mixed
signature of the pure field, rather than assuming a Galois-group identification.

Its Galois-group cardinality is proved; identifying the group with the affine
group, its zeta function, and any ERH conclusion remain outside this module.
-/

noncomputable section

namespace GeneralNumberFields.CyclotomicKummerField

open Polynomial

/-- A degree obstruction to p-th roots of 2 over any number field. -/
theorem pow_ne_two_of_degree_not_dvd (K : Type*) [Field K] [NumberField K]
    (p : ℕ) (hdegree : ¬ p ∣ Module.finrank ℚ K) (b : K) : b ^ p ≠ 2 := by
  intro h
  have hnorm := congrArg (Algebra.norm ℚ) h
  have hnormtwo : Algebra.norm ℚ (2 : K) = (2 : ℚ) ^ Module.finrank ℚ K := by
    simpa only [Nat.cast_ofNat] using Algebra.norm_natCast (R := ℚ) (S := K) 2
  rw [map_pow, hnormtwo] at hnorm
  have hv := congrArg (padicValRat 2) hnorm
  simp only [padicValRat.pow] at hv
  have htwo : padicValRat 2 (2 : ℚ) = 1 := by
    exact_mod_cast padicValRat.self (by norm_num : 1 < 2)
  rw [htwo, mul_one] at hv
  have hdiv : (p : ℤ) ∣ (Module.finrank ℚ K : ℤ) :=
    ⟨padicValRat 2 (Algebra.norm ℚ b), hv.symm⟩
  exact hdegree (by exact_mod_cast hdiv)

abbrev Base (p : ℕ) := CyclotomicField p ℚ

instance cyclotomic_base (p : ℕ) : IsCyclotomicExtension {p} ℚ (Base p) :=
  CyclotomicField.instIsCyclotomicExtensionSingletonNatSetOfCharZero p ℚ

theorem base_degree (p : ℕ) [Fact p.Prime] : Module.finrank ℚ (Base p) = p - 1 := by
  have : NeZero p := ⟨(Fact.out : p.Prime).ne_zero⟩
  change Module.finrank ℚ (CyclotomicField p ℚ) = p - 1
  rw [IsCyclotomicExtension.finrank (CyclotomicField p ℚ)
    (Polynomial.cyclotomic.irreducible_rat (Fact.out : p.Prime).pos)]
  exact Nat.totient_prime (Fact.out : p.Prime)

def definingPolynomial (p : ℕ) : (Base p)[X] := X ^ p - C 2

theorem definingPolynomial_irreducible (p : ℕ) [Fact p.Prime] :
    Irreducible (definingPolynomial p) := by
  apply irreducible_X_pow_sub_C_of_prime (Fact.out : p.Prime)
  apply pow_ne_two_of_degree_not_dvd
  rw [base_degree]
  exact Nat.not_dvd_of_pos_of_lt (Nat.sub_pos_of_lt (Fact.out : p.Prime).one_lt)
    (Nat.sub_lt (Fact.out : p.Prime).pos (by norm_num))

instance irreducible_fact (p : ℕ) [Fact p.Prime] :
    Fact (Irreducible (definingPolynomial p)) := ⟨definingPolynomial_irreducible p⟩

/-- The actual field Q(zeta_p, 2^(1/p)), represented as an iterated adjunction. -/
abbrev KummerField (p : ℕ) := AdjoinRoot (definingPolynomial p)

instance finite_over_base (p : ℕ) [Fact p.Prime] :
    Module.Finite (Base p) (KummerField p) :=
  (AdjoinRoot.powerBasis (definingPolynomial_irreducible p).ne_zero).finite

instance number_field (p : ℕ) [Fact p.Prime] : NumberField (KummerField p) :=
  NumberField.of_module_finite (Base p) (KummerField p)

theorem relative_degree (p : ℕ) [Fact p.Prime] :
    Module.finrank (Base p) (KummerField p) = p := by
  calc
    Module.finrank (Base p) (KummerField p) =
        (AdjoinRoot.powerBasis (definingPolynomial_irreducible p).ne_zero).dim :=
      (AdjoinRoot.powerBasis (definingPolynomial_irreducible p).ne_zero).finrank
    _ = (definingPolynomial p).natDegree := rfl
    _ = p := Polynomial.natDegree_X_pow_sub_C 2

theorem absolute_degree (p : ℕ) [Fact p.Prime] :
    Module.finrank ℚ (KummerField p) = p * (p - 1) := by
  rw [← Module.finrank_mul_finrank ℚ (Base p) (KummerField p), base_degree, relative_degree]
  exact Nat.mul_comm _ _

theorem absolute_degree_101 : Module.finrank ℚ (KummerField 101) = 10100 := by
  simpa using absolute_degree 101

theorem absolute_degree_1009 : Module.finrank ℚ (KummerField 1009) = 1017072 := by
  simpa using absolute_degree 1009


/-- The Kummer tower splits the defining binomial over its cyclotomic base. -/
theorem relative_splitting (p : ℕ) [Fact p.Prime] :
    IsSplittingField (Base p) (KummerField p) (definingPolynomial p) := by
  have : NeZero p := ⟨(Fact.out : p.Prime).ne_zero⟩
  have hζ : (primitiveRoots p (Base p)).Nonempty := by
    refine ⟨IsCyclotomicExtension.zeta p ℚ (Base p), ?_⟩
    exact (mem_primitiveRoots (Fact.out : p.Prime).pos).mpr
      (IsCyclotomicExtension.zeta_spec p ℚ (Base p))
  exact isSplittingField_AdjoinRoot_X_pow_sub_C hζ (definingPolynomial_irreducible p)

/-- A useful intermediate splitting-field construction over Q. -/
theorem product_splitting (p : ℕ) [Fact p.Prime] :
    IsSplittingField ℚ (KummerField p)
      ((X ^ p - 1) * PureField.definingPolynomial p) := by
  have : NeZero p := ⟨(Fact.out : p.Prime).ne_zero⟩
  have : IsSplittingField ℚ (Base p) (X ^ p - 1) :=
    IsCyclotomicExtension.isSplittingField_X_pow_sub_one p ℚ (Base p)
  have : IsSplittingField (Base p) (KummerField p)
      ((PureField.definingPolynomial p).map (algebraMap ℚ (Base p))) := by
    simpa [PureField.definingPolynomial, definingPolynomial]
      using relative_splitting p
  apply Polynomial.IsSplittingField.mul (K := Base p)
  · simpa only [C.map_one] using X_pow_sub_C_ne_zero (Fact.out : p.Prime).pos (1 : ℚ)
  · exact (PureField.definingPolynomial_irreducible p Fact.out).ne_zero

/-- The distinguished p-th root of 2 in the Kummer field. -/
def root (p : ℕ) : KummerField p := AdjoinRoot.root (definingPolynomial p)

set_option backward.isDefEq.respectTransparency false in
theorem root_pow (p : ℕ) : root p ^ p = 2 := by
  have h := root_X_pow_sub_C_pow p (2 : Base p)
  simpa only [KummerField, definingPolynomial, root, map_ofNat] using h

/-- The cyclotomic Kummer tower is the actual splitting field of `X^p - 2` over Q.
The p-th roots of unity are ratios of roots, so adjoining them adds no separate
generator to the field generated by all roots. -/
theorem absolute_splitting (p : ℕ) [Fact p.Prime] :
    IsSplittingField ℚ (KummerField p) (PureField.definingPolynomial p) := by
  have hp : p.Prime := Fact.out
  have hzero : PureField.definingPolynomial p ≠ 0 :=
    (PureField.definingPolynomial_irreducible p hp).ne_zero
  have hroot : root p ≠ 0 := by
    intro h
    have hpow := root_pow p
    simp [h, hp.ne_zero] at hpow
  have hmem (x : KummerField p) (hx : x ^ p = 2) :
      x ∈ (PureField.definingPolynomial p).rootSet (KummerField p) := by
    rw [Polynomial.mem_rootSet_of_ne hzero]
    simpa [PureField.definingPolynomial] using sub_eq_zero.mpr hx
  apply isSplittingField_iff_intermediateField.mpr
  constructor
  · have := relative_splitting p
    have h := IsSplittingField.splits (KummerField p) (definingPolynomial p)
    change ((X ^ p - C (2 : Base p)).map (algebraMap (Base p) (KummerField p))).Splits at h
    rw [Polynomial.map_sub, Polynomial.map_pow, Polynomial.map_X,
      Polynomial.map_C, map_ofNat] at h
    simpa [PureField.definingPolynomial] using h
  · let N := IntermediateField.adjoin ℚ
        ((PureField.definingPolynomial p).rootSet (KummerField p))
    have hN : root p ∈ N := IntermediateField.subset_adjoin _ _ (hmem _ (root_pow p))
    have hprod := (isSplittingField_iff_intermediateField.mp (product_splitting p)).2
    apply top_unique
    rw [← hprod]
    apply IntermediateField.adjoin_le_iff.mpr
    intro x hx
    have hx' : (x ^ p - 1) * (x ^ p - 2) = 0 := by
      simpa [PureField.definingPolynomial] using (Polynomial.mem_rootSet'.mp hx).2
    rcases mul_eq_zero.mp hx' with hx' | hx'
    · have hxpow : x ^ p = 1 := sub_eq_zero.mp hx'
      have hmul : x * root p ∈ N := by
        apply IntermediateField.subset_adjoin
        apply hmem
        rw [mul_pow, hxpow, root_pow, one_mul]
      have hdiv := N.div_mem hmul hN
      simpa [hroot] using hdiv
    · exact IntermediateField.subset_adjoin _ _ (hmem _ (sub_eq_zero.mp hx'))

/-- Separability in characteristic zero turns the splitting field into a Galois extension. -/
theorem galois_over_rat (p : ℕ) [Fact p.Prime] : IsGalois ℚ (KummerField p) := by
  have := absolute_splitting p
  have : Normal ℚ (KummerField p) := Normal.of_isSplittingField (PureField.definingPolynomial p)
  exact ⟨⟩

/-- The actual automorphism group has the expected order, without identifying its group law. -/
theorem galois_group_card (p : ℕ) [Fact p.Prime] :
    Nat.card (KummerField p ≃ₐ[ℚ] KummerField p) = p * (p - 1) := by
  have := galois_over_rat p
  rw [IsGalois.card_aut_eq_finrank, absolute_degree]

/-- The included primitive p-th root of unity excludes real places for p > 2. -/
theorem nrRealPlaces_eq_zero (p : ℕ) [Fact p.Prime] (hp : 2 < p) :
    NumberField.InfinitePlace.nrRealPlaces (KummerField p) = 0 := by
  have : NeZero p := ⟨(Fact.out : p.Prime).ne_zero⟩
  exact NumberField.InfinitePlace.IsPrimitiveRoot.nrRealPlaces_eq_zero_of_two_lt hp
    ((IsCyclotomicExtension.zeta_spec p ℚ (Base p)).map_of_injective
      (algebraMap (Base p) (KummerField p)).injective)

theorem signature (p : ℕ) [Fact p.Prime] (hp : 2 < p) :
    NumberField.InfinitePlace.nrRealPlaces (KummerField p) = 0 ∧
    NumberField.InfinitePlace.nrComplexPlaces (KummerField p) = p * (p - 1) / 2 := by
  refine ⟨nrRealPlaces_eq_zero p hp, ?_⟩
  have h := NumberField.InfinitePlace.card_add_two_mul_card_eq_rank (KummerField p)
  rw [nrRealPlaces_eq_zero p hp, absolute_degree] at h
  omega

theorem signature_1009 :
    NumberField.InfinitePlace.nrRealPlaces (KummerField 1009) = 0 ∧
    NumberField.InfinitePlace.nrComplexPlaces (KummerField 1009) = 508536 := by
  exact signature 1009 (by norm_num)

/-- No CM number field contains a p-th root of 2 for an odd prime p.
If p = 2k+1 and alpha^p = 2, then beta = alpha * conj(alpha) lies in the maximal
totally real subfield, beta^p = 4, and beta^(k+1)/2 is a p-th root of 2 there.
This would embed the mixed-signature pure field into a totally real field. -/
theorem not_cm_of_root_pow (K : Type*) [Field K] [NumberField K]
    (p : ℕ) [Fact p.Prime] (hp : Odd p) (α : K) (hα : α ^ p = 2) :
    ¬ NumberField.IsCMField K := by
  intro hCM
  have := hCM
  let c := NumberField.IsCMField.complexConj K
  let β : NumberField.maximalRealSubfield K := ⟨α * c α, by
    apply (NumberField.IsCMField.complexConj_eq_self_iff K _).mp
    dsimp only [c]
    rw [map_mul, NumberField.IsCMField.complexConj_apply_apply]
    exact mul_comm _ _⟩
  have hβ : β ^ p = 4 := by
    apply Subtype.ext
    change (α * c α) ^ p = 4
    rw [mul_pow, ← map_pow, hα, map_ofNat]
    norm_num
  obtain ⟨k, hk⟩ := hp
  let γ : NumberField.maximalRealSubfield K := β ^ (k + 1) / 2
  have hγ : γ ^ p = 2 := by
    dsimp only [γ]
    rw [div_pow, ← pow_mul, Nat.mul_comm (k + 1) p, pow_mul, hβ]
    have hk' : 2 * (k + 1) = p + 1 := by omega
    rw [show (4 : NumberField.maximalRealSubfield K) = 2 ^ 2 by norm_num,
      ← pow_mul, hk', pow_succ]
    exact mul_div_cancel_left₀ 2 (pow_ne_zero _ (by norm_num))
  let e : PureField.FieldOfDegree p →ₐ[ℚ] NumberField.maximalRealSubfield K :=
    AdjoinRoot.liftAlgHom (PureField.definingPolynomial p) (Algebra.ofId _ _) γ (by
      simpa [PureField.definingPolynomial] using sub_eq_zero.mpr hγ)
  let : Algebra (PureField.FieldOfDegree p) (NumberField.maximalRealSubfield K) :=
    e.toRingHom.toAlgebra
  have : Algebra.IsAlgebraic (PureField.FieldOfDegree p) (NumberField.maximalRealSubfield K) :=
    Algebra.IsAlgebraic.tower_top (K := ℚ) _
  have hreal := NumberField.IsTotallyReal.of_algebra (PureField.FieldOfDegree p)
    (NumberField.maximalRealSubfield K)
  exact PureField.not_totally_real p ⟨k, hk⟩ hreal

/-- The splitting field is non-CM for every odd prime. -/
theorem not_cm (p : ℕ) [Fact p.Prime] (hp : Odd p) :
    ¬ NumberField.IsCMField (KummerField p) :=
  not_cm_of_root_pow (KummerField p) p hp (root p) (root_pow p)

end GeneralNumberFields.CyclotomicKummerField
