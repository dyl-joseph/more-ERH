# Fixed-field analytic reductions and the remaining inequality

Fix a normalized mixed field F throughout. Let H=L_F(s,η_F) be the primitive quadratic factor with conductor one at finite places and nontrivial signs at the two real places. We seek nonvanishing for Re s>1/2 in the critical strip. For the dyadic arithmetic estimates below, constants may depend on F and on the test functions. No finite range of heights supplies the all-scale step.

## Prime formulation and routes tested

The logarithmic derivative has the signed ideal prime-power expansion. For rational scale X, terms from prime ideals of residue degree ≥2 and rational primes at exponents ≥2 have absolute size O_F(√X times logarithmic factors) in ordinary smooth tests. The ramified finite primes are harmless for this bound. The unbounded term is the degree-one coefficient a_p=χ₋₃(p)r_F(p) log p, where r_F is the number of fixed embeddings of Frobenius; one can also subtract the projection to the quotient where complex conjugation is central. The latter is separately conditional on a totally real/CM input. It is not an estimate for the residual.

Examples of sufficient bounds for the original fixed-field sequence include a smooth prime sum O_{F,ε}(X^(1/2+ε)) with a Mellin transform without zeros in the relevant region, and an integrated one-sided shortfall bound at the corresponding scale. For instance, letting A(x)=Σ_p a_p exp(−p/x) and D(x)=A(2x)/2−A(x), the working one-sided criterion is

$$\int_X^{2X} D_+(x)\,\frac{dx}{x}\ll_{F,\epsilon}X^{1/2+\epsilon}
\quad\hbox{for every }\epsilon>0.$$

Its Mellin multiplier is Γ(s)(2^(s−1)−1), nonzero in 1/2<Re s<1. The one-sided form uses the nonnegative transform of the positive part and the absence of a real singularity farther right, or pays a real residual separately if necessary; do not infer cancellation from formal transform manipulations alone. The unsigned and signed short-interval components have been separated: short lags and some nonzero additive modes meet the required bound, but the long-lag/coherent term does not. Weighted pairing of primes in residue bands can leave a density-zero complement and does not show that the complement is negligible at square-root precision.

Other routes and their first missing steps:

- **CM auxiliary norm factorization:** for M=F(i) over a totally real auxiliary base with character κ, the exact base-change product is L_M(κ∘N)=L_F(κ)L_F(κε). A positive norm identity is available, but not an upper bound excluding off-line zeros of either factor. Over a mixed base, adjoining i alone does not make a CM field.
- **Auxiliary twists:** a bounded low-conductor/diagonal portion of the twisted sums does not control the fixed character. Standard recovery can lose the complete square-root gain through its high-conductor part.
- **Approximation by other fields:** local prime matching and large sieve control can pay auxiliary twists. They do not bound the fixed factor; exact matching of many rational primes requires conductor large enough to erase the intended saving in the triangle-inequality route.
- **Small cofactors:** Gaussian/Poisson smoothing of the embedded ideal lattice, with a compensating zero coefficient, gives a signed norm-prime sampler with unique outer short cofactor. Using a partition on the unit logarithm lattice removes that outer cofactor; the complementary ideal Möbius factor remains. Mellin shifting and Gevrey smoothing confine the auxiliary ratios to a polylogarithmic range. Selecting a balanced prime subset pays its short-cofactor blocks but leaves the original signed residual. Balanced Heath–Brown decompositions move the error into several smaller inverse factors; a mere induction on those lengths fails because their phases can align at the same frequency.
- **Composite-only tests:** with D=−H′/H and B=1/H, a detector proportional to (D−D_{≤Y})(B−B_{≤Y})^(2r) still has a pole at any off-line zero. Some balanced tagged composite blocks and even-bin configurations cancel exactly or meet square-root precision (see [inverse blocks](inverse-blocks.md)). Untreated opposite-sign blocks remain. A squarefree auxiliary Dirichlet series may have a natural boundary even though H itself does not.
- **Additive frequency:** a sufficiently large bath of ordinary primes suppresses outer/noncentral arcs in certain weighted tests, using the stated Dirichlet RH assumption where relevant. It leaves the central mean for the same mixed factor. A disjoint fixed Fourier annulus can be used for a detector; no arithmetic upper bound is obtained merely from that support change.

## Quantitative exact-prefix approximation

Write H(s)=Σ a(n)n^−s and 1/H(s)=Σ b(n)n^−s initially in Re s>1. Choose a real, nonnegative smooth compact probe h supported in a negative time interval and with bilateral Laplace transform ℒh(z) nonzero for Re z>0. One explicit choice is a translate of the infinite convolution of uniform interval laws of widths d_j=c j^−p for p>1. Each transform factor (1−e^−d_j z)/(d_j z) is nonzero in the right half-plane, and the factors converge normally without additional zeros there because Σ d_j<∞. This construction also gives ||h^(k)||₁ ≤ C^k(k!)^p.

For a finite polynomial P_M(s)=Σ B_M(d)d^−s with B_M(d)=b(d) for d≤M, define

$$K(t)=\sum_{n\ge1}a(n)n^{-1/2}h(t+\log n),\qquad
R_M(t)=\sum_d B_M(d)d^{-1/2}K(t+\log d)-h(t).$$

Dirichlet inversion and the support of h give R_M(t)=0 for t>−log M. Mellin inversion and contour shift for the entire, primitive, nonprincipal H give R_M∈L²; the transform is (H(1/2+z)P_M(1/2+z)−1)ℒh(z), initially by absolute convergence and then analytically in Re z>0 by the support and L² bound. If ρ=1/2+α+iγ is a zero with α>0, Cauchy–Schwarz on that half-line yields

$$\|R_M\|_2 \ge \sqrt{2\alpha}\,|\mathcal Lh(\alpha+i\gamma)|\,M^{\alpha}.$$

This lower bound holds for **any** finite suffix, not only the natural cutoff. It does not require having computed or located a zero.

In fact the optimal growth exponent equals β*−1/2, where β* is the maximum of 1/2 and the supremum of the real parts of right-half zeros. To see the reverse bound, set B_M(d)=b(d)V(d/M) with a smooth taper V=1 through 1 and V=0 above 2. Write the polynomial via the Mellin integral of V on a line Re w>1/2 and shift to Re w=δ>β*−1/2. The reciprocal is polynomially bounded on that closed zero-free half-strip: use the bound for the real part of log H from polynomial vertical growth, the bounded log on Re s=2, and Borel–Carathéodory on disks a fixed distance from the zero set. Rapid decay of the taper transform and Plancherel with ℒh(iξ) give ||R_M||₂≪_{F,h,V,δ}M^δ. Together with the lower bound, including zeros approaching an unattained supremum, this yields

$$\lim_{M\to\infty}\frac{\log(1+\inf_{P_M}\|R_M\|_2)}{\log M}=\beta_* -\tfrac12.$$

The taper itself has the same exponent. This is a sharp characterization; it does not prove the exponent is zero. The needed independent arithmetic bound is ||R_M||₂≪_{F,ε}M^ε for every ε>0.

## A separate spectral formulation

In the contributed [cutoff preprint, Thm. 1.5](https://hexagonmath.org/pdf/2612.00155v3#page=4), conditional on its operator formula, use the actual defect D_L=S_L−S_LQ_LS_L with S_L the time-interval projection. Choose one Schwartz probe ψ with nonnegative nonzero Fourier transform supported in [−1,1], and translate it to t=L. The critical packet terms vanish against it as L grows. A right off-line zero contributes the positive projection onto 1_{t≤0}exp((α−iγ)t) at that edge. The overlap has real part at least a constant times α/(α²+(|γ|+1)²), by the nonnegative Fourier transform; the opposing positive term cannot subtract it. Thus one fixed translated scalar probe detects every possible right off-line zero. Under RH both edge terms disappear. This is not a proof of the preprint, and the needed arithmetic upper bound on that scalar remains open.

One may suppress K=o(log M/loglog M) specified oscillatory modes without suppressing a fixed off-line witness: apply conjugate pairs of time differences with common shift δ≈1/K and unit phases. The added Laplace factors 1−exp(−δ(z±iλ_j)) vanish only on the imaginary axis; at Re z=α>0 their product is bounded below by exp(−O_α(K log K))=M^−o(1). This does not control an unrestricted frequency continuum.
