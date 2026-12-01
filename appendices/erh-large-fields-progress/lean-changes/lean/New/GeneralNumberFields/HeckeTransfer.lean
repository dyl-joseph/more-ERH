import New.GeneralNumberFields.Transfer
import Lib.Analytic.HeckeHalfPlane

/-!
# Conditional transfer for the project's actual Hecke L-functions

The target field is arbitrary. The substantive new input is an identity of
pole-removed L-functions, together with nonvanishing of the source function.
These are explicit arguments, not literature axioms or established properties
of a new class of fields. In particular, no claim is made that Kings--Sprang
supplies such an identity or that all fields containing an imaginary quadratic
field satisfy ERH.
-/

namespace GeneralNumberFields

open NumberField New

/-- The half-plane relevant to the repository's ERH endpoint. -/
def erhHalfPlane : Set ℂ := {s | 1 / 2 < s.re}

/-- A supplied factorization transfers nonvanishing to an actual ray-class
L-function over any number field. All values, including `s = 1`, must be the
pole-removed values used by `entireRayHeckeL`. -/
theorem hecke_zeroFree_of_factorization
    (K E : Type) [Field K] [NumberField K] [Field E] [NumberField E]
    {m : Ideal (RingOfIntegers K)} {n : Ideal (RingOfIntegers E)}
    (χ : DedekindZetaZeroFree.RayClassCharacter K m)
    (ψ : DedekindZetaZeroFree.RayClassCharacter E n) (h : ℂ → ℂ)
    (hfactor : ∀ s ∈ erhHalfPlane,
      entireRayHeckeL E ψ s = entireRayHeckeL K χ s * h s)
    (hE : ZeroFreeOn erhHalfPlane (entireRayHeckeL E ψ)) :
    ZeroFreeOn erhHalfPlane (entireRayHeckeL K χ) :=
  zeroFreeOn_of_factorization hfactor hE

/-- If a meromorphic identity has only been established away from `1`, the
existing nonvanishing theorem supplies the value at `1` for a nonzero modulus.
The factorization and ERH for the source remain explicit hypotheses. -/
theorem hecke_zeroFree_of_punctured_factorization
    (K E : Type) [Field K] [NumberField K] [Field E] [NumberField E]
    {m : Ideal (RingOfIntegers K)} {n : Ideal (RingOfIntegers E)}
    (hm : m ≠ ⊥)
    (χ : DedekindZetaZeroFree.RayClassCharacter K m)
    (ψ : DedekindZetaZeroFree.RayClassCharacter E n) (h : ℂ → ℂ)
    (hfactor : ∀ s ∈ erhHalfPlane, s ≠ 1 →
      entireRayHeckeL E ψ s = entireRayHeckeL K χ s * h s)
    (hE : ZeroFreeOn erhHalfPlane (entireRayHeckeL E ψ)) :
    ZeroFreeOn erhHalfPlane (entireRayHeckeL K χ) := by
  apply zeroFreeOn_of_punctured_factorization (a := (1 : ℂ))
    (h := h) (g := entireRayHeckeL E ψ)
  · exact entireRayHeckeL_ne_zero_of_re_gt K hm χ (by norm_num)
  · exact hfactor
  · exact hE

end GeneralNumberFields
