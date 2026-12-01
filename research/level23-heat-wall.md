# A finite positive-heat slab for the level-23 primitive factor

Put \(K(v)=e^{v/2}\eta(ie^v/\sqrt{23})\eta(23ie^v/\sqrt{23})\) and \(H_l(z)=\int_{\mathbb R}K(v)e^{lv^2+izv}\,dv\). The ordinate is the physical height of \(s=1/2+iz\) at \(l=0\). Let \(B=8207/16=512.9375\).

**Theorem.** For every \(0\le l\le1/8\), there are exactly 812 zeros in \(0<\Re z<B\). Every one is real and simple. There are 812 corresponding negative zeros. A single stationary wall satisfies
\[
 \Re H_l(B+iy)>5\cdot10^{-350}\qquad(0\le l\le1/8,\quad |y|\le1/2).
\]
This is a finite-ordinate assertion. It gives a lower-side input to a global moving-strip argument. It supplies no high-ordinate upper-side estimate at \(l=0\).

## Verifying the initial count

The [height-500 certificate](level23-height500.md) proves \(N(500)=787\), and selects a distinct real zero in each of 38 further disjoint sign-change brackets with right endpoints \(b\le520\). It gives \(\sum_b(520-b)=6034/16\) and \(\int_{500}^{520}N(t)\,dt<16118.053176+6\). The baseline formed from the original 787 zeros and the selected 38 is therefore within
\[
 16118.053176+6-20\cdot787-6034/16=6.928176
\]
of that integral. Any additional zero by \(B\), including any additional multiplicity, contributes at least \(520-B=7.0625\) beyond the baseline. This is impossible. The sign-change list contains exactly 812 right endpoints at most \(B\). A grid endpoint cannot lie in the interior of another grid bracket. Positivity of \(K\) gives \(H_l(0)>0\).

## Uniform wall verification

Run the two Node.js programs in this directory. The second imports the fixed-point kernel construction from the first.

~~~sh
node level23-height500.js
node level23-heat-wall.js
~~~

Evenness expresses the desired real part as the Fourier transform at \(B\) of \(K(v)e^{lv^2}\cosh(yv)\). With \(m=256\), truncate the trapezoidal sum on the mesh \(v_k=k/m\) to \(|v_k|\le7\). On \(v=x\pm i\), \(x\ge0\), the previous eta bound gives an integrand modulus before the Fourier factor of at most \(5\exp(x+x^2/8-.65e^x)\). The power series for \(e^x\) gives \(x+x^2/8\le .5 e^x\), so the integral on either shifted line is less than \(10/.15<67\). Evenness handles \(x<0\). Poisson summation bounds the aliases by \(134e^{B-2\pi m}/(1-e^{-2\pi m})<10^{-420}\). For \(x\ge7\), \(x+x^2/8\le.1e^x\) by comparison of logarithmic derivatives and the inequality at 7. The real-axis tail envelope is \(2e^{-1.2e^x}\). The integral test bounds the two truncated tails by \(4e^{-1.2e^7}/1.2<10^{-425}\).

Let \(U=8l,\ V=4y^2\), both in \([0,1]\). The finite real wall sum expands as
\[
 \sum_{j,k\ge0}\mu_{j+k}\,
 \frac{(49/8)^j(49/4)^k}{j!(2k)!}U^jV^k,\qquad
 \mu_n=\frac1m\sum_{|r|\le7m}
 K(v_r)\cos(Bv_r)(v_r/7)^{2n}.
\]
For every \(n\), the sum of coefficient factors with \(j+k=n\) is at most \((49/4)^n/n!\), since \((2k)!\ge2^kk!\). Every \(|\mu_n|<71\) by the weight bound of 5 and the finite mesh length. Hence dropping \(j+k>400\) costs less than \(10^{-425}\), by the ratio test and \(401!\ge(401/e)^{401}\).

The verifier computes the moments in units of \(D^{-1}=10^{-425}\). The kernel weights individually have errors less than \(10^{-400}\). The midpoint of the certified base cosine differs from the true value by less than \(3000/D\). Chebyshev's derivative bound \(|T_k'|\le k^2\) on \([-1,1]\), and \(|U_{k-1}|\le k\) for the propagation of roundoff in its recurrence, bound each reconstructed cosine error by \(3001 k^2/D\). All sampled weights are below 5. Each multiplication by \(v_r^2/49\le1\) adds at most \(1/D\) to the accumulated term error. Thus uniformly for \(0\le n\le400\) the moment error is below \(10^{-397}\). Summing with the coefficient majorant gives an error below \(10^{-397}e^{49/4}<10^{-391}\). Together with the preceding analytic tails the total is below \(10^{-389}\).

For \(j+k\le40\) the program rounds each reconstructed monomial coefficient down, giving a lower polynomial on the unit square. In each variable it then converts to the nonnegative Bernstein basis of degree 40. The Bernstein coefficient at index \(r\) for a polynomial with monomial coefficients \(c_j\) is \(\sum_{j\le r}c_j\binom rj/\binom{40}j\), so downward rounding at both transformations preserves a lower bound. The minimum of these tensor coefficients bounds the polynomial below. The sum of the absolute tails \(41\le n\le400\) is bounded above by summing the computed absolute moments times \((49/4)^n/n!\), rounding up. In units of \(10^{-425}\), these are respectively

~~~text
5679936237177795579262343794655277364421228450349964640704468796646856488895
2091799225013010602184769264604659264643627740797612095772493939856
~~~

The verifier checks that their difference exceeds \(5\cdot10^{75}+10^{36}\). This proves the claimed wall bound uniformly on the continuum of heat and transverse coordinates.

## Persistence of the real zeros

De Bruijn strip contraction puts all zeros in \(|\Im z|\le1/2\) at the indicated positive heat times. By evenness and reality both vertical boundaries \(\Re z=\pm B\) are free of zeros. Take horizontal edges at \(\Im z=\pm1\); the argument principle then preserves the total rectangular count through the whole time interval. The family solves \(\partial_l H_l=-\partial_z^2 H_l\) and is jointly entire in \(l,z\). If a real zero \(z_0\) had multiplicity \(d\ge2\) at a first collision time \(l_*>0\), expansion at \(l_*-h,z_0+\sqrt h\,w\), divided by \(h^{d/2}\), would converge locally uniformly to a nonzero multiple of \(e^{\partial_w^2}w^d\). This polynomial equals a constant times the degree-\(d\) Hermite polynomial at \(w/(2i)\); it has at least two distinct nonreal zeros for \(d\ge2\). Thus there were nonreal zeros just before the collision. Initially all rectangle zeros were simple and real, so this contradicts the first-collision choice. The implicit function theorem and compactness of the rectangle justify taking a first collision if reality or simplicity ever fails. The center stays positive, so the positive count stays 812. For \(l>1/8\) de Bruijn gives global reality and the same backwards argument gives simplicity, though zeros can then cross the wall without affecting reality. [de Bruijn's strip theorem](https://doi.org/10.1215/S0012-7094-50-01720-0)
