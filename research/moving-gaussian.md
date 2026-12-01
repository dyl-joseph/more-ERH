# An exact moving-smoothing threshold for two fixed mixed cubics

research wake, Dec 1. New original proof, checked algebraically. Let \(K=\mathbb Q(\sqrt[3]2)\) or \(\mathbb Q[x]/(x^3-x-1)\), and let \(r_K(p)\) be its degree-one prime ideal count over an unramified \(p\) and zero at ramified primes. Put \(u=\log X>0\), \(B=\lambda u\), \(0<\lambda<2\), and
\[
 w_B(t)=(2\pi B)^{-1/2}t^{-1}\exp(-(\log t)^2/(2B)),\quad
 P_\lambda(X)=\sum_p r_K(p)\log p\,w_B(p/X).
\]
Let \(\Phi_\lambda(z)=z+\lambda(z-1)^2/2\), \(b_\lambda=\Phi_\lambda(1/2)=1/2+\lambda/8\). Then the following are equivalent for each fixed \(\lambda\):
1. \(P_\lambda(X)<X\) for every sufficiently large real \(X\).
2. Every off-line zero \(\rho=\beta+i\gamma\) with \(\beta>1/2\) satisfies
\[
 \Re\Phi_\lambda(\rho)<b_\lambda,\quad\text{equivalently}\quad
 \lambda>\frac{2(\beta-1/2)}{\gamma^2+1/4-(1-\beta)^2}.
\]
In particular, letting \(R_K\) be the maximum of the ratios over the right-of-line zeros, or 0 when none, the eventual strict sign holds exactly for \(\lambda>R_K\) within \(0<\lambda<2\). A positive supremum is attained because ratios decay uniformly with height and there are only finitely many zeros in any bounded rectangle. RH for this fixed field is equivalent to sign for a sequence \(\lambda_j\downarrow0\), each with an individually eventual \(X\) cutoff. This does not prove any zero lies on the line; it says exactly which off-line region is invisible at one smoothing parameter. A math-proof extension is not a Lean analytic formalization.

## Exact transformed singularities
Let \(\Psi_\lambda(X)\) be the same sum with all coefficients of \(-\zeta'_K/\zeta_K\) over \(n\ge2\) instead of primes only. For \(\Re s>1\), termwise integration is justified by nonnegative majorants:
\[
 \int_0^\infty e^{-su}\Psi_\lambda(e^u)\,du
 =z_\lambda'(s)\Big(-\frac{\zeta'_K}{\zeta_K}\Big)(z_\lambda(s)),
 \qquad z_\lambda(s)=1+\frac{\sqrt{1+2\lambda(s-1)}-1}{\lambda}.
\]
Principal square root is used on \(\Re s>1-1/(2\lambda)\). To see the formula use \(v=\log n\). The integrand for one coefficient becomes
\[
 \frac{e^{-v+v/\lambda}}{\sqrt{2\pi\lambda}}\,
 u^{-1/2}e^{-[s-1+1/(2\lambda)]u-v^2/(2\lambda u)} .
\]
Integrate with \(\int_0^\infty u^{-1/2}e^{-Au-C/u}du=\sqrt{\pi/A}\,e^{-2\sqrt{AC}}\). This Gaussian resolvent identity also appears in drifted Brownian motion: [Abate and Whitt](https://www.columbia.edu/~ww2040/TransientRBM1987.pdf). For prime-only \(P_\lambda\), replace the log derivative by \(\sum_p r_K(p)\log p\,p^{-z}\), which differs from it by a holomorphic and absolutely convergent series on \(\Re z>1/2\).

The map \(z_\lambda\) inverts \(\Phi_\lambda\) in the right branch (\(\Re z>1-1/\lambda\)). In the positive-real sector used here \(\Re z_\lambda(s)\ge z_\lambda(\Re s)\); also \(b_\lambda>1-1/(2\lambda)\), \(z_\lambda(b_\lambda)=1/2\). Thus for \(\Re s>b_\lambda\) the transformed prime function is meromorphic with only the principal pole at 1 and the mapped zeta zeros. At each such zero the residue is exactly \(-\operatorname{ord}_\rho\zeta_K\), because the outside derivative cancels the change of variables. Distinct zeros on this branch cannot map to the same point. A zero of \(\zeta_K\) with \(\beta>1/2\) has nonzero ordinate for these two fields (the eta factors are positive on the Mellin real axis, and ordinary zeta is nonzero there), so its mapped ordinate is nonzero: \(\Im\Phi_\lambda(\rho)=(1+\lambda(\beta-1))\gamma\). At \(s=1\) subtracting \(1/(s-1)\) for \(X\) cancels the entire principal pole. Landau's theorem applied to \(X-P_\lambda(X)\) proves that any pole strictly to the right of \(b_\lambda\) contradicts eventual upper sign: no real singularity exists in that region, but an eventual nonnegative integrand must have one at its finite abscissa. If necessary alter a bounded initial \(u\)-interval, adding an entire transform.

## The leading prime-square term and the boundary
The transformed all-prime-power generating function decreases rapidly in \(|\Im s|\) on any closed strip inside its branch half-plane: \(\Re z_\lambda(s)\gg_\lambda\sqrt{|\Im s|}\) at large height, where its Euler series is \(O(2^{-\Re z_\lambda(s)})\). On \(\Re s\ge c\) for any \(c\) sufficiently close to \(b_\lambda\) from below, poles of the transform other than 1 come from a bounded region of the original critical strip. Indeed \(z_\lambda(c)>0\), the image is on the right branch, and a mapped real part has term \(-\lambda\gamma^2/2\). Shift from a real part \(>1\) to such a \(c<b_\lambda\) avoiding poles. This yields
\[
 \Psi_\lambda(X)=X-\sum_{\Re\Phi_\lambda(\rho)>c}
   m_\rho X^{\Phi_\lambda(\rho)}+O_{K,\lambda,c}(X^c)
\]
with only zeros on the inverse branch. Justification: ordinary Laplace inversion on the initial line (both initial function and integrable transform meet Fourier inversion), absolute integrability and uniform large-height decay on the strip, and residues as above.

At unramified primes the coefficient of \(p^2\) is \(\chi(g^2)\log p\) for the three-letter \(S_3\) permutation character, and \(|S_3|^{-1}\sum_g\chi(g^2)=2\). Ordinary fixed-field Chebotarev gives \(\sum_{p\le t}\chi(g^2)\log p=2t+o(t)\). For \(g_X(t)=w_B(t^2/X)\), \(\int_0^\infty g_X(t)dt=X^{b_\lambda}/2\). Under the probability measure proportional to \(g_X(t)\,dt\), \(v=\log t\) is normal with mean \((1/2-\lambda/4)u\) and variance \(B/4\), so its mass moves to infinity. Also \(t|g_X'(t)|=g_X(t)|1+4(v-(1/2-\lambda/4)u)/B|\), whose ratio has bounded second moment. Partial summation therefore makes the \(o(t)\) contribution \(o(X^{b_\lambda})\): for large \(t\) use the uniform \(\epsilon t\) bound, for bounded \(t\) Gaussian concentration and Cauchy--Schwarz. The prime-square subtraction is exactly \(X^{b_\lambda}+o(X^{b_\lambda})\). For \(j\ge3\) use the absolute Dirichlet series on a fixed line \(\sigma\in(1/3,1/2)\) close to \(1/2\), for which \(\Phi_\lambda(\sigma)<b_\lambda\) since \(\Phi_\lambda'(1/2)>0\). The bound is \(O(X^{\Phi_\lambda(\sigma)}/\sqrt{\log X})\) by the Gaussian Mellin transform of \(w_B\) along the line. The finitely many ramified prime Euler factors may be omitted in the same manner on this line, including their prime terms. These estimates need no RH.

If no mapped zero with \(\Re\Phi_\lambda(\rho)\ge b_\lambda\), choose \(c\) just below \(b_\lambda\) so that the residue sum is empty; then \((P_\lambda(X)-X)/X^{b_\lambda}\to-1\). If none is strictly farther right but at least one lies on the boundary, take \(c\) with only the boundary poles included. There are no original real zeros anywhere in the open strip for these two cubics, by positivity of the real eta Mellin factor and the alternating ordinary zeta; in particular none at \(1/2\). The boundary frequencies \(\omega_\rho=\Im\Phi_\lambda(\rho)\) are therefore nonzero and distinct. We obtain 
\[
 (P_\lambda(X)-X)/X^{b_\lambda}=-G(\log X)+o(1),\qquad
 G(u)=1+\sum_{\mathrm{boundary}}m_\rho e^{i\omega_\rho u}.
\]
The real trigonometric polynomial \(G\) takes a strictly negative value. If \(G\ge0\) on the real line, its mean is 1, and any Fourier coefficient of magnitude \(\ge1\) either exceeds the maximal possible or attains it with equality. In the equality case mean \(G(1-\cos(\omega u))=0\) for a nonzero frequency of coefficient 1. View the finite frequency orbit in its compact torus closure: the mean is integration against normalized Haar, which has full support. The continuous nonnegative product would vanish on the whole orbit. Since \(G\) is positive on some interval and \(1-\cos(\omega u)\) does not vanish on an interval, this is impossible. The coefficient is the positive integer multiplicity, at least 1. By simultaneous recurrence a fixed negative value of \(G\) is approximated at arbitrarily large \(u\), contradicting eventual negative sign for \(P_\lambda-X\). This is why the boundary is strict and is handled here with no genericity assumption on \(\lambda\). The same proof of the strict boundary would require an appropriately small prime-square bias in other fields; no such uniform claim is made.

## Numerical payoff and boundary of the method
For the discriminant \(-23\) cubic, the full finite certificate \(T_0=512.9375\) gives without RH
\[
 R_K \le \frac1{T_0^2+1/4} = \frac{256}{67354913}<3.801\times10^{-6}.
\]
Indeed put \(x=\beta-1/2\in(0,1/2)\); the ratio is \(2x/(\gamma^2+x-x^2)\), strictly increasing in \(x\) since the derivative has numerator \(2(\gamma^2+x^2)\). For each fixed \(\lambda\) between the displayed bound and 2, the moving-weight estimate \(P_\lambda(X)=X-X^{1/2+\lambda/8}(1+o(1))\) thus holds at all sufficiently large \(X\) unconditionally. It is not the fixed exponential inequality through infinity or a critical-strip certification at higher ordinate. Since a potential unseen very high zero requires testing much smaller \(\lambda\), showing sign on one variance curve cannot settle RH. The concrete remaining work is to get a family uniform enough to let \(\lambda\to0\), or to control one fixed-weight (e.g. \(\exp(-p/X)\)) sign at all large scales, rather than pushing an enormous finite \(X\) endpoint.

## All number fields: the complementary lower-sign test handles even real exceptional zeros

This extension does not require the square bias to be one. For any fixed number field \(K\), let \(A_2=|G|^{-1}\sum_g\chi(g^2)>0\) for the permutation character of a normal closure acting on the embeddings of \(K\), and let \(m_0=\operatorname{ord}_{s=1/2}\zeta_K(s)\). Fix \(0<\varepsilon<2\). Then for \(0<\lambda<2\) the following eventual lower sign is equivalent to absence of every off-line zero with \(\beta>1/2\) and \(\Re\Phi_\lambda(\rho)\ge b_\lambda\):
\[
 P_\lambda(X)>X-(A_2/2+m_0+\varepsilon)X^{b_\lambda}
 \quad\text{for every sufficiently large }X .
\]
Here \(r_K(p)\) always denotes the degree-one prime ideal count, excluding finitely many ramified primes. The Gaussian transform, the finite Möbius-free pole expansion, and error bounds above are unchanged: for the square term replace \(2t+o(t)\) by \(A_2t+o(t)\). The always-present center term, if any, is \(-m_0 X^{b_\lambda}\).

For a strict-right pole, apply Landau to the nonnegative tail \(P_\lambda-X+(A_2/2+m_0+\varepsilon)X^{b_\lambda}\). If the resulting real abscissa \(b>b_\lambda\) is not a real mapped zero, Landau is contradicted by analyticity there. If it is a mapped real zero, its residue is negative (the multiplicity with minus sign), so the Mellin transform would tend to \(-\infty\) as \(s\downarrow b\), which is impossible for a nonnegative tail. Any possible real zero at the threshold itself has to be the original central zero by real monotonicity on the inverse branch; it is already corrected explicitly. Otherwise boundary off-line poles are conjugate pairs with integer multiplicities, and their finite trigonometric sum gets arbitrarily close at arbitrarily large \(u\) to its value at zero, at least \(2\). This exceeds \(\varepsilon\) and contradicts the proposed lower bound. Without such poles the leading square-root term plus central term proves the bound. Thus applying this criterion along a sequence \(\lambda\downarrow0\) suffices and is necessary for RH for any fixed field. This is an exact global reformulation but not an eventual sign proof near \(\lambda=0\).

