# An exact real-field test for alternating Galois groups

Let \(L/\mathbf Q\) be finite Galois. Suppose its group is \(A_n\), and let \(c\) be complex conjugation for a chosen embedding. If \(c=1\), then \(L\) is totally real. Otherwise put \(F=L^{\langle c\rangle}\). Then RH for \(\zeta_F\) is equivalent to RH for \(\zeta_L\), without any Artin holomorphy assumption. More precisely, at every point \(s_0\) in the open critical strip,
\[
   \operatorname{ord}_{s_0}\zeta_F
      \le \operatorname{ord}_{s_0}\zeta_L
      \le 3\operatorname{ord}_{s_0}\zeta_F .
\]

**Proof.** The involution \(c\) is a product of \(2k\) disjoint transpositions. Divide its support into \(k\) blocks of four points, each housing two transpositions of \(c\). In each block take the two other double transpositions, and multiply the first choices across all blocks to obtain \(x\), the second to obtain \(y\). Then \(V=\{1,c,x,y\}\) is a Klein four subgroup. All its involutions have the same cycle type. An odd permutation centralizes \(c\) (one of its transpositions), so an odd conjugator from \(c\) to either \(x\) or \(y\) can be replaced by an even conjugator. Thus \(x,y\) are conjugate to \(c\) in \(A_n\), not just in \(S_n\).

The identity of permutation characters on \(V\) is
\[
  \operatorname{Reg}_V+2\mathbf1_V
    =\operatorname{Ind}_{\langle c\rangle}^V\mathbf1
     +\operatorname{Ind}_{\langle x\rangle}^V\mathbf1
     +\operatorname{Ind}_{\langle y\rangle}^V\mathbf1.
\]
Both sides take value six at the identity and two at each nonidentity element. Induction to the full Galois group and Artin formalism give
\[
  \zeta_L(s)\,\zeta_{L^V}(s)^2=\zeta_F(s)^3.
\]
The order of \(\zeta_{L^V}\) is nonnegative in the open critical strip, giving the upper bound. The lower bound follows because \(L/F\) is quadratic: \(\zeta_L/\zeta_F\) is the holomorphic nontrivial quadratic Hecke \(L\)-function. This same proof applies to any finite Galois group in which \(c\) belongs to a Klein four subgroup whose three involutions are conjugate. Combining the upper bound with Aramata–Brauer shows that any nontrivial zero of the zeta function of any subfield of \(L\) is detected in \(F\). See [Brauer](https://doi.org/10.2307/2371655) for the normal-extension divisibility theorem.

**Size and signature.** \(F\) embeds in \(\mathbf R\), has degree \(n!/4\), and has \(2^{2k-2}(2k)!(n-4k)!\) real embeddings. The signature count is the number of cosets fixed by \(c\) in \(G/\langle c\rangle\), which equals \(|C_G(c)|/2\). The centralizer has half its symmetric-group size in \(A_n\) because it contains an odd permutation. This gives, for example, a degree-30 test field with signature \((2,14)\) for a totally imaginary \(A_5\) normal closure.

**Formal check.** `RealPlaceKlein.lean` verifies the permutation character identity on the local Klein four group, the block-action calculation, and the integer-order inequality with Lean 4.36.0. It does not formalize the global alternating-group realization, Artin formalism, or Hecke holomorphy.

The result transfers RH; it does not establish RH for these testing fields.
