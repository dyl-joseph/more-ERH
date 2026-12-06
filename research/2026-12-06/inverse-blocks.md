# Arithmetic of the fixed inverse residual

Use the notation of [the fixed-field note](fixed-field.md). All selections here are from actual integers and actual Hecke reciprocal coefficients. Independent subsets can overlap; their estimates must not be subtracted twice. None establishes the bound for the full residual.

## Unconditional tail clipping

For the box-convolution probe of order p>1, ||h^(k)||₁≤C^k(k!)^p. On Re s=−A, the functional equation and Stirling bound the fixed degree-n Hecke factor by C_F^(A+1)(1+A+|Im s|)^{n(A+1/2)}. Integration by parts about n(A+1/2)+2 times in the Laplace transform, dividing the frequency integral at (C(1+A))^p, bounds K(−log Y) by

$$Y^{-A-1/2}\exp(np A\log(2+A)+O_{F,h}(A+\log(2+A))).$$

Taking A to be a small multiple of Y^(1/(np)) gives stretched exponential decay in Y. Thus for the taper V, the residual is exactly zero at Y<M, and both Y≥M(log M)^{np+ε} and d≤M/(log M)^{np+ε} in the inverse sum contribute O(M^−A₀) for every fixed A₀ in the error norm. The Euler polynomial gives |b(d)|≤d_n(d), with d_n the ordinary n-fold divisor function. So the only unpaid range is logarithmically close to the cutoff in both variables. It remains a fixed-field statement and does not use a reciprocal estimate.

## A complete thin shell using native coefficients

Let k≈C log M, w=c k^(1−p), and Δ=w/k^{n+8}. Consider **all** terms with Me^−Δ<d≤M. Fixed-field effective Chebotarev gives semiprimes ℓv of either native coefficient sign, with .5√M<ℓ<.67√M and distinct v, in each of k node windows above M. Use ℓ completely split and v from the identity or physical-conjugation class. For v the signed mod-3 trace has magnitude n in the identity class and 2 in the physical-conjugation class. The node windows have log width ≍w/k⁴ around Chebyshev roots in [0,w], and each has ≫_F Mw/[k⁴(log M)²] upper semiprimes per sign.

By Plancherel and Gevrey decay, ||K^(j)||₂≤C₀C₁^j(j!)^p. Banach-valued interpolation of its time translates at any points in the node windows has error O(M^−3) for points in the lower shell, choosing c small and C large. The cardinal coefficients have alternating signs and size O(k), uniformly under the node perturbations. The lower unsigned coefficient count is bounded by
O_F(ΔM(log M)^{n−1}+M^{1−1/n}(log M)^{n−2}),
by fixing all but the largest factor in the divisor-function bound. Thus the needed signed interpolation coefficient at any eligible upper norm is O_F(k^5 Δ(log M)^{n+1}/w)=O_F(k^−2), after accounting for √d and averaging across choices in the windows. A fraction between zero and one of the available native coefficient suffices. Round the fractions separately by sign in increasing d, keeping weighted prefix error O_F(1); Abel summation of d^−1/2 K(t+log d) costs O_F(M^−1/2) in L². The upper coefficients retain the original V(d/M), which is 1+o(1) in these windows.

The joint lower shell and chosen upper subset therefore contribute O(M^−1/2) to the full norm. The unsigned lower mass is at least ≫√M Δ/(log M)² from its semiprimes. This is not a bound on the lower shell by itself. An individual translate at fixed log depth below M has an interval of support on which every upper translate vanishes, so the method cannot independently pay each deep coefficient. Different lower inputs then have to cancel jointly.

## Almost the entire clipped window, with one actual subset

Set L=log M and y=exp((L log L)^(2/3)); put U=√log y. For each d=mq in the clipped window with q its largest prime, q>y and q occurring once, use the unique decomposition. Chebotarev for the fixed Galois envelope gives the same continuous prime density for the two weighted signs of b(q), in every eligible log-cell of width roughly exp(−cU). Their means are opposite and equal in magnitude: r_F is a transitive permutation character and χ₋₃ has zero inner product with it since Q(√−3) is not in F. Equidistribution is relative to dq/log q; the fixed exceptional term is absorbed at these widths.

Match J≈A log M/U moments of each thinned sign to the same continuous density. One precise construction uses shifted Legendre polynomials after scaling each cell to [0,1]: the actual moment Gram matrix is within exp(−cU) poly(J) of the continuous one, by partial summation of the uniform cumulative errors. The required correction polynomial therefore has sup norm smaller than the slack in a slight positive thinning; all fractions remain in [0,1]. Taylor for the Gevrey kernel (including a Gevrey V) then gives arbitrarily small total fractional error. Round globally by sign, independently of m. The discrepancy is M^o(1), so Abel summation over [M/Z,2M] gives O(M^−1/2+ε) in L². This controls actual retained coefficients, not a mean model.

The normalized unsigned omitted mass is O_F(M^1/2 exp(−c_F U)), including tiny end cells and rounding. Largest primes ≤y are bounded by Rankin at σ=1−log log M/(4 log y) using the divisor Euler product. Terms with a repeated prime >y have small count by summing multiples of q²; they can be separately refined below. The omitted absolute bound, although subexponentially smaller than the natural mass, easily allows an error M^α for α<1/2. It is too large to prove ERH.

For finitely many fields match by the full Frobenius classes of the compositum and round by the vector of integer reciprocal coefficients, of which there are X^o(1) for a fixed family. All the signed class means vanish. On each dyadic block X≤d<2X, testing d^−s gives O(X^−Re s+ε) for the grouped selected sum, uniformly on compact sets. Letting the finite family grow sufficiently slowly across dyadic blocks produces **one fixed** set working for all enumerated normalized mixed fields, with complement count at most X exp(−(log X)^γ) for each γ<1/3 eventually. Its grouped Dirichlet series continues holomorphically to Re s>0. This puts all potential reciprocal poles on the sparse complement; it does not remove those poles and need not imply ordinary partial-sum convergence inside each block.

## Repeated primes and the first unpaid cross term

At good q the reciprocal Euler polynomial of the norm pullback is det(1−χ(g)V(g)X), for the permutation representation V and g Frobenius. Its coefficient at X^j is (−1)^jχ(g)^j tr(∧^jV(g)); its class mean is the signed dimension of the corresponding invariant space. For j=2 the mean is zero in every 2-transitive action: alternating invariants on ordered pairs vanish because the pair and its reversal lie in the same orbit. More generally each pair of opposite ordered-pair orbitals contributes one dimension. For natural S_n and independent χ, every j≥2 has zero mean. If χ is the S_n sign, odd j can survive only at n−1 or n, by separating the wedge sign on the j chosen letters from the stabilizer on their complement.

For a zero-mean power sector, apply the same thinning to d=mq^j with q largest, q∤m, and to the test at log d=log m+j log q. The fixed factor j in derivatives does not alter the argument. The paid native subset again has L² norm O(M^−1/2+ε), with subexponentially thin remainder. For nonzero means, this step isolates but does not cancel the continuous main term. An independent absolute estimate bounds q≥T in any j≥2 sector by O(M^1/2 T^{1−j} polylog M) in the error norm, counting multiples of q^j. Thus T≥M^{1/[2(j−1)]} suffices even without sign cancellation; for j≥3 this includes the portion m≤q up to logarithms.

After clipping and removal of a paid subset, let c_d=b(d)V(d/M) on the remaining indices. The diagonal of the squared norm on M≤Y≤MZ is M^o(1) by the divisor bound. The first unpaid cross term is

$$\sum_{d\ne e}\frac{c_d\overline{c_e}}{\sqrt{de}}
\int_M^{MZ} K(\log(d/Y))\overline{K(\log(e/Y))}\,\frac{dY}{Y}.$$

No subpower upper bound for this full expression was obtained. The isolated low-frequency contribution of a near-cutoff increment can also be canceled by a suffix using Lagrange interpolation of exp(−iξ log(d/M)) at K≈A log M/loglog M integer suffix nodes. On |ξ|≤(log M)^c, c<1, the approximation error is M^{1/2−A(1−c)+o(1)}, but the added coefficients can enlarge the high-frequency part. This is separate from the native-subset estimates.

Distribution input: [Thorner–Zaman, Thm. 1.1](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=3); fixed-field polynomial bounds as in [Thorner–Zaman, Lemma 2.3](https://arxiv.org/pdf/1604.01750#page=7). The remaining constructions and checks are direct written arguments, not Lean-verified.
