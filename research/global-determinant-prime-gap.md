# A prime-sensitive ideal determinant: unconditional size and the remaining scale

1 December 2026. This note constructs an actual global lattice determinant for
the discriminant −23 cubic and bounds it without RH. It is a diagnostic
comparison, **not an identification of the missing theta determinant** in
[theta-orientation.md](theta-orientation.md). Its logarithm is exactly the
prime sum already under investigation, so defining it does not prove that sum's
eventual sign. The unconditional bound below has the correct leading term but
an error larger than the prime-square bias.

## 1. A rank-three determinant that retains the degree-one primes

Let

\[
 K=\mathbb Q(\alpha),\qquad \alpha^3-\alpha-1=0,
 \qquad \alpha>1.
\]

The polynomial has no rational root and discriminant −23. Therefore
\(\mathcal O_K=\mathbb Z[\alpha]\), and the signature is \((1,1)\).
For every rational prime \(p\ne23\), let \(\mathcal P_1(p)\) be the prime
ideals of \(\mathcal O_K\) above \(p\) with residue degree one. Then
\(\#\mathcal P_1(p)=r(p)\), the root count used in the repository. Continue
to set \(r(23)=0\).

For an integer \(n\ge2\), define the nonzero integral ideal

\[
 \mathfrak a_n=
 \prod_{\substack{p\le n\\p\ne23}}
 \prod_{\mathfrak p\in\mathcal P_1(p)}
           \mathfrak p^{\,n-p}.
 \tag{1}
\]

Choose any integral basis of \(\mathfrak a_n\), and write its columns in the
fixed integral basis \((1,\alpha,\alpha^2)\) of \(\mathcal O_K\). Let
\(M_n\in M_3(\mathbb Z)\) be the resulting inclusion matrix. Unique
factorization and multiplicativity of ideal norm give

\[
 D_n:=|\det M_n|
   =[\mathcal O_K:\mathfrak a_n]
   =N\mathfrak a_n
   =\prod_{\substack{p\le n\\p\ne23}}p^{(n-p)r(p)}.
 \tag{2}
\]

In particular, with natural logarithms,

\[
 \log D_n=A(n):=\sum_{p\le n}(n-p)r(p)\log p.
 \tag{3}
\]

These equalities are independent of the chosen basis. With ordinary Lebesgue
measure on the Minkowski space \(\mathbb R\times\mathbb C\), whose complex
coordinate means two real coordinates,

\[
 \operatorname{covol}(\mathfrak a_n)
     =\frac{\sqrt{23}}2D_n.
 \tag{4}
\]

For example, \(n=6\) gives only the degree-one prime above 5:
\(\mathfrak a_6=(5,\alpha-2)=(\alpha-2)\), since
\(|N(\alpha-2)|=5\). Its inclusion matrix and determinant are

\[
 \begin{pmatrix}-2&0&1\\1&-2&1\\0&1&-2\end{pmatrix},
 \qquad \det=-5.
\]

This checks the normalization, not an asymptotic prime estimate. The standard
integral-basis, ideal-norm, and covolume facts used here are treated in
[Milne, §§2–4](https://www.jmilne.org/math/CourseNotes/ANT.pdf); Example 2.36
is this cubic itself.

## 2. An unconditional size bound with the correct leading term

**Proposition 1.** There are constants \(c,C>0\), depending only on this
fixed field, such that for all sufficiently large integers \(n\),

\[
 \left|\log D_n-\frac{n^2}{2}\right|
       \le C n^2 e^{-c\sqrt{\log n}}.
 \tag{5}
\]

Equivalently, the same explicit determinant satisfies the two bounds

\[
 \exp\!\left(\frac{n^2}{2}-Cn^2e^{-c\sqrt{\log n}}\right)
 \le D_n\le
 \exp\!\left(\frac{n^2}{2}+Cn^2e^{-c\sqrt{\log n}}\right).
 \tag{6}
\]

**Proof.** The splitting field has group \(S_3\). The permutation character
\(\chi\) on the three roots has values \(3,1,0\) on the identity,
transposition, and three-cycle classes, whose sizes are \(1,3,2\).
Its class average is one. Unconditional effective Chebotarev for this fixed
extension, followed by partial summation, therefore gives

\[
 \Theta_1(y):=\sum_{p\le y}r(p)\log p
       =y+O_K\!\left(y e^{-c_0\sqrt{\log y}}\right).
 \tag{7}
\]

One may use [Thorner–Zaman, Theorem 1.1 and (1.2)](https://arxiv.org/pdf/1803.02823).
If an exceptional zero is retained in
the theorem, its contribution is \(O_K(y^{\beta_1})\) with a fixed
\(\beta_1<1\); it is absorbed into (7), after increasing the field-dependent
threshold. No assertion about absence of exceptional zeros is needed here.
We do not claim numerical values for \(c,C\) or the threshold.

By exact summation of the step function,

\[
 A(x)=\int_1^x\Theta_1(t)\,dt,
 \tag{8}
\]

where the sum defining \(A(x)\) is also meaningful for real \(x\).
The main integral is \((x^2-1)/2\). Split the error integral at
\(\sqrt x\): the first part is \(O_K(x)\), and in the second part
\(e^{-c_0\sqrt{\log t}}\le e^{-c_0\sqrt{\log x}/\sqrt2}\).
Absorb the constant and reduce \(c\). This proves (5). ∎

The theorem invoked in this proof supplies only the established, weaker
prime-distribution estimate (7). It does not assume the eventual sign or a
square-root error for the cubic.

## 3. Exact separation of the known prime-square bias

Let \(\Lambda_K(m)\) be the coefficients of
\(-\zeta_K'(s)/\zeta_K(s)\), so

\[
 \Psi_K(t)=\sum_{m\le t}\Lambda_K(m),\qquad
 \Psi_{K,1}(x)=\sum_{m\le x}(x-m)\Lambda_K(m)
              =\int_1^x\Psi_K(t)\,dt.
\]

At a good rational prime \(p\), write
\(b_j(p)=\chi(\operatorname{Frob}_p^j)\). The local Euler factor gives
\(\Lambda_K(p^j)=b_j(p)\log p\), with \(0\le b_j(p)\le3\).
Define

\[
 \begin{aligned}
 Q_2(x)&=\sum_{\substack{p^2\le x\\p\ne23}}
             (x-p^2)b_2(p)\log p,\\
 Q_{\ge3}(x)&=\sum_{\substack{j\ge3,\ p^j\le x\\p\ne23}}
             (x-p^j)b_j(p)\log p,\\
 B_{23}(x)&=2\log23\sum_{23^j\le x}(x-23^j).
 \end{aligned}
 \tag{9}
\]

The factor at 23 is exact: modulo 23,
\(X^3-X-1=(X-10)^2(X-3)\). The integral power basis has index one,
so there are two primes above 23, each of residue degree one, and the local
zeta factor is \((1-23^{-s})^{-2}\). Hence
\(\Lambda_K(23^j)=2\log23\) for every \(j\ge1\).

Partitioning the Euler coefficients now gives the **unconditional exact
identity**

\[
 A(x)=\Psi_{K,1}(x)-Q_2(x)-Q_{\ge3}(x)-B_{23}(x).
 \tag{10}
\]

The squared-Frobenius character has values \(3,3,0\) on the same three
classes, and therefore average

\[
 \frac{3+3\cdot3+2\cdot0}{6}=2.
\]

The same fixed-field Chebotarev theorem gives

\[
 \Theta_2(y):=\sum_{\substack{p\le y\\p\ne23}}b_2(p)\log p
       =2y+O_K\!\left(y e^{-c_1\sqrt{\log y}}\right).
\]

Since \(Q_2(x)=2\int_1^{\sqrt x}t\Theta_2(t)\,dt\), partial summation
proves

\[
 Q_2(x)=\frac43x^{3/2}
       +O_K\!\left(x^{3/2}e^{-c_2\sqrt{\log x}}\right).
 \tag{11}
\]

Both other terms in (9) are nonnegative. The elementary bound
\(\vartheta(y)=\sum_{p\le y}\log p=O(y)\) gives
\(Q_{\ge3}(x)=O(x^{4/3})\): separate \(j=3\), and bound the remaining
\(O(\log x)\) sums by \(O(x^{1/4})\), using
\(x^{1/4}\log x=O(x^{1/3})\). Also
\(0\le B_{23}(x)\le2x\log x\).

With \(E_{K,1}(x)=\Psi_{K,1}(x)-x^2/2\), (10) consequently becomes

\[
 A(x)=\frac{x^2}{2}-\frac43x^{3/2}+E_{K,1}(x)
 +O_K\!\left(x^{3/2}e^{-c_2\sqrt{\log x}}+x^{4/3}+x\log x\right).
 \tag{12}
\]

No RH assumption enters (9)–(12). The prime ideal theorem only bounds
\(E_{K,1}(x)=O_K(x^2e^{-c_3\sqrt{\log x}})\), by the same integration
argument used above. The ratio of this available error *scale* to the
square-bias scale is

\[
 \frac{x^2e^{-c_3\sqrt{\log x}}}{x^{3/2}}
      =\exp\!\left(\tfrac12\log x-c_3\sqrt{\log x}\right)
      \longrightarrow\infty.
 \tag{13}
\]

This is a comparison of bounds, not a lower bound for the actual error.

The exact missing inequality for this ideal determinant is

\[
 E_{K,1}(n)<Q_2(n)+Q_{\ge3}(n)+B_{23}(n)
 \quad\text{for every sufficiently large integer }n.
 \tag{14}
\]

For example, an independently proved bound
\(E_{K,1}(x)\le(4/3-\delta)x^{3/2}\) for some fixed \(\delta>0\) and
all large \(x\) would suffice. Equation (14), by (10), is exactly
\(\log D_n<n^2/2\), the repository's prime-sign criterion. It remains
unproved here. The earlier criterion and its RH equivalence are in
[fixed-prime-first-riesz-sign.md](fixed-prime-first-riesz-sign.md).

## 4. Uniformly good lattice shape does not determine its scale

There is an additional, purely algebraic bound for these ideal lattices.
It makes the distinction between shape and size precise.

**Proposition 2.** Every nonzero integral ideal \(\mathfrak a\) of
\(\mathcal O_K\) has a generator \(a\) such that, writing
\(D=N\mathfrak a\), multiplication by \(D^{-1/3}a\) on
\(K\otimes_{\mathbb Q}\mathbb R=\mathbb R\times\mathbb C\) has singular
values

\[
          t,\quad t^{-1/2},\quad t^{-1/2},
          \qquad 1\le t<\alpha.
 \tag{15}
\]

Its determinant has absolute value one and its Euclidean condition number
is smaller than \(\alpha^{3/2}\), uniformly in the ideal.

**Proof.** The Minkowski class bound is

\[
  \frac{3!}{3^3}\frac4\pi\sqrt{23}
     =\frac{8\sqrt{23}}{9\pi}<2.
\]

Every ideal class thus has a norm-one representative, so the class number
of \(K\) is one. This is also Milne's Example 4.7. Take any generator
\(a_0\). The relation \(\alpha^{-1}=\alpha^2-1\) shows that \(\alpha\)
is an integral unit, and \(N\alpha=1\). Its two nonreal conjugates have
modulus \(\alpha^{-1/2}\).

Choose an integer \(k\) so that
\(1\le|\sigma_{\mathbb R}(a_0)|\alpha^kD^{-1/3}<\alpha\), and put
\(a=\alpha^ka_0\). This does not change the ideal. Let the middle
expression be \(t\). The identity
\(|\sigma_{\mathbb R}(a)|\,|\sigma_{\mathbb C}(a)|^2=D\) then forces
\(|\sigma_{\mathbb C}(a)|D^{-1/3}=t^{-1/2}\). Multiplication by a complex
number has two equal real singular values, both its modulus. This proves
(15) and all the assertions. No assertion that \(\alpha\) is a fundamental
unit is needed. ∎

Thus the prime-sensitive lattices in (1) have uniformly controlled shape
after their covolume scale is removed. That fact is unconditional but
leaves precisely the scalar \(D_n\) undetermined. Inserting the scale
\(D_n^{1/3}\) into a column-norm bound and then applying Hadamard would
only bound \(D_n\) by a constant times itself. A useful theta or cocycle
construction must supply an **independent absolute norm/denominator bound**
for its own specified map, at an error small enough to survive comparison
with its local divisibility term.

## Verification and scope

[global-determinant-prime-gap-check.py](global-determinant-prime-gap-check.py)
checks the polynomial data, the one ideal-generator determinant above,
the finite \(S_3\) character averages, and the square-bias coefficient by
exact symbolic arithmetic. It performs no prime sweep. The asymptotic
estimates are written consequences of unconditional Chebotarev, not
computer-verified analytic statements or Lean theorems.
