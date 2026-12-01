# The level-23 heat integral at height 500

At unscaled height \(T=500\) and heat \(\lambda=9/128\), the sum of the absolute values of the nonleading Fourier terms through index 200 in the positive half of the horizontal Gaussian integral exceeds the absolute value of the leading term. All constants below concern this one ordinate and heat. The calculation identifies an obstruction to an absolute-value estimate. The phases and the full transform can still exhibit cancellation.

Put \(Q=\sqrt{23}/(2\pi)\), \(z=1/2+iT\), and write
\(\eta(v)\eta(23v)=\sum_{n\ge1}a_n e^{2\pi i n v}\). The completed function is \(Q^s\Gamma(s)L(s)\), up to a positive constant. The \(n\)-th term obtained by subtracting the corresponding finite Dirichlet polynomial from \(L\) in the positive half of the Gaussian integral at \(z\) is
\[
 J_n=a_n n^{-z}Q^z\Gamma(z)\int_0^\infty
     e^{-x^2/(4\lambda)} (Q/n)^x
     \frac{\Gamma(z+x)}{\Gamma(z)}\,dx .
\]
This defines every finite term directly. The Dirichlet series need only converge on the right of 1. No interchange with the full infinite series at \(x=0\) is used.

Set \(b=\log(QT)\), \(d=\pi/2\), and
\[
 M=|Q^z\Gamma(z)|\sqrt{4\pi\lambda}\,
        e^{\lambda(b^2-d^2)},\quad
 w_n=|a_n|e^{\lambda\log^2n}n^{-1/2-2\lambda b},\quad
 e_n=\tfrac12e^{\lambda(d^2-(b-\log n)^2)} .
\]
Replacing \(\Gamma(z+x)/\Gamma(z)\) by \(e^{x\log(iT)}\) and integrating over the entire real axis gives modulus \(Mw_n\). In units of that modulus the absolute Gaussian envelope is \(e^{\lambda d^2}\) times the probability density of \(X_n\sim N(2\lambda(b-\log n),2\lambda)\). For \(1\le n\le200\), the mean is between 0 and 0.84. Omitting the negative half-line costs at most \(Mw_ne_n\), by \(\Pr(Z\le-y)\le e^{-y^2/2}/2\) for a standard normal variable and \(y\ge0\).

The gamma approximation costs at most \(0.026Mw_n\) on the positive half-line. To see this, Euler summation for the digamma function gives, for \(\Re v>0\),
\[
 |\psi(v)-\log v|\le\frac1{2|v|}
       +\frac12\int_0^\infty\frac{dh}{|v+h|^2}
       \le\frac{1/2+\pi/4}{|v|}.
\]
Hence \(|\psi(z+y)-\log(iT)|\le(y+1.8)/500\) for \(y\ge0\). After integration, the relative error in the gamma ratio at \(x\) is at most \(e^{h(x)}-1\), where \(h(x)=(x^2/2+1.8x)/500\). On \(0\le x\le3\) this is below \(0.0201\). On \(x>3\), \(h(x)\le0.0022x^2\le0.0043(x-\mathbb E X_n)^2\). Splitting the Gaussian exponent in half therefore bounds
\[
 \mathbb E[e^{h(X_n)}{\bf1}_{X_n>3}]
 \le \frac{\exp(-(3-0.84)^2/(8\lambda))}
 {\sqrt{4\lambda(1/(8\lambda)-0.0043)}}<0.0004 .
\]
Multiplying \(0.0201+0.0004\) by \(e^{\lambda d^2}<1.19\) gives the asserted bound.

It follows that
\[
 |J_1|/M\le 1+e_1+0.026<1.076,\qquad
 \sum_{n=2}^{200}|J_n|/M
 \ge\sum_{n=2}^{200}w_n(1-e_n)-0.026\sum_{n=2}^{200}w_n
 >1.184 .
\]
The following replay uses Euler's pentagonal identity for the integer coefficients and interval elementary functions from mpmath 1.3.0. The index ranges contain every pair that can contribute through 200.

~~~python
from mpmath import iv

iv.dps = 45
I = iv.mpf
lam = I(9) / 128
Q = iv.sqrt(I(23)) / (2 * iv.pi)
b = iv.log(500 * Q)
d = iv.pi / 2
a = [0] * 201
for j in range(-20, 21):
    for k in range(-5, 6):
        n = 1 + j * (3*j - 1) // 2 + 23 * (k * (3*k - 1) // 2)
        if n <= 200:
            a[n] += 1 if (j + k) % 2 == 0 else -1

total = I(0)
retained = I(0)
for n in range(2, 201):
    t = iv.log(I(n))
    w = abs(a[n]) * iv.exp(lam*t*t - (I(1)/2 + 2*lam*b)*t)
    e = iv.exp(lam*(d*d - (b-t)**2)) / 2
    total += w
    retained += w*(1-e)
e1 = iv.exp(lam*(d*d-b*b))/2
assert total < I('1.714') and retained > I('1.229') and e1 < I('0.050')
assert retained - I('0.026')*total > I('1.184')
assert 1 + e1 + I('0.026') < I('1.076')
~~~

The positive-heat argument for the Riemann xi function and the lower bound for Newman constants in the extended Selberg class use a height convention twice the unscaled height used here. [D. H. J. Polymath](https://doi.org/10.1007/s40687-019-0193-1), [A. Dobner](https://doi.org/10.4064/aa200603-23-7)
