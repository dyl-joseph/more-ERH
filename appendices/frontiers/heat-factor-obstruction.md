# A fixed factor can remain off-axis as the approximating heat threshold tends to zero

In centered \(w\)-coordinates use the positive heat operator \(T_\lambda=e^{\lambda\partial_w^2}\), so the desired zero axis is \(\Re w=0\). Fix \(a>0\) and set
\[
 P(w)=w^2-a^2,\qquad F_N(w)=P(w)\cosh(Nw).
\]
These real even entire functions of order one have the same fixed off-axis zeros \(\pm a\) at time zero. Everything else at time zero is already on the axis. Nevertheless all the zeros of \(T_\lambda F_N\) are on the axis when \(\lambda=C/(2N)\) for any fixed \(C>a\) and all sufficiently large \(N\). This is an abstract heat-flow counterexample to an inference by common factors; these are not claimed to be arithmetic completions.

For \(\lambda\ge0\), put \(d=2\lambda N\) and \(b^2=a^2-2\lambda\). The exact commutator gives
\[
 T_\lambda F_N(w)=\frac12 e^{\lambda N^2}
       \left[e^{Nw}((w+d)^2-b^2)
              +e^{-Nw}((w-d)^2-b^2)\right].
\]
For example this follows by applying the Gaussian convolution to \(e^{Nw}P(w)\), completing the square; there is no limiting argument. If \(d>b\ge0\) then \(d-b,d+b>0\), and at \(\Re w>0\)
\[
 |(w+d)^2-b^2|>|(w-d)^2-b^2|
\]
by comparing each factor \(w+(d\pm b)\) with \(w-(d\pm b)\). The exponential weights strengthen that inequality, so cancellation is impossible. Evenness excludes the whole left half-plane as well. Taking \(d=C>a\) gives the upper claim.

Conversely, for fixed \(\varepsilon\in(0,a)\), all sufficiently large \(N\), and every \(0\le\lambda\le(a-\varepsilon)/(2N)\), put \(w_0=(a-d)/2\ge\varepsilon/2\). The leading positive-side polynomial at \(w_0\) is uniformly strictly negative, since \(w_0+d\le a-\varepsilon/2\) and \(b^2=a^2+O_a(1/N)\); the bounded opposite term is exponentially suppressed by \(e^{-2Nw_0}\). At \(w=2a\), the leading term is strictly positive and dominates the other similarly. Thus a positive real zero persists for each of those times by continuity. Writing \(\Lambda_N\) for the infimum of nonnegative times when all zeros are on-axis, this proves \(\lim_{N\to\infty}N\Lambda_N=a/2\), despite the fixed undeformed off-axis pair.

The mechanism is the shift \(P(w)\mapsto (T_\lambda P)(w\pm2\lambda N)\) in the two halves, not an effect confined to the new factor. More generally, a rapidly varying exponential prefactor can contribute a finite shift when \(\lambda\to0\) and its exponent grows as \(1/\lambda\). Thus even an exact fixed factor in every higher-conductor zero-time function would not, without further uniform control, justify using a heat threshold tending to zero to locate its zeros. This model does not prove any obstruction specific to arithmetic Euler products.
