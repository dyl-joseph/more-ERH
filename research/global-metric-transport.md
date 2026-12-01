# Determinant transport for an almost full family of rows

**Status (1 December 2026).** The results below are elementary, unconditional
linear algebra and arithmetic. They bound the effect of changing the positive
Hermitian metric on the **same** family of vectors. No prime cancellation, zero
estimate, equidistribution, or RH is assumed. In particular, a determinant-one
change of metric has an error proportional to the *codimension* of an almost
full family, rather than to the dimension of the entire ambient space.

This supplies a useful possible estimate for the mixed-cubic construction. It
does not construct its missing theta row map, prove the local divisibility of
that map, or bound its global denominators. The distinction matters: the
comparison in [Jaswal, §2.2](https://hexagonmath.org/pdf/2611.01307v1#page=6)
concerns the same lifted rows with their particular arithmetic normalization.
The theta and Frobenius constructions in this archive have not yet supplied
such rows for the mixed cubic.

See [the integrated determinant bounds](global-determinant-bounds.md) for the
field-specific normal basis and the remaining arithmetic construction.

## 1. The determinant being compared

Let \(H\) be a positive definite Hermitian \(N\)-by-\(N\) matrix, and let
\(A\in M_{N\times k}(\mathbb C)\) have rank \(k\), with \(1\le k\le N\).
The columns of \(A\) are the chosen vectors; transpose a row presentation once
if necessary. Define the **squared** volumes

\[
 D_H(A)=\det(A^*HA),\qquad D_0(A)=\det(A^*A).
\]

Both numbers are positive. The factor of two between a volume and its square
is thus fixed throughout this note. There is no change of vectors, subspace,
arithmetic lattice, or denominators in passing from \(D_0\) to \(D_H\).

Put

\[
 Q=A(A^*A)^{-1/2}.
\]

Then \(Q^*Q=I_k\). Choose an orthonormal basis \(Q_\perp\) of the
orthogonal complement of \(\operatorname{im}A\), so that
\(U=(Q,Q_\perp)\) is unitary. When \(k=N\), complementary matrices have
size zero and their determinant is defined to be one.

### Theorem 1: the complementary determinant identity

For the objects just defined,

\[
 \boxed{\frac{D_H(A)}{D_0(A)}
   =\det(Q^*HQ)
   =\det(H)\det(Q_\perp^*H^{-1}Q_\perp).}
 \tag{1}
\]

**Proof.** Write \(A=Q(A^*A)^{1/2}\) and take determinants to obtain the
first equality. To prove the second, express \(H\) in the unitary basis \(U\):

\[
 U^*HU=\begin{pmatrix}X&Y\\Y^*&Z\end{pmatrix},
 \qquad X=Q^*HQ.
\]

Since \(H>0\), both \(X\) and the Schur complement
\(S=Z-Y^*X^{-1}Y\) are positive definite. Block elimination gives
\(\det H=\det X\det S\). The lower right block of the inverse is
\(S^{-1}\), which is also \(Q_\perp^*H^{-1}Q_\perp\).
Thus \(\det X=\det H\det(Q_\perp^*H^{-1}Q_\perp)\), as required.
For \(k=N\), the same conclusion follows immediately from
\(\det(Q^*HQ)=\det H\). ∎

The identity is independent of the choice of either orthonormal basis. For
\(k=N\), it says something stronger than an estimate: a determinant-one
change of metric preserves the squared volume exactly, for every invertible
\(A\).

## 2. A bound by the smaller dimension

### Theorem 2: determinant-one metric transport

Suppose additionally that

\[
 \det H=1,\qquad e^{-\kappa}I_N\le H\le e^\kappa I_N
 \quad(\kappa\ge0).
\]

Then

\[
 \boxed{\left|\log\frac{D_H(A)}{D_0(A)}\right|
       \le \min(k,N-k)\,\kappa.}
 \tag{2}
\]

**Proof.** Compressing the inequalities for \(H\) to the columns of \(Q\)
gives \(e^{-\kappa}I_k\le Q^*HQ\le e^\kappa I_k\). The logarithm of
its determinant therefore lies between \(-k\kappa\) and \(k\kappa\).
The inverse \(H^{-1}\) satisfies the same two inequalities. Applying them
to \(Q_\perp\), and using (1) and \(\det H=1\), gives the bounds
\(-(N-k)\kappa\) and \((N-k)\kappa\) for the same logarithm. Combining
the two pairs proves (2). ∎

More precisely, if \(0<\lambda_1\le\cdots\le\lambda_N\) are the
eigenvalues of \(H\), the variational principle for exterior powers gives

\[
 \prod_{i=1}^k\lambda_i
 \ \le\ \frac{D_H(A)}{D_0(A)}
 \ \le\ \prod_{i=N-k+1}^N\lambda_i.
 \tag{3}
\]

For completeness, \(\bigwedge^k Q\) is a unit vector in the exterior
power, and its quadratic form under \(\bigwedge^k H\) is
\(\det(Q^*HQ)\). The eigenvalues of \(\bigwedge^k H\) are exactly the
products of \(k\) distinct eigenvalues of \(H\). This proves (3) without
any additional hypothesis. The bounds are attained by the corresponding
eigenvector subspaces, so the codimension dependence in (2) cannot generally
be improved using only the stated information.

### Almost full families

If \(k\ge(1-\varepsilon)N\), with \(0\le\varepsilon<1\), (2) implies

\[
 \frac1N\left|\log\frac{D_H(A)}{D_0(A)}\right|
 \le\varepsilon\kappa,
 \qquad
 \frac1k\left|\log\frac{D_H(A)}{D_0(A)}\right|
 \le\frac{\varepsilon}{1-\varepsilon}\kappa.
 \tag{4}
\]

The normalizations by \(N\) and by \(k\) are different and are both
displayed deliberately. In particular, for the family-size shape occurring
in Jaswal's comparison, \(k\ge(1-4b^{-2})N\), \(b>2\), the bounds are

\[
 \frac1N\left|\log\frac{D_H(A)}{D_0(A)}\right|
 \le 4b^{-2}\kappa,
 \qquad
 \frac1k\left|\log\frac{D_H(A)}{D_0(A)}\right|
 \le \frac{4b^{-2}}{1-4b^{-2}}\kappa.
 \tag{5}
\]

Equation (5) is an implication about any actual family satisfying these
hypotheses. It does not assert that the mixed-cubic theta construction has
already produced that family or its dimension estimate.

**The ambient dimension is essential.** Here \(N\) is the dimension of the
*entire space on which the metric has determinant one*. A statement such as
\(k\ge(1-4b^{-2})\dim W\) for a proper theta subspace
\(W\subsetneq\mathbb C^N\) does not give (5) with \(N=\dim W\): the
restricted metric on \(W\) may have determinant different from one.
For example, take

\[
 H=\operatorname{diag}(4,1/4),\qquad W=\mathbb C e_1,
 \qquad A=e_1.
\]

The full metric has determinant one, but \(k=\dim W=1\) and
\(D_H(A)/D_0(A)=4\), not one. The valid application uses the full ambient
dimension \(N=2\), or first computes the determinant of the restricted
metric. Identifying which ambient space the theta-family dimension estimate
actually fills is therefore a separate proof obligation.

For a metric without determinant one, write
\(c=(\det H)^{1/N}\) and \(\widetilde H=c^{-1}H\). Then

\[
 \log\frac{D_H(A)}{D_0(A)}
 =\frac{k}{N}\log\det H
   +\log\frac{D_{\widetilde H}(A)}{D_0(A)}.
\]

Thus the known determinant contributes an explicit main term, while (2)
controls the remaining term using the spectrum of \(\widetilde H\).

## 3. Tensor powers and jet spaces

Let \(H_0>0\) act on \(V=\mathbb C^d\), with

\[
 \det H_0=1,\qquad e^{-\kappa_0}I\le H_0\le e^{\kappa_0}I.
\]

All the constructions in this section use the reference inner products
induced from the standard Hermitian inner product on \(V\).

### Tensor powers

For \(r\ge1\), set \(H_r=H_0^{\otimes r}\) on \(V^{\otimes r}\),
whose dimension is \(N=d^r\). Its eigenvalues are products of \(r\)
eigenvalues of \(H_0\), and

\[
 \det H_r=(\det H_0)^{r d^{r-1}}=1,
 \qquad e^{-r\kappa_0}I\le H_r\le e^{r\kappa_0}I.
\]

Consequently (2)--(5) apply with \(\kappa=r\kappa_0\). An orthogonal
direct sum of any number of copies of \(H_r\) still has determinant one
and the same spectral bounds; the ambient dimension changes, but
\(\kappa\) does not.

### Homogeneous symmetric powers

On \(\operatorname{Sym}^a V\), use the inner product inherited from
\(V^{\otimes a}\) on the invariant tensors. If
\(\operatorname{Sym}=(a!)^{-1}\sum_{\pi\in S_a}\pi\), its reference
orthonormal basis is

\[
 u_\nu=\sqrt{\frac{a!}{\nu_1!\cdots\nu_d!}}\,
 \operatorname{Sym}(e_1^{\otimes\nu_1}\otimes\cdots
                    \otimes e_d^{\otimes\nu_d}),
 \quad |\nu|=a.
\]

Here \(H_a=\operatorname{Sym}^a H_0\) denotes the restriction of
\(H_0^{\otimes a}\). Its dimension is
\(N_a=\binom{a+d-1}{d-1}\), and its eigenvalues are
\(\lambda_1^{\nu_1}\cdots\lambda_d^{\nu_d}\), \(|\nu|=a\).
Permutation symmetry of the multiindices shows that every \(\lambda_i\)
occurs to the same total exponent, namely

\[
 \frac{aN_a}{d}=\binom{a+d-1}{d}.
\]

It follows that

\[
 \det H_a=(\det H_0)^{\binom{a+d-1}{d}}=1,
 \qquad e^{-a\kappa_0}I\le H_a\le e^{a\kappa_0}I.
 \tag{6}
\]

For \(a=0\), the space is one dimensional and its metric is one. For
the cubic coefficient space, \(d=3\), so
\(N_a=(a+1)(a+2)/2\).

### Truncated polynomial or jet spaces

Give \(\bigoplus_{j=0}^a\operatorname{Sym}^j V\) the orthogonal direct
sum of the preceding inner products. Its dimension is
\(N_{\le a}=\binom{a+d}{d}\). The induced metric
\(H_{\le a}=\bigoplus_{j=0}^a\operatorname{Sym}^jH_0\) satisfies

\[
 \det H_{\le a}
  =(\det H_0)^{\binom{a+d}{d+1}}=1,
 \qquad
 e^{-a\kappa_0}I\le H_{\le a}\le e^{a\kappa_0}I.
 \tag{7}
\]

Thus the logarithmic transport cost per member of an almost full family is
at most \(\varepsilon a\kappa_0/(1-\varepsilon)\). The same conclusion
holds for dual symmetric powers, since the eigenvalues are inverted and
the determinant remains one.

**Arithmetic normalization.** The square roots used to describe an
orthonormal basis are not claimed to preserve an integral monomial lattice.
Equations (6) and (7) are statements about Hermitian operators. A change of
coordinates applied to both Gram determinants leaves their ratio unchanged.
If ordinary monomials are the arithmetic basis, retain their reference
Hermitian Gram matrix, including factorial factors; do not replace that
lattice with the orthonormal one. Arithmetic denominator bounds must be
proved in the actual arithmetic basis. The next section uses an explicitly
specified standard coordinate lattice instead.

There is also no automatic assertion for an arbitrary smaller subspace of a
jet space. A restriction need not have determinant one. Either identify the
whole ambient space used above, or compute the determinant and spectrum on
the actual ambient space before applying (2).

### A concrete scale comparison

Suppose an actual construction identifies its metric with one of the jet
metrics just described, with degree \(a\le2xb\), and produces
\(k\ge(1-4b^{-2})N\). Then (5)--(7) give

\[
 \frac1N\left|\log\frac{D_H(A)}{D_0(A)}\right|
 \le \frac{4a\kappa_0}{b^2}
 \le \frac{8\kappa_0 x}{b}.
 \tag{7a}
\]

If a separately justified tensor or repeated transport multiplies the
spectral parameter by \(m\le2\sqrt{x}\), the corresponding bound is
\(16\kappa_0 x^{3/2}/b\). For \(b=\exp(x^\epsilon)\), with a fixed
\(\epsilon>0\), both quantities tend to zero faster than every negative
power of \(x\): take logarithms and use
\(x^\epsilon/\log x\to\infty\). This comparison contains no assumption
about primes. Its hypotheses include the still-needed identification of the
actual row metric and the almost full rank family; an abstract resemblance
to a jet space is insufficient.

## 4. Arithmetic lower bounds over the imaginary quadratic field

Set \(F=\mathbb Q(\sqrt{-23})\), with its fixed complex embedding and ring
of integers \(\mathcal O_F\). In the following proposition the reference
space is explicitly \(\mathbb C^N\) with standard metric, and the
coordinate lattice is explicitly \(\mathcal O_F^N\).

### Proposition 3: an integral squared Gram determinant

If \(A\in M_{N\times k}(\mathcal O_F)\) has rank \(k\), then

\[
 D_0(A)=\sum_{\substack{I\subseteq\{1,\ldots,N\}\\|I|=k}}
       N_{F/\mathbb Q}(\det A_I)
       \in\mathbb Z_{>0},
 \tag{8}
\]

and hence

\[
 1\le D_0(A)\le\prod_{j=1}^k\|A_j\|^2.
 \tag{9}
\]

Here \(A_I\) is the square minor on rows \(I\), and \(A_j\) is column
\(j\).

**Proof.** Cauchy--Binet gives
\(\det(A^*A)=\sum_I\overline{\det A_I}\det A_I\). Each minor is an
algebraic integer in the imaginary quadratic field, so its product with
its complex conjugate is a nonnegative rational integer, and is strictly
positive if the minor is nonzero. At least one minor is nonzero because
\(A\) has rank \(k\). This proves (8) and the lower bound in (9).
The upper bound is the Gram version of Hadamard's inequality: successive
orthogonal projections cannot increase the lengths of the columns, whose
squared orthogonalized lengths multiply to \(\det(A^*A)\). ∎

For a positive integer \(q\), if
\(A\in q^{-1}M_{N\times k}(\mathcal O_F)\), applying (9) to \(qA\)
gives

\[
 q^{-2k}\le D_0(A)\le\prod_{j=1}^k\|A_j\|^2.
 \tag{10}
\]

If additionally every entry of \(A\) has absolute value at most \(M\),
the upper bound is \((NM^2)^k\). This is a genuine, but potentially
coarse, unconditional size bound. It does not estimate \(q\) or \(M\)
for a row family that has not yet been constructed.

Combining (10) with Theorem 2 yields, for the *same matrix* \(A\),

\[
 \boxed{
 -2k\log q-\min(k,N-k)\kappa
 \le \log D_H(A)
 \le \sum_{j=1}^k\log\|A_j\|^2
       +\min(k,N-k)\kappa.}
 \tag{11}
\]

When \(k=N\), the metric correction in (11) vanishes exactly. When
\(k<N\), \(D_H(A)\) need not be an integer: integrality in (8) belongs
to the stated standard arithmetic metric, and (11) transfers its bound
without pretending that the other Gram entries are integral.

## 5. Why this differs from a Hadamard defect

For vectors with Gram matrix \(G\), the Hadamard defect is

\[
 \Delta(G)=\sum_j\log G_{jj}-\log\det G\ge0.
\]

It compares the actual determinant with the product of the individual
lengths. Theorems 1 and 2 instead compare **two actual determinants of the
same vector family**. One can therefore have a large Hadamard defect and
zero metric-transport error for a full family at the same time.

For example, suppose \(H_0\) is a three-dimensional metric with
\(\det H_0=1\) and every diagonal entry equal to \(d_0>1\). The full
coordinate family has squared volume one in both metrics \(I\) and
\(H_0\), but its Hadamard bound in the latter is \(d_0^3\). For
\(H_0^{\otimes r}\), the full squared volume is still one, while the
Hadamard bound is \(d_0^{r3^r}\). Thus

\[
 \Delta(H_0^{\otimes r})=r3^r\log d_0,
 \qquad
 \log\frac{D_{H_0^{\otimes r}}(I)}{D_0(I)}=0.
\]

Discarding the determinant and bounding every column separately loses the
cancellation that is an exact finite-dimensional identity here. Recovering
that identity does **not** require cancellation over primes.

## 6. Exact remaining proof obligations

These estimates can remove an isolated metric-transport loss if an actual
mixed-cubic construction supplies all of the following compatible objects:

1. A specific growing row or column family \(A_x\), with a stated
   arithmetic lattice and rank, together with the exact reference metric
   and the metric whose global size is needed.
2. An identification of their ratio with the determinant of a compression
   of the same operator \(H_x\), and independent control of
   \(\det H_x\) and \(\kappa_x\). Tensor and symmetric-power formulas
   apply only when this identification is actually proved.
3. Enough independent rows that the codimension loss in (2), with the
   appropriate normalization, fits the desired error budget.
4. Independent bounds for the arithmetic denominators and for the
   reference determinant or its norms, together with the local
   Frobenius-dependent divisibility for **that same family**.

None of these conditions is a theorem merely because the coefficient
space has an integral Frobenius permutation or a determinant-one metric.
Conversely, the metric-transport estimate itself has now been separated
from prime cancellation: its proof is (1), spectral bounds, and, where
used, Cauchy--Binet. It introduces no analytic hypothesis about primes.

## 7. Exact verification of conventions

Run `python research/global-metric-transport-check.py` from the repository
root. This uses SymPy to verify the complementary determinant identity on
a non-coordinate subspace with a nonorthogonal basis, where the two squared
volumes are 14 and 3. It also verifies the explicit \(\mathcal O_F\) Gram
determinant 84, its denominator scaling by \(5^{-4}\), and the proper
subspace example above. These are exact checks of the volume and arithmetic
normalizations, not a prime survey or a substitute for the proofs.
