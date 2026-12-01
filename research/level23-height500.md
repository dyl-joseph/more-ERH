# The 787 positive zeros through height 500 of the level-23 Hecke L-function

Let \(F=\mathbf Q[x]/(x^3-x-1)\) and \(L(s)=\zeta_F(s)/\zeta(s)\). The completed function \(\Lambda(s)=(\sqrt{23}/(2\pi))^s\Gamma(s)L(s)\) has exactly 787 zeros, counted with multiplicity, in \(0<\Im s\le500\). Each is simple and has real part \(1/2\). Conjugation gives the negative ordinates. This certificate concerns the primitive factor and this finite height. It does not address higher zeros or rule out overlap with zeros of \(\zeta\).

Run \(\verb|node level23-height500.js|\) from this directory. It uses ECMAScript integer arithmetic and requires no third-party packages. The JSON output lists the right-end numerators \(j\) of every observed sign change, in increasing order. Each corresponding open interval is \(((j-1)/16,j/16)\).

## Fourier integral and rigorous quadrature

The weight-one eigenform \(f(z)=\eta(z)\eta(23z)\) has \(L(f,s)=L(s)\). Write \(c=2\pi/\sqrt{23}\), \(\theta(y)=f(iy/\sqrt{23})=\sum_{n\ge1}a_n e^{-cny}\), and \(K(v)=e^{v/2}\theta(e^v)\). Eta inversion gives \(K(-v)=K(v)\). The eta product is positive for positive imaginary arguments, so \(K\) is positive on the real axis. Mellin transformation and analytic continuation give
\[
 \Xi(t)=\Lambda(1/2+it)=\int_{\mathbb R}K(v)e^{itv}\,dv.
\]
It is real on the real \(t\)-axis. The positive Laplace integral also gives \(\Lambda(s)>0\) for every real \(s\), in particular at its center. The coefficients are those of a unitary ideal class character of \(\mathbf Q(\sqrt{-23})\). The ideal count gives \(|a_n|\le d(n)\le n\), including the ramified prime. [Level-23 form and Artin representation](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/1/b/a/) · [Sugiyama, Introduction and §4](https://www.academia.edu/110004400/On_a_Congruence_of_Fourier_Coefficients_of_an_Eta_Product)

Put \(H=256\) and \(m=7H=1792\). At \(t=j/16\) for \(0\le j\le8320\), the verifier computes
\[
 Q(t)=H^{-1}\left(K(0)+2\sum_{k=1}^m K(k/H)\cos(kt/H)\right).
\]
The kernel is holomorphic in \(|\Im v|<\pi/2\), where eta inversion continues to give evenness. For \(v=x\pm i\), \(x\ge0\), use \(c\cos(1)>0.65\) to get
\[
 |K(x\pm i)|\le 5 e^{x/2}\exp(-0.65 e^x).
\]
Indeed the coefficient majorant sums to \(q/(1-q)^2\), \(q=\exp(-c\cos(1)e^x)\), and \((1-e^{-0.65})^{-2}<5\). Evenness treats \(x\le0\). The integral on each horizontal line is less than \(10e^{-0.65}/0.65<16\). The same decay uniformly on the intervening strips justifies contour shift, hence \(|\Xi(y)|<16e^{-|y|}\). Poisson summation on the infinite mesh gives discarded aliases of total size at most \(40\exp(520-2\pi H)<10^{-425}\).

On \(x\ge0\) the real kernel is bounded by \(2e^{x/2}\exp(-1.3e^x)\), a decreasing envelope. The integral test on the real mesh beyond \(k=m\), applying \(e^{-x/2}\le1\) after substitution \(z=e^x\), bounds both omitted tails together by \(4\exp(-1.3 e^7)/1.3<10^{-425}\).

Euler's pentagonal formula gives
\[
 a_n=\sum_{1+r(3r-1)/2+23s(3s-1)/2=n}(-1)^{r+s}.
\]
For \(n\le900\), \(|r|,|s|\le40\) includes every term. On the positive mesh \(q=e^{-c e^v}<0.28\). The error in truncating the theta sum after \(n=900\) is bounded by \(\sum_{n>900}nq^n <2000(0.28)^{901}<10^{-425}\).

## Integer arithmetic and sign certification

Write \(D=10^{425}\). Interval endpoints lie in \(D^{-1}\mathbf Z\). All interval operations round outwards. Only positive operands enter the interval product and quotient. The verifier encloses \(\pi\) by Machin's formula with 325 alternating terms for each arctangent. It encloses \(\sqrt{23}\) by the integer square root of \(23D^2\). To compute \(e^x\), it divides \(x\) by 4096, checks the reduced argument lies in \([0,1]\), sums through degree 251, adds twice the first omitted term to the upper bound and squares 12 times. It encloses \(\cos x\) by the degree-322 Maclaurin polynomial and the corresponding degree-324 upper bound. The alternating tail decreases for the arguments used. To enclose \(\log v\), it reduces by powers of two and uses \(2\sum_{k\ge0}y^{2k+1}/(2k+1)\), \(y=(v-1)/(v+1)\le1/3\). Twice the first omitted term bounds the remainder in the half-log series.

After including the theta tail each weight \(K(k/H)\) has a checked interval width below \(10^{-400}\), and lies below 5. The code takes midpoint integers \(w_k\) of these intervals. Each base cosine \(\cos(t/H)\) lies within \(3000/D\) of \(y/D\), its midpoint clipped at 1. For \(|x|\le1\), the Chebyshev polynomials satisfy \(|T_k(x)|\le1\) and \(|T_k'(x)|\le k^2\). Replacing the true argument by \(y/D\) thus changes \(Q\) by less than \(3000\cdot10(m+1)^3/(H D)\). Replacing the weights adds at most \(2(m+1)10^{-400}/H\). In Clenshaw's recurrence each division truncation is equivalent to perturbing a single cosine coefficient by at most \(1/D\). The endpoint and final divisions contribute at most \(2/D\) after the factor \(1/H\). These errors and the two analytic tails together are below \(10^{-375}\).

Every reconstructed absolute sample exceeds \(10^{-375}\). In units of \(1/D\) the smallest numerator is 6967239348040268594741736336868362160406755796482318478600693335908872. There are 787 disjoint sign-changing intervals through 500, and 38 more through 520. For the latter let \(b=j/16\) be the right endpoints. They satisfy \(\sum_b(520-b)=6034/16\).

## Counting all zeros

Use Booker's equations (4.4)–(4.8) and Theorem 4.5. Here \(r=2\), \(\mu_1=0,\mu_2=1\), conductor 23, Euler parameter bound \(\theta=0\), and root number \(+1\). The center is positive. Thus \(N(t)=\Phi(t)+S(t)\) counts zeros with \(0<\Im s\le t\), with the right-hand convention at a zero ordinate, where the duplication formula gives
\[
 \Phi(t)=\frac{t\log(\sqrt{23}/(2\pi))+\Im\log\Gamma(1/2+it)}{\pi}.
\]
For endpoints \(A=500\), \(B=520\), take \(X=100\). Booker's condition (4.19) holds since \(A^2>3.5^2+100^2\). In (4.37), \(Q(s)=23s(s+1)/(2\pi)^2\), so \(\log|Q(3/2+it)|<13\) at both endpoints. The stated \(c_0<6\), \(1/4+\log2-1/2<0.45\), and \(2/(\sqrt2(100-5))<0.02\) then give \(\int_A^B S(t)\,dt<6\). [Booker, *Artin's conjecture, Turing's method and the Riemann hypothesis*, §4](https://arxiv.org/pdf/math/0507502#page=14)

From Booker's (4.6) and \(\log(1+u)\le u\), for \(t>0\) we have \(\Im\log\Gamma(1/2+it)\le t\log t-t+1/t\). Put \(G(t)=t^2\log(t\sqrt{23}/(2\pi))/2-3t^2/4\). Outward interval evaluation gives
\[
 \int_A^B\Phi(t)\,dt\le \{G(B)-G(A)+(B-A)/A\}/\pi
 <16118.053175428 .
\]
For \(A<t\le B\), \(N(t)\ge N(A)+\#\{b\le t\}\) because each recorded interval already contains a zero of odd multiplicity. Integrating gives
\[
 20 N(500)\le \int_A^B(\Phi+S)-6034/16
 <16118.053175428+6-6034/16<20\cdot788 .
\]
This inequality also counts a zero at exactly \(t=A\) under the right-hand convention, since all 38 trailing sign changes occur strictly above that ordinate. The 787 sign changes below 500 give the matching lower bound. Every such interval therefore contains a single simple zero of the primitive factor, and these exhaust its positive zeros to height 500.
