# Coupled theta sections on the cubic Weil restriction

**1 December 2026.** This continuation constructs actual sections of one
ample line bundle, rather than only comparing coefficient metrics. It gives
exact formal rows, a saturated growing jet injection, integral coefficients,
and absolute norm bounds. The first nonzero jet family has a unit maximal
minor, so it does not itself force the desired prime divisibility. A
Frobenius commutator is needed to create the local rank defect.
The explicit commutator and its coupled maximal-minor calculation are in
[coupled-theta-minors.md](coupled-theta-minors.md).

## 1. Divisors and a common line bundle

Let \(E:y^2=x^3-x\), let \(K=\mathbb Q(\alpha)\) with
\(\alpha^3-\alpha-1=0\), and put

\[
 B=E\times\operatorname{Res}_{K/\mathbb Q}E_K.
\]

Over the splitting field \(L\), identify \(B_L\) with \(E^4\), with
coordinates \(P_0,P_1,P_2,P_3\). Write

\[
 \Theta_j=\{P_j=O\},\quad \Theta=\sum_{j=0}^3\Theta_j,
 \quad \Delta_i=\{P_0=P_i\},\quad
 D_i=\Delta_i-\Theta_0-\Theta_i.
\]

Thus the convention for the corrected diagonal is fixed. Define

\[
 L_i=\mathcal O(2\Theta+D_i)
 =\mathcal O(\Theta_0+\Theta_i+\Delta_i
              +2\!\sum_{j\ne0,i}\Theta_j).
 \tag{1}
\]

Relative to the product principal polarization, its symmetric matrix is
\(2I_4-E_{0i}-E_{i0}\). Its eigenvalues are \(1,3,2,2\), so it is
ample, with \(h^0(L_i^n)=12n^4\) for \(n\ge1\) in characteristic zero. These standard
polarization and Riemann--Roch facts may be read in
[Milne, Abelian Varieties, I.2 and I.11](https://www.jmilne.org/math/CourseNotes/AV.pdf).
The later section construction only requires the explicit effective divisor
in (1), not the dimension formula.

There is an obstruction to subtracting different labelled sections before
putting them into a common bundle. For \(i\ne j\) and \(n>0\),

\[
 \operatorname{Hom}(L_j^n,L_i^n)
 =H^0(B_L,\mathcal O(n(D_i-D_j)))=0.
 \tag{2}
\]

Indeed restrict the numerical divisor class to the elliptic curve with
\(P_0=P_i=P\), \(P_j=O\), and the remaining coordinate zero. Its
degree is \(-2n\). An effective divisor on an abelian variety is nef:
translate it to avoid containing any given curve and compute their
nonnegative intersection. Therefore this class cannot be effective, which
proves (2). A nonzero section with zero divisor would make the class trivial,
also contradicted by the negative degree.

Let \(s_i\) be the canonical section of the effective divisor in (1), and
put

\[
 M=\bigotimes_{i=1}^3L_i,\qquad S=s_1s_2s_3,\qquad N=M^2.
 \tag{3}
\]

The divisor of \(S\) is

\[
 3\Theta_0+5(\Theta_1+\Theta_2+\Theta_3)
       +\Delta_1+\Delta_2+\Delta_3.
 \tag{4}
\]

This divisor and its canonical section are invariant under permutation of
the cubic labels. Thus \(M,N,S\) descend to \(B/\mathbb Q\).

## 2. Explicit genuinely coupled sections

The rational function \(x\) on \(E\) has a double pole at \(O\) and
no other pole. Consequently

\[
 F_i=S^2 x(P_0-P_i)\in H^0(B_L,N),\qquad i=1,2,3,
 \tag{5}
\]

are global regular sections: the double pole along \(\Delta_i\) is
cancelled by the two copies of that divisor in \(S^2\). They lie in the
same line bundle, so their differences and arbitrary linear combinations
are meaningful globally. The function \(x(P_0-P_i)\) involves both
coordinates, rather than a product of functions in independent factors.
The family is permuted by the cubic Galois action.

For \(m\ge0\) and \(\nu=(\nu_1,\nu_2,\nu_3)\) with
\(|\nu|=m\), define

\[
 F_\nu=F_1^{\nu_1}F_2^{\nu_2}F_3^{\nu_3}
       =S^{2m}\prod_{i=1}^3x(P_0-P_i)^{\nu_i}
       \in H^0(B_L,N^m).
 \tag{6}
\]

The pole along \(\Delta_i\) is at most \(2\nu_i\le2m\), so the
same cancellation proves regularity for every \(m\).

### Exact formal row formula

Use the integral parameter \(t=-x/y\) at the origin of \(E\). Let
\(\mathcal F(u,v)\) be its formal group law, and put

\[
 d_i=\mathcal F(t_0,-t_i),\qquad
 X(t)=t^2x(t)=\frac{1+\sqrt{1+4t^4}}2.
\]

The inverse parameter is exactly \(-t\), because the Weierstrass
equation has no \(xy\) or \(y\) term. The equation
\(X^2-X-t^4=0\), together with \(X(0)=1\), shows directly that
\(X\in\mathbb Z[[t]]\); explicitly
\(X=1+t^4-t^8+2t^{12}-\cdots\).

Choose the local frames of the divisor bundles so their canonical sections
are represented by the corresponding local equations. Then

\[
 s_i=t_0t_i d_i\prod_{j\ne0,i}t_j^2,
 \qquad S=t_0^3(t_1t_2t_3)^5d_1d_2d_3.
\]

In the resulting tensor-power frame, the **entire formal row** of (6) is

\[
 \boxed{
 R_\nu(t)=
 t_0^{6m}\prod_{i=1}^3t_i^{10m}
 \prod_{i=1}^3 d_i^{\,2(m-\nu_i)}X(d_i)^{\nu_i}.}
 \tag{7}
\]

All exponents are nonnegative. The formal group law has integral
coefficients in the Weierstrass parameter, so (7) has integral coefficients.
For the global split model it suffices to work over
\(\mathcal O_L[1/46]\): 2 excludes the bad elliptic fiber, and 23 excludes
ramification of the cubic splitting coordinates. There is no denominator
depending on \(m\) or on the Taylor degree in (7). Using derivatives
instead of ordinary Taylor coefficients multiplies by explicit factorials;
it does not silently replace this arithmetic lattice.

## 3. A saturated growing rank theorem

Since \(d_i=t_0-t_i+\text{terms of higher degree}\), every row in (7)
has first nonzero homogeneous degree \(40m\), equal to

\[
 P_\nu(t)=
 t_0^{6m}\prod_{i=1}^3t_i^{10m}
 \prod_{i=1}^3(t_0-t_i)^{2(m-\nu_i)}.
 \tag{8}
\]

For each \(\nu\), select the coefficient of the degree-\(40m\)
monomial

\[
 T_\nu=t_0^{6m}\prod_{i=1}^3t_i^{12m-2\nu_i}.
 \tag{9}
\]

**Theorem.** The square coefficient matrix
\(\bigl([T_\mu]P_\nu\bigr)_{|\mu|=|\nu|=m}\) is the identity.
Therefore the map from the free lattice on the sections \(F_\nu\) to
their degree-\(40m\) jets is a split injection of rank
\(\binom{m+2}{2}\). Its maximal-minor ideal is the unit ideal.

**Proof.** In (8), obtaining exponent exactly \(6m\) in \(t_0\)
forces selection of the constant-in-\(t_0\) term from every factor
\((t_0-t_i)^{2(m-\nu_i)}\). Its sign is positive, and it gives
precisely (9), with coefficient one. The three other exponents recover
\(\nu\), so no different row contributes to that selected monomial.
Coefficient extraction at (9) is an explicit integral left inverse. This
proves every assertion. \(\square\)

The theorem works in every characteristic in which the stated split model
is defined. No semisimplicity or Fourier-character basis was used. In
particular it remains valid at 3 before a character projector is applied.
Restricting the source to the saturated nontrivial \(C_3\)-lattice and
using orbit-difference generators retains a split injection; projector
denominators are handled in that source lattice, not by changing (7).

## 4. Absolute size of this same first-jet family

The sum of absolute coefficients of \((t_0-t_i)^{2r}\) is \(4^r\).
Since \(\sum_i(m-\nu_i)=2m\), (8) gives

\[
 \boxed{\|P_\nu\|_{\ell^1}\le16^m.}
 \tag{10}
\]

For an orbit-difference row the bound is \(2\cdot16^m\). These bounds
hold at every embedding, since all the displayed leading coefficients are
rational integers and label permutations preserve the bound.

Keep the original induced factorial metric: in total degree \(a\), an
ordinary symmetric monomial \(t^\eta\) has squared norm
\(\eta_0!\eta_1!\eta_2!\eta_3!/a!\). These weights are at most one.
Thus (10) also bounds the Hermitian norm of \(P_\nu\) in that metric.
For \(k\) orbit-difference rows, their squared Gram determinant is at
most

\[
                  (4\cdot256^m)^k.
 \tag{11}
\]

A lower bound follows from Cauchy--Binet using a unit selected minor and
the **actual factorial weights of its columns**. Those rational weights
must be retained; (11) does not declare ordinary monomials orthonormal or
make the squared Gram determinant an integer.

Equations (7), (9), and (10) give the row formulas, arithmetic denominators,
rank, and absolute first-jet bound for the same family. They use neither
prime cancellation nor an RH hypothesis.

### Precise failure of this first-jet family

The unit minor in (9) proves that this jet family has no forced maximal-minor
divisibility at any good prime. Adding more Taylor coefficient rows to the
same columns leaves that unit minor present. Thus the failure is not an
unproved rank assertion: the rank is too uniformly primitive to produce
the desired prime-dependent rank loss. A subsequent Frobenius difference
must change the columns before taking maximal minors. Simply applying a
permutation, including the normalized action on associated graded jets,
does not change this unit-minor conclusion.

## 5. Integral CM pullback on the actual line bundles

Fix a good rational prime \(p\equiv1\pmod4\), with \(p\ne23\).
Choose the Gaussian integer \(\pi\) representing the actual Frobenius
of \(E\) at the selected prime \(\mathfrak q=(\pi)\), so
\(\pi\bar\pi=p\) and \([\pi]\) reduces to Frobenius on \(E\).
The CM endomorphism extends over \(\mathbb Z[i,1/2]\). For example
\([i](x,y)=(-x,iy)\), and its action on \(dx/(2y)\) is multiplication
by \(i\), so the differential of \([\pi]\) is \(\pi\).

Equip \(\mathcal O_E(O)\) with its rigidification from the invariant
differential. There is a unique rigidified isomorphism

\[
 [\pi]^*\mathcal O_E(O)\simeq\mathcal O_E(O)^p.
 \tag{12}
\]

Here the usual possible degree-zero or 2-torsion ambiguity is absent.
Over characteristic zero, the pullback divisor is the sum of the points
of \(E[\pi]\). This group has odd order \(p\), so pairing each point
with its inverse shows its sum is zero. The elliptic divisor-class rule
therefore identifies it with \(p[O]\). The ratio of the two bundles in
(12) has degree zero. Over any good local DVR it defines a section of the
separated relative \(\operatorname{Pic}^0\), zero on the generic fiber,
hence zero on the base. Its possible pullback from the base is removed by
the rigidification. This proves that (12) extends integrally; the same
rigidification makes the isomorphism unique.

All bundles in (1)--(3) are tensor products and inverses of pullbacks of
\(\mathcal O_E(O)\) by the coordinate and difference homomorphisms.
These homomorphisms commute with diagonal \([\pi]\). Tensoring their
isomorphisms (12) gives unique integral rigidified maps

\[
 [\pi]^*L_i\simeq L_i^p,\qquad
 [\pi]^*M\simeq M^p,\qquad
 \phi_\pi:[\pi]^*N\simeq N^p.
 \tag{13}
\]

They are compatible with permutation of the cubic labels and therefore
descend where the corresponding bundles descend. On the split model modulo
\(\mathfrak q\), (12)--(13) reduce to the canonical Frobenius line-bundle
isomorphisms: both isomorphisms are rigidified, and any ratio would be a
global invertible function on the proper connected abelian variety, hence
a scalar fixed to one by its value at zero.

Diagonal CM \([\pi]\) is defined on the Weil restriction by functoriality.
At a nonsplit cubic prime it is **not** the absolute Frobenius of the whole
Weil restriction. That absolute Frobenius additionally moves the cubic
labels. Keeping this difference is precisely what permits a Frobenius
commutator to detect the conjugacy class.

### A stronger denominator statement for the formal rows

There is an explicit local expression for (12). Define the Gaussian CM
division function by

\[
 \psi_\pi(X)=\pi
   \prod_{\{T,-T\}\subset E[\pi]\setminus\{O\}}(X-x(T)).
\]

It lies in \(\mathbb Q(i)[X]\), has degree \((p-1)/2\), and its
divisor on \(E\) is \([\pi]^*(O)-p(O)\). Multiplication by
\(\psi_\pi\) therefore realizes (12). In the local frame
\(e=1/t\) of \(\mathcal O(O)\), its multiplier is

\[
 \mu_\pi(t)=\frac{\psi_\pi(x(t))t^p}{f_\pi(t)},
 \qquad f_\pi(t)=[\pi](t),\qquad \mu_\pi(0)=1.
 \tag{13a}
\]

In fact \(\mu_\pi\in\mathbb Z[i][[t]]\), including at the prime
above 2. To see this, first consider a Gaussian prime not dividing \(\pi\).
The endomorphism \(f_\pi\) is an integral formal automorphism there,
because its linear coefficient \(\pi\) is a unit. A nonzero point of
\(E[\pi]\) cannot lie in the formal neighborhood of the origin.
If its \(x\)-coordinate were nonintegral, the integral Weierstrass equation
would put it in that neighborhood. Thus every \(x(T)\) in the product
is integral at this place. Now factor

\[
 \mu_\pi(t)=
 \prod_{\{T,-T\}}\bigl(X(t)-x(T)t^2\bigr)
             \frac{\pi t}{f_\pi(t)}.
\]

Both factors are integral power series there. This argument uses only the
smooth formal neighborhood of the identity and is valid also at 2. At the
Gaussian prime \((\pi)\), the integral rigidified isomorphism already
proved gives integrality. Since the coefficients lie in \(\mathbb Q(i)\)
and are integral at every finite place, they belong to \(\mathbb Z[i]\).

The formal CM endomorphism itself has coefficients in \(\mathbb Z[i]\):
the Weierstrass formal group law is integral and \([i](t)=it\).
For the bundle \(N\), formula (4) gives the explicit multiplier

\[
 \mu_{\pi,N}(t)=
 \mu_\pi(t_0)^6\prod_{i=1}^3\mu_\pi(t_i)^{10}
                       \prod_{i=1}^3\mu_\pi(d_i)^2.
 \tag{13b}
\]

Its constant coefficient is one, and at the selected Frobenius place
\(\mu_{\pi,N}(t)\equiv1\pmod\pi\). Indeed, the reduction of (12)
is the canonical Frobenius line-bundle isomorphism, whose multiplier in
the frame \(e=1/t\) is one; tensoring and pulling back preserve this
identity. The leading coefficient \(\pi\) in \(\psi_\pi\) is
essential here: since \(x(t)=t^{-2}(1+O(t^4))\) and
\(f_\pi(t)=\pi t+O(t^2)\), it makes the multiplier in (13a)
have constant coefficient exactly one, hence gives the stated
rigidification without a further scalar normalization.

Thus the split-coordinate formal coefficients of the commutators below
are algebraic integers whenever the coefficients of their input sections
are. No denominator clearing is needed for these formal rows. This stronger
statement does not assert good reduction of the whole abelian variety at
2 or 23; it concerns the specified formal coefficient ring. Passing to
different non-split coordinates or applying a character projector still
requires accounting for those coordinate denominators separately.

## 6. Independent absolute bound for Frobenius commutators

For any fixed section \(s\in H^0(B,N)\), put

\[
 C_{\pi,s}=\phi_\pi([\pi]^*s)-s^p\in H^0(B,N^p).
 \tag{14}
\]

This is an actual section in one line bundle, rather than a difference of
jets belonging to different degrees. Section (13) proves that it is
integral at every good place when \(s\) is integral there.
If \(s\) has local row \(R_s(t)\), its exact row in the target frame is

\[
 \mu_{\pi,N}(t)\,
 R_s(f_\pi(t_0),f_\pi(t_1),f_\pi(t_2),f_\pi(t_3))
                  -R_s(t)^p.
 \tag{14a}
\]

For the two descended input sections \(T_1,T_2\) used in
[coupled-theta-minors.md](coupled-theta-minors.md), write
\(C_j=C_{\pi,T_j}\). The symmetric differential in that note is
itself an actual vector-valued theta family: its three columns are the
jets of the global sections

\[
 (2C_1,0),\qquad (C_2,C_1),\qquad (0,2C_2)
       \quad\text{of }N^p\oplus N^p.
 \tag{14b}
\]

Taking the stated nine coefficient rows in each summand gives exactly
the displayed \(18\times3\) matrix. Thus the symmetric coupling is
realized by sections of a genuine vector bundle, not only by an abstract
operation on a numerical matrix.

Give \(N(\mathbb C)\) the Hermitian metric whose curvature is translation
invariant and whose rigidification has norm one. The usual theta metric is
this metric. For background on canonical rigidified Hermitian metrics see
[Künnemann, §5](https://www.numdam.org/item/CM_1995__99_2_109_0.pdf).
The isometry needed here also follows directly: diagonal \([\pi]\)
multiplies the curvature by \(|\pi|^2=p\), as does the tensor power
\(N^p\). The logarithm of the ratio of the two metrics under (13) is
pluriharmonic on the compact complex torus, hence constant. Rigidification
sets that constant to zero. Thus \(\phi_\pi\) is an isometry.

Write \(B_s=\max(1,\|s\|_{\sup})\). Surjectivity of the isogeny and
the isometry give

\[
 \boxed{\|C_{\pi,s}\|_{\sup}
       \le B_s+B_s^p\le2B_s^p.}
 \tag{15}
\]

For an explicit coefficient bound, choose once a closed coordinate polydisc
\(|z_j|\le r\) about the origin, contained in a chart on which a fixed
holomorphic frame \(e\) of \(N\) is nonvanishing. Let
\(c=\min\|e(z)\|>0\) on the polydisc. If
\(C_{\pi,s}=f_{\pi,s}(z)e^p\), Cauchy's coefficient estimate gives

\[
 \boxed{|[z^\eta]f_{\pi,s}|
          \le 2(B_s/c)^p r^{-|\eta|}.}
 \tag{16}
\]

Consequently jets through any fixed multiple of \(p\), in particular
degree \(40p\), have coefficients \(\exp(O(p))\), with constants
depending only on the fixed sections, charts, and metrics. Take maxima over
the finitely many coefficient embeddings for a simultaneous bound. The
constants are geometric and fixed independently of Frobenius splitting.

For the algebraic Taylor frame used in (7), choose the complex chart with
that same algebraic frame analytified. Its strictly positive minimum norm
on a sufficiently small closed polydisc supplies the same argument. Hence
the arithmetic and archimedean bounds concern the same coefficients, not
two incompatible section normalizations.

Here is a single constant suitable for the explicit minors. Choose
\(0<r\le1\), let \(B\) be the maximum of the sup norms of the
finitely many input sections, and take maxima over all coefficient
embeddings. Then

\[
 C_0=2\max(1,B)\max(1,c^{-1})r^{-40}
 \tag{17}
\]

is independent of \(p\), and every chosen coefficient of a commutator
through degree \(40p\) has absolute value at most \(C_0^p\).
For the \(18\times3\) symmetric differential matrix of
[coupled-theta-minors.md](coupled-theta-minors.md), every entry is either
zero, one such coefficient, or twice such a coefficient. Thus each of
its maximal minors satisfies the completely unconditional bound

\[
 |\det A_I|\le 48C_0^{3p},
 \qquad
 \det(A^*A)\le 72^3 C_0^{6p}.
 \tag{18}
\]

The first inequality is the six-term determinant expansion; the second
is Hadamard's inequality, since a column has 18 entries of absolute
value at most \(2C_0^p\). The Gram matrix in (18) is explicitly the
raw coefficient Gram matrix in the displayed arithmetic bases. This
does not declare those bases orthonormal for the original factorial
metric. Assigning the usual degree-wise factorial weights
\(\eta!/|\eta|!\le1\) to target coefficient rows only decreases
the target quadratic form. Any change of metric on the three-dimensional
source must still be made explicitly; the raw coefficient-height and
maximal-minor bounds need no such change. All entries here are algebraic
integers by (13a)--(14a), so (18) needs no arithmetic denominator-clearing
factor.

## 7. Why normalization on every graded piece does not normalize full jets

Let \(R\) be a good local DVR at \(\mathfrak q=(\pi)\). In the
integral parameter, the formal CM lift \(f_\pi(t)=[\pi](t)\) has
linear coefficient \(\pi\) and reduction \(t^p\). Thus
\([t^p]f_\pi\) is a unit. On the \(r\)-th associated graded piece,
pullback is multiplication by \(\pi^r\), as in the proposed input.
But \(f_\pi(t)/\pi\) is not integral once the truncation contains
degree \(p\), because its \(t^p\) coefficient has valuation \(-1\).

More invariantly, there is no integral change of coordinate
\(h(t)=t+\cdots\in R[[t]]\) satisfying
\(h(f_\pi(t))=\pi h(t)\): reduction modulo \(\pi\) would give
\(\bar h(t^p)=0\), whose degree-\(p\) coefficient is one. This is
a direct contradiction. Formal logarithms diagonalize in characteristic
zero but cannot remove this integral obstruction.

Therefore (14), which keeps the actual integral pullback and subtracts the
power section in the same bundle, is a valid next construction. Dividing
each graded piece by \(\pi^r\) and then pretending those normalized
pieces assemble into an integral full-jet operator is not valid.

## Scope

The family (6) supplies explicit coupled sections and unconditional rank,
denominator, and size estimates. The unit-minor theorem also proves its
precise failure as a prime-divisibility detector by itself. Equations
(13)--(16) supply the integral and archimedean inputs for a Frobenius
commutator on that same geometry. They do not give a single determinant
with a matched prime-sum main term across all primes, and no RH conclusion
is claimed.

## Exact checks

Run `python -B research/coupled-theta-geometry-check.py` from the repository
root. It checks the polarization matrices, the negative curve degree, the
selected identity minors in the first three symmetric degrees, their stated
coefficient norm bound, and the integral formal x-coordinate normalization.
The all-degree statements and the CM pullback/norm estimates are proved in
the text, not inferred from those finite examples. No prime sweep is used.
