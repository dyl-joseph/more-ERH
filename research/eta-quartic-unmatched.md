# Zeros that survive cancellation between four mixed quartic Hecke factors

For \(N=63,80,128,144\), let \(L_N(s)\) be the weight-one \(L\)-function of \(\eta(az)\eta(bz)\), with \((a,b)=(3,21),(4,20),(8,16),(12,12)\), respectively. These are the two-dimensional Artin factors of dihedral ring class extensions of \(\mathbf Q\). If \(K_N\) is the quartic field fixed by a complex-conjugation reflection and \(E_N\) its real quadratic subfield, the permutation representation gives \(\zeta_{K_N}=\zeta_{E_N} L_N\). The reflection centralizer has order four, so \(K_N\) has two real embeddings. [Sugiyama, Proposition 4.4 and Theorem 4.2](https://doi.org/10.14992/00015567)

**Theorem.** Fix \(u\in\mathbf R\) and any two distinct levels \(N<M\) in this set. In \(T<\Im z\le T+H\), let \(D_N\) and \(D_M\) count the zeros left on each side after cancelling common zeros of \(L_N(z)\) and \(L_M(z+iu)\) to the smaller multiplicity. For \(1\le H\le T\), as \(T\to\infty\),
\[
 \min(D_N,D_M)\ \ge\ \frac{H}{2000\pi}-O_u(\log T).
\]
In particular there is a \(C_u\) such that each side contributes at least \(H/(4000\pi)\) uncancelled zeros whenever \(C_u\log T\le H\le T\) and \(T\) is sufficiently large. All six pairs may use the same \(C_u\). The count includes multiplicities and the whole critical strip. It gives no assertion about which of those zeros are on the critical line. The constants implicit in the logarithmic error have not been evaluated.

## Zero sums in a common coordinate

Write \(B=(T,T+H]\) and use \(z\) as the coordinate of both divisors. A zero \(w\) of the unshifted \(L_M\) in \(B+u\) contributes at \(z=w-iu\). Define \(b_L(x)\) by \(-L'/L(s)=\sum b_L(n)n^{-s}\). For fixed \(x>1\), Landau's formula gives
\[
 \sum_{\Im z\in B} x^{z}=
 -\frac H{2\pi}b_{L_N}(x)+O_{N,x}(\log T)
\]
for the first divisor. For the second apply this formula to \(w\) and multiply by \(x^{-iu}\). Its main coefficient becomes \(x^{-iu} b_{L_M}(x)\). In particular, every weight below is evaluated at \(z=w-iu\) on the second divisor. The main term follows by subtracting the two cumulative Landau formulas, so the same error applies in a short interval. [Akbary–M. R. Murty, §2, equation (5)](https://doi.org/10.1090/crmp/046/10)

Let \(d\nu\) denote the second divisor minus the first, restricted to \(B\). The weight-one completions have the common factor \(\Gamma(s)\) and the respective factors \((\sqrt N/(2\pi))^s\), by eta inversion and Mellin transformation. The Riemann–von Mangoldt formula therefore gives
\[
 \int 1\,d\nu = D_M-D_N
 =\frac{H}{2\pi}\log(M/N)+O_u(\log T).
\]
Indeed the common gamma phase at the two translated endpoints changes by \(O_u(1)\) in the difference of interval counts for \(1\le H\le T\), by Stirling's formula. Both zero divisors are invariant under \(z\mapsto1-\bar z\), even after the vertical translation. Consequently, for either divisor, \(x>1\), and \(\phi\in\mathbf R\),
\[
 \sum \Re\cosh((z-1/2)\log x+i\phi)
 = x^{-1/2}\Re\!\left(e^{i\phi}\sum x^z\right).
\]
This identity uses the symmetry of the complete multiset. [Booker, §4, equations (4.2)–(4.6)](https://arxiv.org/pdf/math/0507502#page=13)

## Local inputs

Write \(X=p^{-s}\) and \(L_{N,p}(s)=1/P_{N,p}(X)\). The denominators needed in the proof are as follows.

| Prime | Level 63 | Level 80 | Level 128 | Level 144 |
|---|---|---|---|---|
| 2 | \(1+X^2\) | \(1\) | \(1\) | \(1\) |
| 5 | unused | \(1+X\) | \(1-X^2\) | unused |
| 13 | unused | \(1-X^2\) | \(1-X^2\) | \((1+X)^2\) |

Since \(a+b=24\), the eta expansion is \(q\prod_{j\ge1}(1-q^{aj})(1-q^{bj})\). At level 63 it gives \(a(2)=0,\ a(4)=-1\). The prime 2 is unramified there, with determinant \(({-7}/2)=1\) since \(-7\equiv1\bmod8\). Independently, the Hecke relation \(a(4)=a(2)^2-\det(\mathrm{Frob}_2)\) gives the same determinant. The even levels have only odd supported indices, so their entire 2-factors equal one.

At level 80 the coefficient of \(q^5\) is \(-1\) from the first \(1-q^4\); this is a ramified prime. The usual bad-prime Euler factor of a Hecke newform is \(1/(1-a(5)X)\), giving \(1/(1+X)\). The coefficient of \(q^{25}\) is \(1\). At level 128 the coefficient \(a(5)=0\). At 13 the coefficients at levels \(80,128,144\) are \(0,0,-2\). At 80 the \(q^{12}\) contributions to the product after the initial \(q\) cancel, at 128 the exponent 12 is outside the support, and at 144 the coefficient comes from \((1-q^{12})^2\). The determinants at the good primes in the table use the quadratic discriminants \(-20,-8,-4\), respectively. [Sugiyama, Proposition 4.4 and Fourier tables in §4.2](https://www.academia.edu/110004400/On_a_Congruence_of_Fourier_Coefficients_of_an_Eta_Product)

## Level 63 against the three even levels

Let \(x=4\). Its local factor gives \(b_{L_{63}}(4^k)=(-1)^k\log4\) for \(k\ge1\), while \(b_{L_M}(4^k)=0\). Put \(v_j=(j+1)(11-j)\) for \(0\le j\le10\) and \(C_k=\sum_{j=0}^{10-k}v_jv_{j+k}\). The eleven \(C_k\) are
\[
 8294,\ 8008,\ 7293,\ 6288,\ 5124,\ 3920,\ 2779,\ 1784,\ 994,\ 440,\ 121.
\]
Use the real harmonic function
\[
 P(z)=1+2\sum_{k=1}^{10}\frac{C_k}{C_0}
 \frac{\Re\cosh(k(z-1/2)\log4)}{\cosh(k\log4/2)} .
\]
On both vertical edges it equals \(\left|\sum v_j e^{ij\Im(z)\log4}\right|^2/C_0\), which lies in \([0,286^2/8294]\). Periodicity and the maximum principle on the strip cylinder give \(0\le P(z)<10\) throughout the closed critical strip. The paired zero sum and the prime-power coefficients now give
\[
 \int P\,d\nu=\frac H{2\pi}\left(\log(M/63)+4\log4
   \sum_{k=1}^{10}\frac{(-1)^k C_k}{8294(4^k+1)}\right)+O(\log T).
\]
The rational sum is
\[
 -37557434736540741732341337041/248675473864853071139024401766<-151/1000.
\]
Since \(\log(144/63)<827/1000\) and \(\log4>1386/1000\), the parenthesis is less than \(-317/31250<-1/100\). In particular \(-10D_N\le \int P\,d\nu<-H/(200\pi)+O_u(\log T)\).

## The other three pairs

Use the test \(P(z)=1+\Re\cosh((z-1/2)\log p+i\phi)/\cosh(\log p/2)\), for which \(0\le P\le2\). The normalized main coefficient of \(\int P\,d\nu\), after removing \(H/(2\pi)\), is
\[
 \log(M/N)-\frac{2}{p+1}\Re\!\left[e^{i\phi}
      (p^{-iu}b_{L_M}(p)-b_{L_N}(p))\right].
\]
For \(80,128\) take \(p=5,\ \phi=0\). This coefficient is \(\log(128/80)-2\log5/6<-1/20\). For \(80,144\) and \(128,144\) take \(p=13,\ \phi=\pi+u\log13\). The coefficient is at most \(\log(144/80)-4\log13/14<-1/10\). The lower bounds for \(D_N\) exceed the one already proved for the level-63 pairs. In all six comparisons, adding the unweighted excess \(D_M-D_N=H\log(M/N)/(2\pi)+O_u(\log T)\) supplies the stated bound for \(D_M\). This proves the theorem.

## Exact finite checks

The following standard-library Python script verifies the rational bounds and the needed eta coefficients. The log series for \(v\ge1\) uses \(y=(v-1)/(v+1)\). After 100 terms its omitted positive tail is at most \(2y^{201}/(201(1-y^2))\).

~~~python
from fractions import Fraction as F

def log_bounds(v):
    y = (v-1)/(v+1)
    lo = 2*sum(y**(2*j+1)/(2*j+1) for j in range(100))
    return lo, lo + 2*y**201/(201*(1-y*y))

q = [(j+1)*(11-j) for j in range(11)]
C = [sum(v*q[j+k] for j,v in enumerate(q[:11-k])) for k in range(11)]
S = sum(F((-1)**k*C[k], C[0]*(4**k+1)) for k in range(1,11))
assert sum(q)**2 < 10*C[0] and S < F(-151,1000)
assert log_bounds(F(144,63))[1] < F(827,1000)
assert log_bounds(F(4))[0] > F(1386,1000)
assert log_bounds(F(128,80))[1]-log_bounds(F(5))[0]/3 < -F(1,20)
assert log_bounds(F(144,80))[1]-2*log_bounds(F(13))[0]/7 < -F(1,10)

def eta_coefficients(a,b,maximum=25):
    coeff = [0]*(maximum+1)
    coeff[1] = 1
    for d in (a,b):
        for j in range(d,maximum+1,d):
            for n in range(maximum,j-1,-1):
                coeff[n] -= coeff[n-j]
    return coeff

pairs = [(3,21),(4,20),(8,16),(12,12)]
assert [[eta_coefficients(a,b)[n] for n in (2,4,5,13,25)] for a,b in pairs] == [
    [0,-1,0,0,1], [0,0,-1,0,1], [0,0,0,0,1], [0,0,0,-2,-1]]
~~~
