# Formula-first ERH proof and falsification


## Exact falsification formula for the target cubic, no numerical search

For the level-23 relative factor let F(s) be its entire completed L-function, with F(s)=F(1−s). Its positive eta Fourier kernel K on the real line satisfies F(s)=∫ K(t)e^((s−1/2)t)dt and K(t)=K(−t)>0. Decompose the entire cubic completion as the product of ordinary xi and F up to a nonzero constant. A relative off-line zero is also a cubic Dedekind zeta zero (there is no cancellation; both completed factors are entire). Hence one negative Li coefficient of F suffices to falsify ERH even if the corresponding full cubic Li coefficient were not negative. Conversely, relative positivity at every n plus ordinary RH gives the cubic case, not the universal conjecture.

Define dμ(t)=K(t)e^(t/2)dt/F(1), a probability measure on R, and define its real cumulants κ_j by log∫e^(zt)dμ(t)=Σ κ_j z^j/j! near 0. The eta kernel decays faster than every fixed exponential in both directions, justifying its mgf and analytic logarithm near zero. Li's generating function gives the exact formula
\[
 \lambda_n(F)= n[z^n]\log F((1-z)^{-1})
   =n\sum_{j=1}^n\binom{n-1}{j-1}\frac{\kappa_j}{j!}.
\]
Indeed s−1=z/(1−z). These are Toeplitz-like binomial combinations of cumulants, not just positivity of ordinary moments. An analytic proof of all inequalities is still needed. Symmetric positive K gives κ_1>0 by pairing t and −t; κ_2 is a positive variance. Thus the first two Li tests are provably positive without computing a single zero or coefficient. The precise next experiment is to find a structural inequality controlling the higher cumulants after this binomial transform, or to derive a negative value via signed cumulant identities. There is no numerical sweep authorized as a default and no falsification yet. The Li criterion and its arithmetic form are in [Bombieri–Lagarias](https://websites.umich.edu/lagarias/doc/bombieri.pdf) and [Li's original criterion](https://doi.org/10.1006/jnth.1997.2137); the same completed-functional-equation argument applies to the entire degree-two relative factor.

