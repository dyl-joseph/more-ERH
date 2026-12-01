# A level-23 heat barrier at unscaled height 495.3

Set \(c=2\pi/\sqrt{23}\) and
\[
 k(z)=e^{z/2}\eta(ie^z/\sqrt{23})\eta(i\sqrt{23}e^z),\qquad
 F_\lambda(p)=\int_{\mathbb R} k(u)e^{\lambda u^2+pu}\,du .
\]
The eta transformation at zero makes \(k\) even; it is real on the real axis and analytic for \(|\Im z|<\pi/2\). With \(T=4953/10\) and \(\beta=25/16\), the finite certificate gives
\[
 \tfrac12\Re\!\left[e^{\beta T-i\beta a}F_\lambda(a+iT)\right]>0.104
 \qquad (|a|\le1/2,\ 0\le\lambda\le71/1000).
\]
The sign and lower bound refer to the normalization in the displayed integral. The computation uses only mpmath 1.3.0 and Python integer arithmetic. Run [level23-heat-barrier.py](level23-heat-barrier.py) to reproduce the certificate.

## Contour and discretization

Shift \(u\) to \(v+i\beta\) in the defining integral. Evenness and conjugation reduce the left side of the inequality to
\[
 \int_0^\infty \cosh(av)\Re\!\left[k(v+i\beta)
             e^{\lambda(v+i\beta)^2+iTv}\right]\,dv .
\]
For the integration error use the **whole-line** analytic function
\(g(v)=e^{av+iTv}k(v+i\beta)e^{\lambda(v+i\beta)^2}\), before taking half its real part. The mesh is \(h=1/2048\); the half-line sum has half weights at 0 and 9.

Here are uniform bounds for the trapezoid rule. Put \(\delta=1/256\). For \(\theta=\beta,\beta\pm\delta\), and \(x\ge0\), Euler's pentagonal formula gives
\[
 |k(x+i\theta)|\le 40000 e^{x/2}e^{-c\cos(\theta)e^x}.
\]
Indeed, with \(r=e^{-c\cos(\theta)e^x}\), the absolute sums in the two Euler factors are bounded by \(2/(1-r)\) and \(2/(1-r^{23})\). Also \(c\cos(\beta+\delta)>0.0056\). Evenness and conjugation give the reflected bound for negative \(x\). They also justify the initial contour shift by decay of the vertical edges.

Each of the two boundary \(L^1\) norms of \(g\) in \(|\Im v|\le\delta\) is bounded by
\[
 e^{T\delta}\left[24\cdot40000\,e^{0.071\cdot144+12}+80000\right].
\]
On \(|x|\le12\), use \(e^{0.071x^2+|x|}\) for the remaining growth. For \(x\ge12\), \(0.071x^2+x\le0.0028e^x\), giving a tail integral less than 1 before multiplication by 40000. Shifting the Fourier integrals by \(\pm i\delta\) bounds the nonzero Poisson aliases by the sum of those two norms divided by \(e^{2\pi\delta/h}-1\), less than \(10^{-4}\). On the mesh itself \(c\cos\beta>0.010\); for \(x\ge9\), \(0.071x^2+x\le0.002e^x\). Thus truncating at 9 and using half weight there costs less than \(10^{-20}\), by the decreasing bound \(40000e^{-0.008e^x}\) and integral comparison.

## Uniform parameter enclosure

At the mesh nodes \(u_j=j/2048\), put \(z_j=u_j+i\beta,\ \lambda_0=71/2000\), and \(g_j=k(z_j)e^{\lambda_0 z_j^2+iTu_j}\). The program computes their signed moments through degree 78. It then expands the remaining heat and spatial factors in \(X=(\lambda-\lambda_0)/\lambda_0\) and \(Y=4a^2\) over the full rectangle \([-1,1]\times[0,1]\). The respective truncation degrees are 25 and 14. Precisely, if \(M_r\) is the complex trapezoid sum of \(g_j u_j^r\) including mesh and endpoint weights, the coefficient of \(X^kY^m\) is
\[
 \frac{\lambda_0^k}{k!(2m)!\,4^m}\Re
     \sum_{\nu=0}^{2k}\binom{2k}{\nu}(i\beta)^{2k-\nu}M_{\nu+2m}.
\]
Here \(|(\lambda-\lambda_0)z_j^2|<3\) and \(|a u_j|\le4.5\). The loss in the product of the two truncated series is at most
\(e^{7.5}(3^{26}/26!+4.5^{30}/30!)\) times the mesh-weighted total absolute mass, below \(1.2\cdot10^{-8}\) with the certified mass upper bound 39.

The nodal approximation uses signed fixed-point complex numbers at scale \(P=2^{112}\). Interval exponentials at 55 decimal digits enclose \(q=e^{-ce^{z_j}}\) and \(e^{z_j/2+\lambda_0 z_j^2+iTu_j}\). Component widths after scaling are checked to be less than 1 before integer conversion; each resulting complex error is less than \(4/P\). In
\[
 k(z_j)=e^{z_j/2}q\sum_{\nu\in\mathbb Z}(-1)^\nu q^{\nu(3\nu-1)/2}
      \sum_{\mu\in\mathbb Z}(-1)^\mu q^{23\mu(3\mu-1)/2},
\]
the cutoffs are \(|\nu|\le58,\ |\mu|\le14\). Since \(|q|\le e^{-0.010}\), the two omitted tails are respectively less than \(8\cdot10^{-23}\) and \(10^{-32}\), by geometric comparison. For the second bound the first exponent is \(23\cdot330\). Exact and approximated positive powers in the truncated sums have modulus at most 1. In detail, each complex multiplication rounds by less than \(2/P\). Induction gives error below \(8d/P\) in a power \(q^d\) of degree \(d\le7000\), which also keeps each approximated positive power below 1 since the exact modulus is at most \(e^{-0.010}\). The two finite sums have at most 117 and 29 terms, and the prefactor has modulus less than 1700. Combining these bounds gives error less than \(10^{-16}\) per \(g_j\). The contribution to the full rectangular estimate is bounded by \(9e^{7.5}10^{-16}\). The subsequent moment accumulation itself uses exact integers until interval evaluation of the coefficients.

Interval Horner evaluation, splitting the longer side only when an enclosure fails to clear 0.105, certifies all 36 resulting boxes. The smallest polynomial lower endpoint exceeds 0.10777; the fixed-point absolute-mass upper bound is 38.258. Subtracting the preceding errors proves the claimed lower bound.

## Consequence for the low zeros

Take the verified critical-line zero count for the level-23 factor through height 500 as the initial input. The barrier and its reflected counterpart then keep zeros from entering the rectangle \(|\Im p|<495.3,\ |\Re p|<1/2\) as \(\lambda\) varies from 0 to 0.071. The classical de Bruijn strip bound excludes the other two sides for positive heat. At an axis zero of multiplicity \(m\), the heat equation in the height variable is \(\partial_\lambda H=-\partial_T^2 H\). At small positive time increment \(\epsilon\), the leading local polynomial on the \(\sqrt{\epsilon}\) scale is a rescaled Hermite polynomial with \(m\) distinct real zeros. Rouché and real symmetry place the outgoing branches on the real height axis; the reverse expansion would have nonreal branches for \(m\ge2\). These local facts on a compact rectangle give axis reality throughout the interval and simplicity at positive time. This establishes the finite-height continuation; zeros at larger heights still require separate control.

The [initial interval and Turing certificate](erh-global-review/height500/README.md) gives 787 positive simple zeros through 500. Its [isolating-cell data](erh-global-review/height500/verified-relative.json) place 778 below 495.3. The right endpoint of the last cell below the barrier is 494.9375; the next cell starts at 495.6875. Since the positive kernel also makes the central value positive, exactly 778 positive simple zeros remain below 495.3 for every heat time from 0 through 0.071.
