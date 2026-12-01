import Std

namespace ERHPrimeLifts

-- One split real place contributes two real embeddings and the remaining
-- real places plus the two lifts of each complex pair contribute complex pairs.
def liftedComplexPairs (otherRealPlaces complexPairs : Nat) : Nat :=
  otherRealPlaces + 2 * complexPairs

theorem liftedDegree (otherRealPlaces complexPairs : Nat) :
    2 + 2 * liftedComplexPairs otherRealPlaces complexPairs =
    2 * (1 + otherRealPlaces + 2 * complexPairs) := by
  unfold liftedComplexPairs
  omega

theorem relativeUnitRankDifference (otherRealPlaces complexPairs : Nat) :
    (2 + liftedComplexPairs otherRealPlaces complexPairs) -
      (1 + otherRealPlaces + complexPairs) = 1 + complexPairs := by
  unfold liftedComplexPairs
  omega

def orderSum : List Nat → Nat
  | [] => 0
  | n :: ns => n + orderSum ns

theorem summedBaseContribution (base : Nat) (ordersNew : List Nat) :
    orderSum (ordersNew.map (fun n => base + n)) =
      ordersNew.length * base + orderSum ordersNew := by
  induction ordersNew with
  | nil => simp [orderSum]
  | cons n ns ih =>
    simp only [List.map_cons, List.length_cons, orderSum, ih, Nat.succ_mul]
    omega

theorem everyLiftInherits {base extra : Nat} (h : base > 0) :
    base + extra > 0 := by omega

end ERHPrimeLifts

#print axioms ERHPrimeLifts.liftedDegree
#print axioms ERHPrimeLifts.relativeUnitRankDifference
#print axioms ERHPrimeLifts.summedBaseContribution
#print axioms ERHPrimeLifts.everyLiftInherits
