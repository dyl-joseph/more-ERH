import Std

namespace ERHSymmetricTransfer

theorem vanishingFixedFieldForcesOdd (degree trace fixedOrd : Int)
    (restriction : degree + trace = 2 * fixedOrd)
    (fixedNonvanishing : fixedOrd = 0) : trace = -degree := by
  omega

theorem kleinOrderBound (top base fixedOrd : Int)
    (factorization : top + 2 * base = 3 * fixedOrd)
    (baseHolomorphic : 0 ≤ base) : top ≤ 3 * fixedOrd := by
  omega

theorem symmetricOrderTransfer
    (top fixedOrd quadraticOrd : Int)
    (topHolomorphic : 0 ≤ top)
    (fixedNonvanishing : fixedOrd = 0)
    (evenCase : top ≤ 3 * fixedOrd ∨
      (fixedOrd = 0 → quadraticOrd = top))
    (quadraticNonvanishing : quadraticOrd = 0) :
    top = 0 := by
  rcases evenCase with h | h
  · omega
  · exact (h fixedNonvanishing).symm.trans quadraticNonvanishing

theorem degreeTwoDescent (top base relative : Int)
    (factorization : top = base + relative)
    (baseHolomorphic : 0 ≤ base) (relativeHolomorphic : 0 ≤ relative)
    (topNonvanishing : top = 0) : base = 0 := by
  omega

def signProduct : List Bool → Bool
  | [] => false
  | b :: bs => Bool.xor b (signProduct bs)

theorem equalSigns_of_pairProductPositive {a b : Bool}
    (h : Bool.xor a b = false) : a = b := by
  cases a <;> cases b <;> simp_all

theorem signProduct_replicate_even (m : Nat) (b : Bool) :
    signProduct (List.replicate (2 * m) b) = false := by
  induction m with
  | zero => rfl
  | succ m ih =>
    have e : 2 * (m + 1) = (2 * m).succ.succ := by omega
    rw [e]
    simp [List.replicate_succ, signProduct, ih]

theorem signProduct_replicate_odd (m : Nat) (b : Bool) :
    signProduct (List.replicate (2 * m + 1) b) = b := by
  change signProduct (List.replicate (2 * m).succ b) = b
  simp [List.replicate_succ, signProduct, signProduct_replicate_even]

theorem commonOddSign (m : Nat) (b : Bool)
    (negative : signProduct (List.replicate (2 * m + 1) b) = true) :
    b = true := by
  simpa only [signProduct_replicate_odd] using negative

end ERHSymmetricTransfer

#print axioms ERHSymmetricTransfer.vanishingFixedFieldForcesOdd
#print axioms ERHSymmetricTransfer.kleinOrderBound
#print axioms ERHSymmetricTransfer.symmetricOrderTransfer
#print axioms ERHSymmetricTransfer.degreeTwoDescent
#print axioms ERHSymmetricTransfer.commonOddSign
