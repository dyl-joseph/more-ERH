# The level-23 de Bruijn–Newman constant in physical height

Put \(E=\mathbf Q[x]/(x^3-x-1)\), \(f=\eta(z)\eta(23z)\), \(L(s)=\zeta_E(s)/\zeta(s)=L(s,f)\), \(c=2\pi/\sqrt{23}\), and \(F(s)=c^{-s}\Gamma(s)L(s)\). We use \(s=1/2+iz\) and \(H_\lambda(z)=\int K(v)e^{\lambda v^2+izv}\,dv\), so \(H_0(z)=F(1/2+iz)\) and \(\partial_\lambda H_\lambda=-H_\lambda''\). Let \(\Lambda_{23}\) denote the first heat time with only real \(z\)-zeros. The field has signature \((1,1)\). Our invariant is that of its primitive relative factor.

| Hypothesis on the unheated completion | Certified upper bound for \(\Lambda_{23}\) | Earlier exterior bound |
|---|---:|---:|
| Classical critical strip | 0.073385 | 0.121756350 |
| Source strip \(\lvert\Re s-1/2\rvert\le3/8\) | 0.049162 | 0.069270524 |
| Source strip \(\lvert\Re s-1/2\rvert\le0.373333\) | 0.048841 | 0.068664883 for the slightly narrower reported strip |

The two strengthened inputs are supplied by the respective statements of Hu and Liu if those preprint results are assumed. Only the classical critical strip is needed for the first row. Dobner gives the lower bound \(0\le\Lambda_{23}\). None of these positive times settles reality of the unheated zeros. [Hu, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2610.00216v2#page=2) · [Liu, abstract and Theorem 1.1](https://hexagonmath.org/pdf/2611.00741v1) · [Dobner](https://arxiv.org/pdf/2005.05142) · [Earlier estimate](eta-exterior-heat-bound.md)

## Two analytic inputs

1. At each \(0\le\lambda\le1/8\), exactly 812 zeros lie in \(0<\Re z<8207/16\), all simple and real. The integer certificate gives \(\Re H_\lambda(8207/16+iy)>5\cdot10^{-350}\) for all \(|y|\le1/2\). The Turing integral originally used for height 500 has enough margin to prove completeness up to this ordinate. The argument principle and backward Hermite splitting at a hypothetical first collision propagate that count. Evenness treats negative ordinates. The line \(\Re z=0\) is free of zeros since the positive eta kernel gives \(H_\lambda(iy)=\int K(v)e^{\lambda v^2-yv}\,dv>0\) for real \(y\). [Proof and wall certificate](level23-heat-wall.md) · [Initial Turing count](level23-height500.md)
2. Put \(F_\lambda(s)=\int F(s+h)e^{-h^2/(4\lambda)}\,dh/\sqrt{4\pi\lambda}\). Write \(P(Y,t)=\Re(F_\lambda'/F_\lambda)(1/2+Y+it)\). At \(t\ge8207/16\) set \(\ell=\log(t/c)>5.969\). Uniformly for \(0\le\lambda\le1/8\),
   \[
   P(7/4,t)\ge\ell-.315,\quad
   P(7/2,t\pm2)\le\ell+.083,\quad
   P(2,t\pm2)\le\ell+.287.
   \]
   The arithmetic estimate gives one-sided loss \(0.314315\) at abscissa \(9/4\) and upper losses \(0.076522,0.281299\) at abscissae \(4,5/2\) for every height at least 490. In moving the latter ordinates by two, \(\log(|\sigma+i(t\pm2)|/t)<.005\) for \(\sigma\le4\), as the verifier also checks. The exterior estimates retain the Euler product of the fixed form and compare individual Frobenius traces at 2 and 3. [Proof](level23-exterior-small.md) · [Arithmetic verifier](level23-exterior-small.py)

## A rational inequality for the imaginary velocity

Let \(W\) be the square of the largest imaginary part among the spectral zeros. At positive time a positive maximum is attained, since the fixed positive-heat tail has only real zeros. At almost every time with \(W>0\), choose a simple maximizing zero \(t+iy\) with \(y=\sqrt W\) and \(t>8207/16\), using reflection if necessary. The differentiability, simple-branch, and possible singular-time arguments are those in the earlier exterior proof. The uppermost zero and its conjugate alone give \(W'=-2\) before the other zeros are included. [Positive-time tail](erh-global-review/frontiers/positive-heat-tail.md) · [Edge regularity](eta-exterior-heat-bound.md) · [Polymath, §3](https://arxiv.org/pdf/1904.12438)

Remove those two zeros. Group each remaining pair \(v\pm i\beta\), allowing a single real zero for \(\beta=0\), and put \(D=(t-v)^2\), \(b=\beta^2\). Define
\[
 G(x,D,b)=\frac{D+x-b}{(D+x-b)^2+4Db},\qquad
 G_{Y,h}(D,b)=\tfrac12\!\left[G(Y^2,(\sqrt D+h)^2,b)+G(Y^2,(\sqrt D-h)^2,b)\right].
\]
Each pair contributes \(2G(W,D,b)\) to the force \(J\) in \(W'=-2-4WJ\); each single real zero contributes \(G(W,D,0)\). This is the identity obtained by adding \((y-\beta)/(D+(y-\beta)^2)\) and \((y+\beta)/(D+(y+\beta)^2)\) and dividing by \(y\). The corresponding contribution to \([P(Y,t+h)+P(Y,t-h)]/(2Y)\) is \(2G_{Y,h}(D,b)\) or \(G_{Y,h}(D,0)\). The even Hadamard product supplies this positive Poisson sum with absolute convergence. The pair initially removed contributes exactly \(2G(Y^2,h^2,W)\) to the latter expression.

Take \(A=7/4,\ B=7/2,\ C=2\). The following coefficients give uniform pointwise inequalities
\[
 G(W,D,b)\ \ge\
 aG_{A,0}(D,b)-eG_{B,2}(D,b)-fG_{C,2}(D,b)
 \qquad(0<W\le U,\ D\ge0,\ 0\le b\le W).
\]

| \(U\) | \(a\) | \(e\) | \(f\) |
|---:|---:|---:|---:|
| .04 | 2.71 | 1.25 | .49 |
| .09 | 2.52 | 1.16 | .39 |
| .14 | 2.39 | 1.09 | .33 |
| .19 | 2.23 | 1.00 | .25 |
| .25 | 2.07 | .91 | .19 |

The coefficients were selected numerically and verified as exact rationals. For fixed \(D,b\), \(G(x,D,b)=n/(n^2+4Db)\), \(n=D+x-b\), can have only an interior maximum as \(x\) ranges from \(b\) to \(U\). Thus it suffices to check at \(x=b,U\), with \(G(b,D,b)=1/(D+4b)\) for \(D>0\). At \(D=0, b<W\), \(G(W,0,b)=1/(W-b)\) and the bound follows by continuity. A second uppermost zero with \(D=0, b=W\) would coincide with the simple maximizing zero, and has already been removed with its conjugate.

The rational verifier constructs the two difference numerators after multiplying by their positive denominators. The apparent square roots of \(D\) cancel when the two shifted values are combined. For a numerator \(p(D,b)\) of bidegree \(m,n\), set \(D=u/(1-u)\), \(b=Uv\), and multiply by \((1-u)^m\). A coefficient \(c_{ij}\) of \(D^ib^j\) then contributes \(c_{ij}U^j\binom{k}{j}/[\binom{m}{i}\binom{n}{j}]\) to each tensor Bernstein coefficient at \((i,k)\), \(j\le k\). Exact de Casteljau bisection gives nonnegative Bernstein coefficients on every terminal rectangle of the unit square. For the five rows the two inequalities together require respectively 44, 43, 26, 27, and 20 terminal rectangles. This certifies the entire unbounded \(D\) range and continuous \(b,W\) ranges.

For \(x>b\), \(1/G(x,D,b)=D+x-b+4Db/(D+x-b)\le D+x+3b\). Summing the certified inequality over all the remaining zeros and accounting for the removed pair therefore gives \(J\ge j(W)\), where each admissible row yields
\[
 \frac{a}{A}(5.969-.315)-\frac{e}{B}(5.969+.083)-\frac{f}{C}(5.969+.287)
 -\frac{2a}{A^2-W}+\frac{2e}{4+B^2+3W}+\frac{2f}{4+C^2+3W}.
\]
Here \(j(W)\) is the maximum over rows with \(U\ge W\). The net coefficient of \(\ell\) is positive on every row, so the same lower estimate applies at every ordinate above the finite wall. Each expression decreases as \(W\) increases, and rows can only drop out. Hence \(j(W)\) is nonincreasing. In particular
\[
 \Lambda_{23}\ \le\ \int_0^{\Delta^2}\frac{dw}{2+4w\,j(w)}.
\]
For completeness \(W\) itself is nonincreasing by de Bruijn's strip theorem restarted at each time. The positive simple-branch motion applies at differentiability points, since a multiple uppermost root gives a backward upward splitting of order \(\sqrt h\). The singular part of \(dW\) can only decrease the time needed for extinction. Integrate from any positive time using \(W(\lambda)\le\Delta^2\), then let the starting time decrease to zero. Equivalently, on intervals of continuity of \(j\) use the antiderivative of \(1/(2+4wj(w))\); the finitely many corner levels are single crossing times while \(W>0\) by the strict strip contraction. [de Bruijn, Theorem 13](https://doi.org/10.1215/S0012-7094-50-01720-0)

The verifier divides the \(w\)-interval into 10,000 equal cells. On \([l,h]\) it uses \(2+4l\,j(h)\) as a rigorous denominator lower bound and rounds each cell contribution upward in units \(10^{-15}\). For \(\Delta=1/2,3/8,0.373333\) the exact resulting upper sums are \(0.073384388733813,\ 0.049161577780915,\ 0.048840298981130\). [Rational verifier](level23-heat-contraction.py)

Run from this directory with Python/SymPy and Node.js.

~~~sh
node level23-height500.js
node level23-heat-wall.js
python level23-exterior-small.py
python level23-heat-contraction.py
~~~

## Conductor raising

For self-dual fixed-degree completions of fixed gamma type, including primitive quadratic twists of this form and fixed-signature Dedekind zetas, suppose \(Q_j\to\infty\), \(0\le \lambda_j\log Q_j\le A\), and every deformed approximant has only critical-line zeros. The number in each fixed bounded positive-length ordinate interval \(I\) is \(\sim |I|\log Q_j/(2\pi)\). The right-half-plane logarithmic derivative, divided by \(\tfrac12\log Q_j\), tends to one. Its Hadamard expansion as a Poisson integral gives vague convergence of the normalized ordinate measure to \(dt/\pi\). Hence even multiplication by arbitrary zero-free holomorphic functions or division by a fixed holomorphic factor cannot give a nonzero locally uniform limit on a disk meeting the central line. In quadratic twists chosen to match all fixed Euler factors eventually, Euler-side Gaussian convolution at \(\lambda_j\log Q_j\to a\) recovers \(L(s+a,f)\) after removing the known completion, explicitly weighting each \(n\)-th coefficient by \(n^{-a}\). The exact common-factor example also exhibits the cross derivative under heat. These are obstructions to this proposed descent; the original mixed-cubic primitive factor at heat zero is still open. [Conductor-limit proof](level23-conductor-limit.md) · [Common-factor model](erh-global-review/frontiers/heat-factor-obstruction.md)

In particular the usual high-conductor heat theorem for the primitive Gaussian ring-class quartic factors already makes the zero-count obstruction unconditional for this family. For \(p\equiv7\bmod8\) prime let \(L_p\) be its primitive degree-two order-four dihedral relative factor of conductor \(N_p=4p^2\), associated with the mixed-signature quartic and its real quadratic subfield. For instance take \(\lambda_p=12/\log(p/\pi)\), where the earlier explicit theorem gives all critical-line zeros once \(\log(p/\pi)\ge192\). These completions have Euler parameters bounded by one, the same gamma factors, and real self-dual functional equations, exactly the uniform hypotheses of the conductor-limit proof. Since \(\lambda_p\log N_p\to24\), every fixed interval contains \(\sim |I|\log(4p^2)/(2\pi)\) deformed zeros. Thus the normal-limit obstruction applies to the actual proved all-real sequence even on an arbitrarily small disk meeting the line. [Quartic heat theorem](eta-high-conductor-heat.md) · [Local conductor limit](level23-conductor-limit.md)
