# Bounding global determinants without assuming the prime estimate

**1 December 2026. Research continuation from repository commit
`061c7804b3613b60936ba972bd4e8c2cd522fad2`.**

**Subsequent result:** [The coupled-theta continuation from `73968f7`](coupled-theta-row-map.md) constructs actual scalar rows, proves exact root-count maximal-minor valuations at ordinary CM primes, and assembles one growing global family with independent rank, size, and denominator bounds. It also validates the determinant-one restriction to the saturated nontrivial character lattice. The final weighted, matched estimate remains open. Statements below about the unconstructed row map describe the earlier stage.

There are unconditional global determinant bounds for the mixed cubic, and
an exact bound for the cost of transporting the same rows between metrics.
The growing theta determinant needed for the original prime comparison is
still not constructed. In particular, this continuation does **not** prove
the eventual prime inequality or RH for the cubic.

The useful advance is that the frame's archimedean distortion can be treated
by a complementary determinant identity. For an almost full family, its cost
depends on the number of missing ambient directions. It need not be charged
once for every retained row. This is a finite-dimensional geometric estimate;
it contains no prime-cancellation assumption.

## 1. Three different determinants, with their status fixed

Throughout, let \(K=\mathbf Q(\alpha)\), \(\alpha^3-\alpha-1=0\),
let \(L\) be its splitting field, and let \(F=\mathbf Q(\sqrt{-23})\).

| Object | Unconditional result here | What it does not yet establish |
|---|---|---|
| Integral normal-frame matrix \(U\) of \(L/F\) | \(\det U=1\), \(\det(U^*U)=1\), with uniform spectral bounds | Its determinant has no nonzero finite-prime valuations. |
| Squared volume \(\det(A^*H A)\) of a specified row family | Exact metric comparison, codimension bound, and an arithmetic lower bound when the coefficients and denominators are specified | The required mixed-cubic theta family and its norm/denominator estimates are not supplied by these formulas. |
| Ideal-inclusion determinant \(D_n\) encoding the degree-one primes | \(\log D_n=n^2/2+O_K(n^2e^{-c\sqrt{\log n}})\), unconditionally | The error does not decide \(\log D_n<n^2/2\). |

These are explicitly different objects. Bounds for the first must not be
presented as bounds for the missing theta determinant; defining the third
does not solve the original prime problem.

Full proofs are in [global-frame-determinants.md](global-frame-determinants.md),
[global-metric-transport.md](global-metric-transport.md), and
[global-determinant-prime-gap.md](global-determinant-prime-gap.md).

## 2. An exact global frame calculation

Write the three roots of the cubic as \(\alpha_i\), with \(\alpha_1=\alpha\)
real, and set \(n_i=1-\alpha_i^2=-\alpha_i^{-1}\). Direct symmetric
polynomial identities give

\[
 \operatorname{Tr}_{L/F}(n_i n_j)=\delta_{ij},\qquad
 \mathcal O_L=\bigoplus_{i=1}^3\mathcal O_F n_i.
 \tag{1}
\]

The integrality assertion has a short proof: for any integral \(x\in L\),
its coefficient in direction \(n_i\) is
\(\operatorname{Tr}_{L/F}(x n_i)\in\mathcal O_F\).
Thus this is the actual integral lattice, not just a vector-space basis.
Its three-place embedding matrix can be ordered as

\[
 U=\begin{pmatrix}n_1&n_2&n_3\\n_3&n_1&n_2\\n_2&n_3&n_1\end{pmatrix}.
\]

It satisfies

\[
 U^T U=I_3,\qquad \det U=1,\qquad
 H_0:=U^*U>0,\qquad \det H_0=1,\qquad
 \frac19 I_3<H_0<9I_3.
 \tag{2}
\]

The transpose identity is bilinear and is distinct from the positive
Hermitian Gram identity. A sharper spectral constant is available: if

\[
 c=1+3/\alpha,\qquad
 q=\frac{c+\sqrt{c^2-4}}2,
\]

then the eigenvalues of \(H_0\) are \(1,q^2,q^{-2}\), and
\(1<q<3\). Hence \(\kappa_0=2\log q<\log9\) works in
\(e^{-\kappa_0}I\le H_0\le e^{\kappa_0}I\).

The full degree-\(a\) symmetric power, the full tensor powers, and the
direct sum of all symmetric degrees through \(a\) retain determinant one.
For the symmetric and truncated spaces their spectral parameter is at most
\(a\kappa_0\), in the specified induced Hermitian norm. These are bounds
for arbitrarily large, fully specified spaces, not a finite numerical test.

## 3. The useful estimate: a nearly full family costs only its codimension

Let \(H>0\) act on \(\mathbf C^N\), and let
\(A\in M_{N\times k}(\mathbf C)\) have rank \(k\). Its columns denote
the chosen vectors. Put

\[
 \Delta_H(A)=\det(A^*H A),\qquad
 \Delta_0(A)=\det(A^*A).
\]

Both are squared volumes of the **same** vectors. If \(Q\) is an
orthonormal basis of their span and \(Q_\perp\) an orthonormal basis of
its complement, the Schur-complement formula gives

\[
 \boxed{\frac{\Delta_H(A)}{\Delta_0(A)}
   =\det(Q^*H Q)
   =\det H\,\det(Q_\perp^*H^{-1}Q_\perp).}
 \tag{3}
\]

Consequently, if \(\det H=1\) and
\(e^{-\kappa}I\le H\le e^\kappa I\), then

\[
 \boxed{\left|\log\frac{\Delta_H(A)}{\Delta_0(A)}\right|
       \le\min(k,N-k)\kappa.}
 \tag{4}
\]

Indeed the first determinant in (3) has dimension \(k\) and eigenvalues
in that interval; the complementary determinant has dimension \(N-k\)
and the same bounds. Taking the better bound proves (4). For a square
invertible \(A\), the ratio is exactly one.

For the cubic's full symmetric or truncated jet space through degree \(a\),
(4) gives the explicit bound

\[
 9^{-a\min(k,N-k)}\Delta_0(A)
 \le\Delta_H(A)
 \le9^{a\min(k,N-k)}\Delta_0(A).
 \tag{5}
\]

If \(b>2\) and \(k\ge(1-4b^{-2})N\), the error per ambient dimension
is at most \(4a\log9/b^2\). Under the additional scale hypothesis
\(a\le2xb\), this is at most

\[
                 \frac{8x\log9}{b}.
 \tag{6}
\]

For \(b=\exp(x^\varepsilon)\), with fixed \(\varepsilon>0\), this
tends to zero faster than any inverse power of \(x\). Thus the isolated
metric cost can be small enough at the desired scales **if the actual row
map has this metric transport and rank**. Neither identification has been
proved for the missing mixed-cubic theta construction.

The ambient dimension in this statement is essential. Having almost all
rows of a proper subspace \(W\) does not make them almost all directions
of the full jet space. For example, \(H=\operatorname{diag}(4,1/4)\)
has determinant one, but its restriction to \(W=\mathbf C e_1\) has
determinant four. Using all of \(W\) does not give zero distortion.
An application must identify the actual ambient metric and compute its
determinant, not replace its dimension by \(\dim W\).

Likewise, the induced symmetric-tensor norm has factorial weights in an
ordinary monomial basis. The comparison keeps that reference metric and
the arithmetic lattice fixed. The orthonormal basis used to prove (5)
is not permission to discard arithmetic denominators.

## 4. One determinant with both an arithmetic lower and a size upper bound

Here is a precise finite-dimensional bridge that does not assume prime
cancellation. The hypotheses on the row map are stated explicitly.

**Proposition.** Use the standard reference metric on \(\mathbf C^N\)
and its coordinate lattice \(\mathcal O_F^N\). Let
\(A\in M_{N\times k}(F)\) have rank \(k\). Let \(d\ge1\) be an
integer with \(dA\) integral. Suppose every maximal minor of \(dA\)
belongs to a specified nonzero integral ideal \(\mathfrak a\subseteq
\mathcal O_F\). Let \(H\) satisfy the hypotheses of (4), and put
\(\ell=\min(k,N-k)\). Then

\[
 \boxed{\log N\mathfrak a-2k\log d-\ell\kappa
 \ \le\ \log\Delta_H(A)
 \ \le\ \sum_{j=1}^k\log(A_j^*H A_j).}
 \tag{7}
\]

**Proof.** Cauchy--Binet over the imaginary quadratic field gives

\[
 d^{2k}\Delta_0(A)
   =\sum_{|I|=k}N_{F/\mathbf Q}(\det(dA)_I).
 \tag{8}
\]

Every summand is a nonnegative rational integer divisible by
\(N\mathfrak a\): a nonzero element \(z\in\mathfrak a\) gives
\((z)\subseteq\mathfrak a\), hence
\(N(z)=N\mathfrak a\,[\mathfrak a:(z)]\).
At least one summand is positive. Thus the left side of (8) is at least
\(N\mathfrak a\). Combine this with the lower half of (4).
Hadamard's inequality in the \(H\)-metric gives the upper half of (7).
This proves both bounds on the same determinant. \(\square\)

If the actual local calculation proves
\(\mathfrak a=\prod_{\mathfrak p}\mathfrak p^{e_{\mathfrak p}}\),
then (7) gives

\[
 \sum_{\mathfrak p}e_{\mathfrak p}\log N\mathfrak p
 \le 2k\log d+\ell\kappa
       +\sum_{j=1}^k\log(A_j^*H A_j).
 \tag{9}
\]

This proposition uses only integrality, a proven local divisibility
condition, positive geometry, and an explicitly specified denominator.
The remaining challenge is to produce \(A\), bound \(d\) and its
column norms independently, and show that the two sides have the desired
matching main terms. Substituting column norms which already contain the
unknown prime product would make (9) circular.

The standard coordinate hypothesis in (8) is deliberate. For a different
arithmetic reference Gram matrix, its determinant factors must be tracked;
(8) must not be applied unchanged to normalized symmetric monomials.

## 5. What a prime-sensitive determinant can already be bounded by

There is an explicit diagnostic ideal determinant with exactly the desired
prime weights. Set \(r(23)=0\) and define, for integer \(n\ge2\),

\[
 \mathfrak a_n=
 \prod_{\substack{p\le n\\p\ne23}}
 \prod_{\substack{\mathfrak p\mid p\\f(\mathfrak p/p)=1}}
       \mathfrak p^{n-p},\qquad
 D_n=[\mathcal O_K:\mathfrak a_n].
\]

Then \(D_n\) is the absolute determinant of a rank-three integral
inclusion matrix, and

\[
 \log D_n=\sum_{p\le n}(n-p)r(p)\log p
 =\frac{n^2}{2}+O_K\!\left(n^2e^{-c\sqrt{\log n}}\right).
 \tag{10}
\]

The estimate is an unconditional consequence of fixed-field effective
Chebotarev; see [Thorner--Zaman, (1.2) and Theorem 1.1](https://arxiv.org/pdf/1803.02823).
Any fixed exceptional-zero term is absorbed after increasing the threshold.
The constants and threshold are not made numerical here, and this clean
classical bound is not claimed to be the strongest available general error.

On the same determinant, exact removal of higher prime powers gives

\[
 \log D_n=\frac{n^2}{2}+E_{K,1}(n)-Q_2(n)-Q_{\ge3}(n)-B_{23}(n),
 \tag{11}
\]

where \(E_{K,1}(x)=\int_1^x\Psi_K(t)\,dt-x^2/2\),
\(Q_2(n)\sim\tfrac43n^{3/2}\), and the last two terms are
nonnegative with bounds \(O(n^{4/3})\) and \(O(n\log n)\).
The companion note defines every term, proves (11), and includes the exact
ramified correction at 23.

The available bound for \(E_{K,1}\) is larger than \(n^{3/2}\).
Consequently the sharp missing inequality remains

\[
 E_{K,1}(n)<Q_2(n)+Q_{\ge3}(n)+B_{23}(n)
 \quad\text{eventually}.
 \tag{12}
\]

This is exactly the requested prime sign for this diagnostic determinant.
We have not replaced the unresolved estimate with an easier equivalent one.

There is a further useful check against circularity: every nonzero integral
ideal in this cubic has a generator whose multiplication map, divided by
\(N(\mathfrak a)^{1/3}\), has condition number below
\(\alpha^{3/2}\). Thus its shape can be bounded uniformly without
controlling its scale. The proof uses the Minkowski class bound and the
explicit unit \(\alpha\), and is given in the companion note.

## 6. Where this leaves the original construction

The existing [theta-orientation analysis](theta-orientation.md) identifies
the nonseparable global map as missing. The source comparison in
[Jaswal, §2.2](https://hexagonmath.org/pdf/2611.01307v1#page=6) requires
the same lifted row family, its global denominator index, and a common main
term in the two volume estimates. [Axiom, §6.4](https://hexagonmath.org/pdf/2611.01389v1#page=68)
explains why the ordinary mixed-signature construction lacks that match.

This continuation supplies exact frame volumes, explicit uniform spectral
bounds, the complementary-volume estimate (3)--(6), and the arithmetic
comparison (7)--(9). They establish an independently proved part of the
global size analysis. The required theta rows, their reference determinant
or absolute norm bound, their controlled denominators, and their
Frobenius-weighted divisibility still have to be constructed together.
No assertion that Eisenstein--Kronecker integrality alone supplies those
missing archimedean estimates is made.

### Verification

The three companion notes contain proofs. The exact check scripts listed
in [VERIFY.md](../VERIFY.md) verify the field identities, determinant
normalizations, complementary-minor examples, and the prime-square
coefficient. They perform no prime sweep. These analytic and geometric
arguments are written mathematics; no new Lean formalization is claimed.
