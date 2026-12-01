# Global frame determinants without prime cancellation

**Status (1 December 2026).** This note proves exact global volume formulas and
uniform operator bounds for the cubic's integral normal frame and all its full
symmetric and tensor powers. These estimates use no prime-distribution theorem,
RH, or one-sided prime estimate. They also show exactly why these particular
determinants do not yet provide the prime-divisibility budget needed by the
theta argument: their finite valuations are all zero.

The preceding [theta-orientation note](theta-orientation.md) establishes local
trace frames and explains the obstruction to a globally embedding-diagonal
Hermitian frame with CM coefficients. The determinant comparison required for
the analytic application is stated in
[general-fields.tex, “The exact estimate still required”](../appendices/erh-large-fields-progress/manuscript-additions/sections/general-fields.tex).
Neither source constructs the growing nonseparable theta determinant for the
mixed cubic. The determinant constructed here is specified explicitly, so that
an estimate for a fixed frame cannot be confused with that missing map.

## 1. An integral normal basis, proved directly

Let

\[
 f(X)=X^3-X-1,\qquad K=\mathbf Q(\alpha),\qquad
 F=\mathbf Q(\delta),\quad \delta^2=-23,
\]

where \(\alpha\) is the real root, and let \(L\) be the splitting field. Write
the roots as \(\alpha_1=\alpha,\alpha_2=\beta,\alpha_3=\overline\beta\).
The rational-root test makes \(f\) irreducible, and its discriminant is
\(-23\). Thus \(\operatorname{Gal}(L/\mathbf Q)=S_3\), its alternating
subgroup fixes \(F\), and \([L:F]=3\). Choose the generator \(\tau\) with
\(\tau(\alpha_i)=\alpha_{i+1}\), indices taken modulo three. Put

\[
 n_i=1-\alpha_i^2=-\alpha_i^{-1}.
 \tag{1}
\]

These are algebraic integers, and they are the roots of
\(Y^3-Y^2+1\). Consequently

\[
 \sum_i n_i=1,\qquad \sum_{i<j}n_i n_j=0,
 \qquad \prod_i n_i=-1,\qquad \sum_i n_i^2=1.
 \tag{2}
\]

**Proposition 1.** The basis \((n_1,n_2,n_3)\) is integral and self-dual for
the relative **bilinear** trace pairing:

\[
 \operatorname{Tr}_{L/F}(n_i n_j)=\delta_{ij},\qquad
 \mathcal O_L=\bigoplus_{i=1}^3\mathcal O_F n_i.
 \tag{3}
\]

**Proof.** If \(i=j\), the trace is the last sum in (2). If \(i\ne j\),
the three cyclic conjugates of \(n_i n_j\) are the three pair products in
(2), so their sum is zero. Thus the three elements are linearly independent
over \(F\), hence a basis. For \(x\in\mathcal O_L\), its coordinates in
this basis are
\(a_i=\operatorname{Tr}_{L/F}(x n_i)\). Each coordinate is an algebraic
integer in \(F\), hence belongs to \(\mathcal O_F\). The reverse lattice
inclusion follows from integrality of the \(n_i\). This also proves that
the relative trace-dual lattice is \(\mathcal O_L\) itself. \(\square\)

In particular the relative different is trivial. No identification of \(L\)
as a Hilbert class field, and no class-number computation, was needed for
this conclusion. Since
\(\mathcal O_F=\mathbf Z[(1+\delta)/2]\) has different \(\delta\mathcal O_F\),
the absolute trace-dual lattice is

\[
 \mathcal O_L^{\vee,\operatorname{Tr}_{L/\mathbf Q}}
     =\delta^{-1}\mathcal O_L.
 \tag{4}
\]

For completeness, the quadratic trace Gram matrix in the basis
\(1,\omega=(1+\delta)/2\) is
\(\left(\begin{smallmatrix}2&1\\1&-11\end{smallmatrix}\right)\), of determinant
\(-23\). Combining it with (3) gives the absolute discriminant
\(D_L=(-23)^3\), and also proves (4) directly by dual coordinates.

## 2. Exact determinant and controlled anisotropy at infinity

Use the three embeddings of \(L\) that restrict to the selected complex
embedding of \(F\). Order them as \(1,\tau^{-1},\tau\), and let

\[
 U=\begin{pmatrix}
 n_1&n_2&n_3\\
 n_3&n_1&n_2\\
 n_2&n_3&n_1
 \end{pmatrix}.
 \tag{5}
\]

This is the matrix taking normal-basis coordinates to these three complex
embeddings. Equations (2) and (3) give

\[
 U^T U=I_3,\qquad \det U=1.
 \tag{6}
\]

For the determinant, the circulant formula gives
\(\det U=\sum_i n_i^3-3n_1n_2n_3=-2+3=1\).
Here \(U^T U\) is bilinear; it must not be mistaken for a positive Hermitian
Gram matrix. The actual positive Hermitian Gram matrix is

\[
 H=U^*U,\qquad \det H=1.
 \tag{7}
\]

There is a useful exact bound stronger than entrywise estimates. Set

\[
 c=1+\frac3\alpha=3\alpha^2-2,\qquad
 q=\frac{c+\sqrt{c^2-4}}2>1.
 \tag{8}
\]

The root \(\alpha\) lies in \((1,2)\), so \(c>2\). Since \(n_1\) is real
and \(\overline{n_2}=n_3\), the particular matrix (5) is Hermitian. Its
row sums are one. The other two eigenvalues have product one by (6) and
sum
\(\operatorname{tr}U-1=-3/\alpha-1=-c\). Thus

\[
 \operatorname{spec}(U)=\{1,-q,-q^{-1}\},\qquad
 \operatorname{spec}(H)=\{1,q^2,q^{-2}\}.
 \tag{9}
\]

In the ordinary Euclidean norm on \(\mathbf C^3\), this proves

\[
 q^{-1}\|z\|_2\le\|Uz\|_2\le q\|z\|_2,
 \qquad \|U\|_{\mathrm{op}}=\|U^{-1}\|_{\mathrm{op}}=q.
 \tag{10}
\]

The equalities in (6)–(10) are algebraic and finite dimensional. In particular,
they make no assumptions about cancellation between Frobenius classes.
For a simple rational bound, \(f(13/10)<0\) and \(f\) is increasing on
\([1,\infty)\), so \(\alpha>13/10\). Hence
\(c<43/13<10/3=3+1/3\), which in (8) implies \(1<q<3\). In particular,

\[
 \frac19 I_3 < H < 9 I_3,\qquad
 \kappa:=\log\|H\|_{\mathrm{op}}=2\log q<\log9.
 \tag{10a}
\]

The strict matrix inequalities mean positive-definite differences. For the
effect of this anisotropy on maps and proper subspaces, see
[global-metric-transport.md](global-metric-transport.md).
The metric in (7) need not be the embedding-diagonal theta metric required
in the preceding note; a positive coordinate metric with controlled volume
does not supply that compatibility.

### The same bound at every complex embedding

The constants above control every conjugate of the frame, not only the
selected embedding. Number the three roots by \(\mathbf Z/3\mathbf Z\),
so that \(U_{i,k}=n_{k-i}\). Every permutation of these labels is uniquely
of the form \(t\mapsto\epsilon t+b\), with \(\epsilon=1\) or \(-1\).
For any \(\sigma\in\operatorname{Gal}(L/\mathbf Q)=S_3\), therefore,

\[
 \sigma(U)_{i,k}=n_{\epsilon(k-i)+b}
               =U_{\epsilon i,\,\epsilon k+b}.
 \tag{10b}
\]

Thus \(\sigma(U)\) is obtained from \(U\) by a row permutation and a
column permutation. Both are unitary, so its singular values are again
\(q,1,q^{-1}\), and its positive Gram matrix
\((\sigma U)^*\sigma U\) has the same bounds (10a). All full symmetric
and tensor powers inherit the same uniform bounds at every embedding.
This is a statement about forming the Hermitian Gram matrix separately at
each embedding. One must not replace \((\sigma U)^*\sigma U\) with
\(\sigma(H)\): the chosen complex conjugation need not commute with
\(\sigma\) in \(S_3\).

### Covolumes with the measure specified

Give each \(\mathbf C\) the ordinary area measure \(dx\,dy\), and give
products the product measure. The covolume of \(\mathcal O_F\subset\mathbf C\)
is \(\sqrt{23}/2\). A complex-linear map has real determinant equal to the
squared modulus of its complex determinant. Therefore (3), (5) and (6) give

\[
 \operatorname{covol}(\mathcal O_L\subset\mathbf C^3)
       =\left(\frac{\sqrt{23}}2\right)^3
       =\frac{23^{3/2}}8,
 \qquad
 \operatorname{covol}(\delta^{-1}\mathcal O_L)
       =\frac1{8\,23^{3/2}}.
 \tag{11}
\]

Hence the paired coordinate lattice

\[
 \Xi=\mathcal O_F^3\times\delta^{-1}\mathcal O_F^3
       \subset\mathbf C^6
\]

has covolume \(2^{-6}=1/64\), as does its image under \(U\oplus U\).
This measure convention matters: the trace-dual lattice in (4) is defined
by a bilinear trace pairing, not by the ordinary Euclidean dot product.
These statements alone assert no polarization or theta-section construction.

## 3. Growing full symmetric and tensor powers remain bounded exactly

Let \(d_m=\binom{m+2}{2}\). Equip \(\operatorname{Sym}^m\mathbf C^3\) with
the Hermitian norm induced from the tensor product. In an orthonormal
symmetric-tensor basis, put \(U_m=\operatorname{Sym}^m U\). Then

\[
 \det U_m=(\det U)^{\binom{m+2}{3}}=1,
 \qquad \det(U_m^*U_m)=1,
 \tag{12}
\]

and

\[
 q^{-m}\|z\|\le\|U_mz\|\le q^m\|z\|,
 \qquad
 \|U_m\|_{\mathrm{op}}=\|U_m^{-1}\|_{\mathrm{op}}=q^m.
 \tag{13}
\]

To prove the determinant formula, use the eigenvalues
\(\lambda_1^{a_1}\lambda_2^{a_2}\lambda_3^{a_3}\) with
\(a_1+a_2+a_3=m\). The total exponent of each \(\lambda_i\) is
\(m d_m/3=\binom{m+2}{3}\). Formula (13) follows from (9); its extremes are
attained on the pure powers of the extreme eigenvectors. For \(m=0\), all
formulas have their usual value one. The determinant formula is unchanged
if an ordinary monomial basis is used. The norm assertion specifically uses
the induced Hermitian norm, since ordinary monomials are not all unit vectors
under that norm.

For an \(m\)-fold tensor power, \(m\ge1\), the corresponding formulas are

\[
 \det(U^{\otimes m})=(\det U)^{m3^{m-1}}=1,
 \quad \|U^{\otimes m}\|_{\mathrm{op}}=q^m,
 \quad \|(U^{\otimes m})^{-1}\|_{\mathrm{op}}=q^m.
 \tag{14}
\]

Thus full symmetric or tensor powers give an explicitly controlled growing
family of frame matrices. They do not introduce prime-dependent determinant
growth. Subspaces, projections, row selections, derivatives, or new theta maps
require their own estimates; (12) does not state a determinant formula for an
arbitrary compression.

## 4. Local Frobenius: the full matrix remembers what its determinant loses

Let \(\mathfrak p\) be a prime of \(F\), and write
\(Q=N\mathfrak p\). The extension \(L/F\) is unramified, as follows already
from (3). Let its arithmetic Frobenius at \(\mathfrak p\) be \(\tau^j\).
Define \(R e_k=e_{k+1}\), with subscripts modulo three. Then for every
integer \(r\ge0\), the integral identity

\[
 \big(\operatorname{Tr}_{L/F}
        (n_i\tau^{jr}(n_k))\big)_{i,k}=R^{jr}
 \tag{15}
\]

follows immediately from (3). Reducing modulo \(\mathfrak p\), Frobenius
congruences identify (15) with

\[
 \big(\operatorname{Tr}_{(\mathcal O_L/\mathfrak p\mathcal O_L)/
                    (\mathcal O_F/\mathfrak p)}
        (\overline n_i\,\overline n_k^{\,Q^r})\big)_{i,k}=R^{jr}.
 \tag{16}
\]

In contrast with the local trace, the determinant is constant:

\[
 \operatorname{tr}(R^j)=
 \begin{cases}3&j=0,\\0&j=1,2,\end{cases}
 \qquad \det(R^j)=1\quad(j=0,1,2).
 \tag{17}
\]

The same determinant-one conclusion holds for every full symmetric or tensor
power. At a rational prime split in \(F\), the two cases in (17) distinguish
complete cubic splitting from an irreducible cubic. At a rational prime inert
in \(F\), the relative Frobenius uses \(Q=p^2\); it is the square of a
rational transposition, hence is the identity. The rational cubic has one
fixed point in that case. One must retain this change of base and the
semilinear action to recover the rational-prime data.

More generally, the determinant of the full rational three-place permutation
records only the sign character of \(S_3\). It cannot distinguish the identity
from a three-cycle. This is a statement about taking a scalar determinant of
these matrices; it does not say that the full Frobenius matrices lose the data,
or that a more elaborate determinant construction is impossible.

## 5. What a new arithmetic map would have to add

There is a general determinant bound over \(F\) that is independent of prime
cancellation. Suppose \(A\in M_d(\mathcal O_F)\) and \(\det A\ne0\). Then

\[
 [\mathcal O_F^d:A\mathcal O_F^d]
   =|N_{F/\mathbf Q}(\det A)|=|\det A|^2.
 \tag{18}
\]

The first equality follows by local Smith normal form, or by comparing real
covolumes; the second uses the two conjugate embeddings of the imaginary
quadratic field. In particular,

\[
 0\le\log[\mathcal O_F^d:A\mathcal O_F^d]
      \le 2\sum_{i=1}^d\log\|\operatorname{row}_i A\|_2.
 \tag{19}
\]

The right inequality is Hadamard's inequality. If every entry has modulus at
most \(M\), it gives the explicit bound

\[
 \log[\mathcal O_F^d:A\mathcal O_F^d]
       \le d\log d+2d\log M.
 \tag{20}
\]

More invariantly, if a complex chart \(T\) realizes the coefficient lattice
and \(B=TAT^{-1}\), then
\(\log[\mathcal O_F^d:A\mathcal O_F^d]
\le2d\log\|B\|_{\mathrm{op}}\). The determinant is unchanged by the chart.
For matrices with rational denominator \(D\), apply these statements to
\(DA\); the logarithmic determinant acquires the explicit term
\(2d\log D\).

The exact finite-prime accounting for an integral \(A\) is

\[
 \log[\mathcal O_F^d:A\mathcal O_F^d]
   =\sum_{\mathfrak p}v_{\mathfrak p}(\det A)\log N\mathfrak p.
 \tag{21}
\]

For the frames above and their full powers, the determinant is the algebraic
number one, so every term in such a valuation sum is zero. They therefore
give neither a positive Frobenius-weighted lower budget nor the matched
main term needed in the prime-remainder comparison. The abstract lattice
also cannot bound an unspecified map: multiplication by an arbitrary positive
integer \(M\) is an integral endomorphism with index \(M^{2d}\).

The next usable object must consequently be a specified nonzero integral or
denominator-controlled row map, together with row or operator bounds such as
(19)–(20), and an independent local proof of its nontrivial valuations in
(21). The normal frame fixes its arithmetic coordinates and contributes the
explicit constants (10) and (13). It does not supply the missing theta map,
its row estimates, or its prime-divisibility main term.

## Verification and exact scope

Run `python -B research/global-frame-check.py` from the repository root.
The script uses exact rational polynomial reduction in the splitting algebra
to check the normal-basis identities, the bilinear and Hermitian matrix
identities, both characteristic polynomials, the absolute discriminant, and
the three relative Frobenius trace matrices. It performs no prime search and
assumes no analytic conjecture. The general lattice and symmetric-power
arguments are proved above; they have not been formalized in Lean here.

