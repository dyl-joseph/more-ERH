# Fixed-field analysis

Fix the mixed number field throughout; none of the bounds here permits changing it with \(X\). Write \(H=L_F(s,\chi_{-3}\circ N)\) for the normalized Hecke test. The Hecke function itself can have finite conductor one. The auxiliary twists used in estimates can have much larger conductors.

## Exact drift; the remaining first-power lower bound

In a normal envelope containing \(\sqrt{-3}\), let \(r(g)\) count fixed embeddings and let \(\epsilon(g)\) be the quadratic sign. Logarithmic differentiation gives the coefficient \(\epsilon(g_p)^j r(g_p^j)\log p\) at \(p^j\) for unramified \(p\). For compact smooth multiplicative \(w\) with Mellin transform \(W\), partial summation with fixed-field Chebotarev at \(p\asymp\sqrt X\) gives
\[
 P_w(X)=\sum_{p\ {\rm unram.}}\epsilon(g_p)r(g_p)\log p\, w(p/X)
       +\tfrac12 W(1/2)\nu_F\sqrt X+o_{F,w}(\sqrt X),\quad
 \nu_F=|G|^{-1}\sum_g r(g^2).
\]
Finite omitted primes cost at most \(O_F(\log X)\); \(j\ge3\) costs \(O_F(X^{1/3}\log^2X)\). To compute \(\nu_F\), compose projection onto the invariants of \(V\otimes V\) with interchange of the tensor factors. Its trace is both the displayed average and the number of ordered-pair orbits of embeddings fixed by reversal. In a two-transitive point field the diagonal and off-diagonal are both fixed, giving \(\nu_F=2\) versus 1 for \(\mathbb Q\). For the exponential weight the coefficient is \(\nu_F\sqrt\pi/2\).

The Mellin transform of the full sum is \(W(s)(-H'/H)(s)\). A bound \(P_w(X)\ge -C_{F,\delta}X^{1/2+\delta}\) for every \(\delta>0\) suffices when \(W\) is zero-free in the right half-strip and positive on the real axis. To see the one-sided statement, the negative part then has holomorphic Mellin transform for \(\Re s>1/2\). If the positive part had larger abscissa of convergence, Landau's positivity argument would force a real singularity there. The meromorphic log derivative supplies only real poles of negative residue, incompatible with the transform of a nonnegative function approached from the right. Thus the positive part also converges in the desired half-plane and no off-line zero is possible. For the inverse-factor method the relevant excursion is of the opposite sign. The drift isolates prime squares, but the necessary lower bound on the signed first powers is still missing.

## Compact zero detector with quantified inversion

For any logarithmic window length \(A>0\) and \(q>1\), choose \(a_j=A(1-q^{-1})q^{-j}\). Let \(U_j\) be independent on \([0,a_j]\) with density proportional to \(e^{-u/a_j}\); \(w(e^{-u})\) is the density of their sum. Its Mellin transform is
\[
 W(s)=\prod_{j\ge0}\frac{1-e^{-1-a_js}}{(1-e^{-1})(1+a_js)}.
\]
Each removable pole cancels, and every factor's zeros lie on \(\Re s=-1/a_j\). Absolute local product convergence follows from \(\sum a_j=A\), so there are no zeros in \(\Re s\ge0\). On a fixed strip \(0\le\sigma\le B\), split at \(a_j|t|\asymp1\) and sum the denominator logs. The tail contributes \(O(1)\); this yields
\[
 \log|W(\sigma+it)|=-\frac{\log^2(2+|t|)}{2\log q}+O_{A,q,B}(\log(2+|t|)).
\]
Fourier inversion gives a smooth density supported on the desired compact interval. Deconvolving only frequencies \(|t|\le T\) costs the reciprocal of the displayed bound: subpower at \(T=\exp(o(\sqrt{\log X}))\) but superpolynomial at \(T=X^\delta\). This is a usable smooth all-height detector, not an estimate of its coefficients.

## Direct prime route: exact cancellation and the unpaid convolution

Vaughan and Heath–Brown decompositions can be run on ideals with the actual fixed character. In the balanced Vaughan block, nonsquarefree products with both legal factorizations pair off; in the strict repeated-prime sector the surviving squares give
\[
 -\tfrac12\sqrt{\pi X}\,H_F(1/2)+o(\sqrt X)
\]
in that decomposition's normalization. With a fixed cofactor window \(N\mathfrak a<B\), the constant is multiplied by \(\sum_{N\mathfrak a<B}\mu_F(\mathfrak a)\chi(\mathfrak a)/\sqrt{N\mathfrak a}\) when the paired region has the required balance width. This is a correction inside the identity, not the same summand as the full prime-square drift above. In the Heath–Brown decomposition, unrestricted Hecke factors decay with smooth Gevrey weight after moving past the trivial zeros; only the highest balanced block of truncated signed Möbius factors, times a polylogarithmic free part, remains at the relevant scale. Neither identity bounds the contributions of distinct, comparable-norm factors.

The exponential distinct-prime product kernel is indefinite; a convergent Taylor decomposition gives a finite-rank approximation at square-root error (order \(O(\log X/\log\log X)\) on the fixed normalized block). General positive product kernels on all positive inputs are incompatible with an integrable Mellin profile by the log-convexity test on \(2\times2\) principal minors. Recovering the fixed mod-3 sign using a universal high-denominator minor-arc expansion also loses too much: using the Gauss/Ramanujan coefficient, the absolute weight necessary for an exact recovery grows at least on the order of \(R/\log\log R\) for denominator scale \(R\). Pointwise minor-arc gains do not supply the correlated sum required to recover the target.

## Squarefree inverse route

After a finite cutoff, write \(1/H=\prod_p(1+b(p)p^{-s})\) times an Euler unit absolutely convergent and nonzero in \(\Re s>1/2\); higher prime powers have been removed from the target exactly. Subtracting the central-conjugation quotient gives the actual residual character from \(V_F/V_F^N\). Its prime variance is nonzero in every mixed case; with the harmonic prime weight the main term is an integer multiple of \(\log\log X\). The fixed-field exception-free zero/pole-free strip for this residual is genuinely useful but shrinks with height and with rational twist conductor. It gives sharp cancellation of order
\[
 X(\log X)^C\exp\!\left[-c\log X/(\log(q+3)+\sqrt{\log X})\right]
\]
in the stated range of rational twists (fixed field, constants allowed to depend on the field), not \(X^{1/2+\delta}\). Finite prime-profile conditioning can preserve this weaker gain. Large-\(\omega\) and smooth sectors and some selected composite sectors are separately paid at square-root precision. For sharp cutoffs split according to repeated-prime/composite structure rather than assuming that a sharp boundary is a smooth one.

For a short-window scale \(h=X^\theta\), even an averaged square-root estimate for the relevant inverse increments only moves the zero-exclusion threshold to \(1-\theta/2\) in the inversion argument. At arbitrary height the target needs \(\theta\) approaching 1 or genuinely new information on long correlations. Exact finite Frobenius histograms have a separate limitation: their one-rough-prime fibers already force the corresponding labelled prime estimate, and the zero-rough singleton fibers force the log-smooth cutoff \(y\le(\log X)^{1/(1-\sigma)+o(1)}\) to aim for exponent \(\sigma+\delta\). Repartitioning is not a proof of the signed-prime bound.

The paid pieces, the calibrated shift, and the exact reductions coexist with the same headline gap: no lower bound of square-root scale for the full fixed-field signed first-power sum has been established here. See [the work inventory](work-inventory.md), [references](sources.md), and the earlier [inverse arithmetic](../2026-12-06/inverse-blocks.md).
