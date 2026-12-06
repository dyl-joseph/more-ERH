# Additional derivations and proof targets

These lemmas supplement [the fixed-field guide](fixed-field.md) and [the transfer notes](transfer.md). All refer to one fixed field at each analytic step. Estimates on an auxiliary statistic are not estimates on the original fixed signed sequence unless the transfer is explicitly given.

## One-sided sharp doubling

Let A(x)=Σ_{p≤x}a_p for the real degree-one prime coefficients of H, and S(x)=A(2x)−A(x). For Re s>1 the Mellin transform against x^(−s−1)dx equals (2^s−1)/s times the signed prime Dirichlet series, up to initial terms. On Re s>1/2 that series agrees with −H′/H modulo an analytic function from higher powers and degrees. At any real zero in that region the transform has negative residue, since (2^s−1)/s is positive on that real segment. Therefore it suffices that

$$\int_Y^{2Y}[-S(x)]_+\,dx \ll_{F,\epsilon}Y^{3/2+\epsilon}
\quad(\text{all large }Y,\ \epsilon>0).$$

Indeed the Mellin transform of the negative part then converges on Re s>1/2. If the nonnegative positive part had a greater abscissa of convergence, Landau's argument would require a real singularity there. It cannot approach a negative residue from the right. Both parts then converge in the desired half-plane, so the original transform has no poles there. The multiplier has no zeros there. This does not assume the supremum of the real parts of zeros is attained.

If β_* is that supremum and β_*>1/2, the limsup of log of the displayed integral divided by log Y is exactly 1+β_*. The lower inequality is the same positivity argument. The upper comes from the signed prime bound O_{F,ε}(x^(β_*+ε)) via a fixed zero-free strip to the right of β_* and truncated Perron; when β_*=1 the trivial linear bound suffices. The negative deficit would therefore affect a substantial measure of starting points along a subsequence; sparse *arithmetic indices* and sparse *dyadic starting points* are different.

## An exact detached additive-frequency detector

Fix 0<b₁<b₂. Construct a nonnegative log-density ψ inside (log b₁,log b₂) with ∫ψ(u)e^−su du nonzero for 0<Re s<1 using infinite convolutions of one-sided boxes tilted by e^{bu}, b>1. Their zeros lie at Re s=b. Put φ(v)=ψ(log v)/v and W(u)=2∫φ(v)cos(2πvu)dv. This is Schwartz; its additive Fourier transform is nonnegative and supported on b₁≤|v|≤b₂. For 0<Re s<1 the Mellin transform is

$$2\,\Gamma(s)\cos(\pi s/2)(2\pi)^{-s}\int_{b_1}^{b_2}\phi(v)v^{-s}dv,$$

nonzero throughout that strip and positive for real s there. It follows by exponential regularization of the cosine integral. Thus the detector needs only an additive annulus b₁/X≤|α|≤b₂/X, with truncation of the prime sum beyond X^(1+ε) costing any desired power by Schwartz decay. The central additive coefficient is not required for this detector, but the signed estimate *within* the annulus remains entirely open. The constants b₁,b₂ are fixed, not functions of X. This is not a minor-arc theorem.

## Exact balanced inverse expansion and a scale contraction

For ideal convolution write h(𝔞)=η_F(𝔞), μ_η(𝔞)=μ_F(𝔞)η_F(𝔞), and use a smooth cutoff μ_y=μ_η Φ(N𝔞/y) which equals μ_η through norm y. With y=(3X)^(1/J), on norms ≤3X one has
μ_η=Σ_{j=1}^J (−1)^(j−1) binom(J,j) μ_y^{*j} * h^{*(j−1)}.
This follows by expanding (1−μ_y*h)^{*J}, supported on norms >y^J. In the smoothed log-derivative endpoint, the long direct h factors, including the one differentiated factor, can be cut off at Z polylogarithmic in X using the *direct* functional equation and Gevrey estimates. Then j<J is absent on the main shell since (2y)^j(2Z)^j≪X for fixed J. The surviving expression genuinely has J mutually comparable inverse factors at roughly X^(1/J), up to polylogs, and J short direct factors. They oscillate at the same Mellin frequency, not at that frequency divided by J; thus this is not an induction on height or scale.

Independently, an arithmetic filter can delete any fixed list of small cofactor norms. Use Q_B(1/n), a fixed nonnegative polynomial filter on n>B with those prescribed zeros, and consider the numerator Σ A_η(n) Q_B(1/n)n^−λ−s. If n₀ is its first nonzero norm, increasing the fixed λ makes the weighted ℓ¹ norm of terms after the leading monomial at Re s=1/2 less than 1/2, by the divisor bound and the ratio n₀/(n₀+1). This makes it a holomorphic unit after the leading monomial. After rescaling, the resulting short-cofactor convolution is I+T with ||T||<1/2 on the scale norm weighted by X^−1/2; hence it is genuinely invertible by a convergent contraction. This pays feedback from smaller scales given the signed arithmetic forcing term. It does not estimate that forcing term, whose leading term contains the unknown inverse statistic.

There is also a detector with no prime or low-factor contribution. Let D=−H′/H, B=1/H, truncate each at norm Y, and take (D−D_≤Y)(B−B_≤Y)^(2r). Every coefficient comes from at least 2r+1 factors of norm >Y. A zero of order m gives pole order 2rm+1 with negative leading coefficient at a real zero. For a product of exactly 2r+1 distinct primes the coefficient is (2r)!η_F(𝔞)log N𝔞. Certain comparable-prime blocks can be bounded using sign pairing and even-bin decompositions, but bounding the opposite signs separately loses the main cancellation. This is a useful alternative to the raw prime term, not a proved nonvanishing result.

## All real-embeddable plus a labeled CM premise

At a prescribed point, assume nonvanishing for every real-embeddable field and for Galois CM fields, together with the marked-group lemma in [the transfer note](transfer.md). From any ambient zero take a minimal normal envelope M containing an auxiliary imaginary quadratic k. With Θ the order character, d=Θ(1)>0, and c physical conjugation, the real fixed field gives Θ(c)=−d. Twist by the quadratic character e of k: eΘ then has kernel value d at c, and still has genuine restrictions to every monomial subgroup under consideration. Minimality rules out nontrivial normal subgroups inside ker e on which eΘ has kernel value. The marked-group argument forces c central, so M is CM, contrary to the labeled CM premise. Thus this is a route from the nearer all-real milestone to global RH, not a proof of the milestone.

A separate obstruction to pointwise baseline comparisons is exact. If N is generated by products of conjugates of complex conjugation, then the field fixed by N is the maximal quotient field in which conjugation is central. Every totally real or CM intermediate field lies in it. Passing to any larger Galois envelope sends the corresponding marked-commutator subgroup onto N. Therefore additional real/CM splitting observations in finite composita cannot distinguish elements within the original N-coset or recover the full per-prime mixed trace pointwise. This does not forbid a correlation estimate across primes.
