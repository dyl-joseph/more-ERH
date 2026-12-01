import Lean.Elab.Tactic.Omega

/-!
# The integer obstruction at complex places and mixed real signatures

These definitions encode the integer pole sets of the archimedean factors
`Gamma_C(s)` and `Gamma_R(s)`. The theorems below are arithmetic statements
about those pole sets. This file does not formalize the Gamma functions,
Hecke characters, or the Kings--Sprang period and integrality theorems.

For a finite-order character the factor at a complex place is `Gamma_C(s)`;
at a real place of parity `e` it is `Gamma_R(s + e)`, with `e = 0` or `1`.
Criticality requires both the factor at `m` and the dual factor at `1 - m`
to avoid their poles. The corresponding pole-set tests are defined explicitly.
-/

universe u

namespace GeneralNumberFields
namespace Criticality

/-- The integers at which `Gamma_C` has a pole. -/
def ComplexGammaPole (m : Int) : Prop := m ≤ 0

/-- The integers at which `Gamma_R` has a pole. -/
def RealGammaPole (m : Int) : Prop := m ≤ 0 ∧ m % 2 = 0

/-- The integer pole-avoidance test for a finite-order complex local factor. -/
def ComplexCriticalInteger (m : Int) : Prop :=
  ¬ ComplexGammaPole m ∧ ¬ ComplexGammaPole (1 - m)

/-- The integer pole-avoidance test for a real local factor of parity `e`. -/
def RealCriticalInteger (e m : Int) : Prop :=
  ¬ RealGammaPole (m + e) ∧ ¬ RealGammaPole (1 - m + e)

/-- A finite-order complex local factor has no critical integer. -/
theorem not_complexCriticalInteger (m : Int) : ¬ ComplexCriticalInteger m := by
  unfold ComplexCriticalInteger ComplexGammaPole
  omega

/-- An integral shift does not create a critical integer for this pole-set test. -/
theorem not_shifted_complexCriticalInteger (w m : Int) :
    ¬ ComplexCriticalInteger (m + w) :=
  not_complexCriticalInteger (m + w)

/-- The complete integer criterion for an even real local factor. -/
theorem realCriticalInteger_even_iff (m : Int) :
    RealCriticalInteger 0 m ↔
      (0 < m ∧ m % 2 = 0) ∨ (m ≤ 0 ∧ m % 2 = 1) := by
  unfold RealCriticalInteger RealGammaPole
  omega

/-- The complete integer criterion for an odd real local factor. -/
theorem realCriticalInteger_odd_iff (m : Int) :
    RealCriticalInteger 1 m ↔
      (0 < m ∧ m % 2 = 1) ∨ (m ≤ 0 ∧ m % 2 = 0) := by
  unfold RealCriticalInteger RealGammaPole
  omega

/-- Even and odd real factors have disjoint critical-integer sets. -/
theorem not_mixedRealCriticalInteger (m : Int) :
    ¬ (RealCriticalInteger 0 m ∧ RealCriticalInteger 1 m) := by
  rw [realCriticalInteger_even_iff, realCriticalInteger_odd_iff]
  omega

/-- The finite-order archimedean pole-set criterion for a proposed signature.
The parameters are arithmetic data, not a formalized number-field signature. -/
def ArchimedeanCriticalInteger {ι : Type u}
    (complexPlaces : Nat) (realParity : ι → Int) (m : Int) : Prop :=
  (0 < complexPlaces → ComplexCriticalInteger m) ∧
    ∀ v, RealCriticalInteger (realParity v) m

/-- One complex place suffices to obstruct the pole-set criterion. -/
theorem not_archimedeanCriticalInteger_of_complexPlace
    {ι : Type u} (complexPlaces : Nat) (realParity : ι → Int)
    (hcomplex : 0 < complexPlaces) (m : Int) :
    ¬ ArchimedeanCriticalInteger complexPlaces realParity m := by
  intro h
  exact not_complexCriticalInteger m (h.1 hcomplex)

/-- Two real places of different parity suffice to obstruct the criterion. -/
theorem not_archimedeanCriticalInteger_of_mixedParity
    {ι : Type u} (complexPlaces : Nat) (realParity : ι → Int)
    (v₀ v₁ : ι) (h₀ : realParity v₀ = 0) (h₁ : realParity v₁ = 1) (m : Int) :
    ¬ ArchimedeanCriticalInteger complexPlaces realParity m := by
  intro h
  apply not_mixedRealCriticalInteger m
  constructor
  · simpa only [h₀] using h.2 v₀
  · simpa only [h₁] using h.2 v₁

end Criticality
end GeneralNumberFields
