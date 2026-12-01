# Scalar coupled theta rows with exact Frobenius-sensitive minors

**1 December 2026.** This note strengthens the vector-valued family in
[coupled-theta-minors.md](coupled-theta-minors.md): three actual scalar
sections of one line bundle have maximal-minor valuation exactly
\(r(p)=3,1,0\), according to the cubic Frobenius type. It supplies exact
coefficient rows, integral denominators, an independent absolute bound,
and a single global family obtained by homogenizing different primes.
The resulting global size bound remains too weak for the matched estimate
needed in the determinant program.

The sections, integral formal frames, and rigidified CM multipliers used
below are proved in
[coupled-theta-geometry.md](coupled-theta-geometry.md). No prime sweep or
prime-cancellation estimate is used.

## 1. The three scalar sections

Retain the geometry of the companion notes:

\[
 E:y^2=x^3-x,\qquad
 B=E\times\operatorname{Res}_{K/\mathbf Q}E_K,
 \quad K=\mathbf Q(\alpha),\quad \alpha^3-\alpha-1=0.
\]

Over the cubic splitting field, write

\[
 S=s_1s_2s_3,\quad N=(L_1L_2L_3)^2,\quad
 F_i=S^2x(P_0-P_i)\in H^0(B,N).
\]

Let \(\alpha_1,\alpha_2,\alpha_3\) be the roots, and define

\[
 \beta_{i1}=\alpha_i,\qquad
 \beta_{i2}=3\alpha_i^2-2,\qquad
 V=(\beta_{ij})_{3\times2},\qquad
 T_j=\sum_i\beta_{ij}F_i.
 \tag{1}
\]

The \(T_j\) descend to \(\mathbf Q\). The coefficients correspond
to the integral basis \(\alpha,3\alpha^2-2\) of
\(\ker(\operatorname{Tr}:\mathcal O_K\to\mathbf Z)\).
The two-minors of \(V\) are, up to sign, the Vandermonde
\(\delta=\prod_{i<j}(\alpha_j-\alpha_i)\), with
\(\delta^2=-23\). Thus \(V\) is a split injection at every prime
under consideration below.

Fix a good rational prime \(p\equiv1\pmod4\). Choose the Gaussian
integer \(\pi\) giving the actual Frobenius of \(E\) at
\((\pi)\), so \(\pi\bar\pi=p\). The companion geometry note
constructs the integral rigidified isomorphism
\(\phi_\pi:[\pi]^*N\simeq N^p\). Put

\[
 C_j=\phi_\pi([\pi]^*T_j)-T_j^p\in H^0(B,N^p).
 \tag{2}
\]

The desired scalar family consists of the following three actual sections
of the **same** line bundle:

\[
 \boxed{
 Z_1=2T_1C_1,\qquad
 Z_2=T_1C_2+T_2C_1,\qquad
 Z_3=2T_2C_2
 \quad\in H^0(B,N^{p+1}).}
 \tag{3}
\]

Their rows are exact products of the complete integral formal rows in the
geometry note. In particular, (3) is not a multiplication of truncated
leading approximations.

## 2. Integral coordinates and selected coefficient rows

Start with the Weierstrass parameters \(t_0,t_1,t_2,t_3\). Make the
integral linear change

\[
 u=t_0,\qquad b_i=t_0-t_i,\qquad t_i=u-b_i.
 \tag{4}
\]

The change and its inverse have integer coefficients and determinant
\(-1\). This \(b_i\) is a linear coordinate; it is distinct from
the full formal difference \(d_i=\mathcal F_E(t_0,-t_i)\).

In these coordinates the first nonzero homogeneous term of \(F_i\),
of degree 40, is

\[
 q_i=\frac{P}{b_i^2},\qquad
 P=u^6\prod_{j=1}^3(u-b_j)^{10}\prod_{j=1}^3b_j^2.
 \tag{5}
\]

These are polynomials: the displayed quotients cancel the indicated
factor. Let \(Q_j=\sum_i\beta_{ij}q_i\), the leading term of
\(T_j\). For each ordered pair \((i,\ell)\in\{1,2,3\}^2\), set

\[
 e_{i\ell,j}=12(p+1)-2\mathbf1_{j=i}-2p\mathbf1_{j=\ell}.
\]

All these exponents are nonnegative. Select the following eighteen
ordinary Taylor coefficients of each section in (3):

\[
 \begin{aligned}
 M_{i\ell}&=u^{5p+7}\prod_{j=1}^3b_j^{e_{i\ell,j}},
       &|M_{i\ell}|&=39p+41,\\
 U_{i\ell}&=u^{6p+6}\prod_{j=1}^3b_j^{e_{i\ell,j}},
       &|U_{i\ell}|&=40p+40.
 \end{aligned}
 \tag{6}
\]

Within either block these nine monomials are distinct: the deficits
\(2\) and \(2p\) distinguish the ordered indices when
\(i\ne\ell\), and the equal-index deficit is \(2(p+1)\).
Let \(\mathcal S_p\) be the resulting \(18\times3\) matrix,
with columns corresponding to \(Z_1,Z_2,Z_3\).

For two three-by-two matrices \(V,D\), define the nine-by-three matrix

\[
 \mathcal B(V,D)_{i\ell}=\bigl(
 2\beta_{i1}D_{\ell1},\;
 \beta_{i1}D_{\ell2}+\beta_{i2}D_{\ell1},\;
 2\beta_{i2}D_{\ell2}\bigr).
 \tag{7}
\]

Work at a prime \(\mathfrak q\) of the coefficient field above
\((\pi)\). In its residue field put

\[
 \overline D=\overline V-\overline V^{(p)},
 \tag{8}
\]

where \((p)\) denotes entrywise Frobenius. Equivalently this is the
coefficient difference \((I-P_g)\overline V\), with the label
permutation convention used in the companion note.

**Exact block congruences.** The two blocks selected in (6) satisfy

\[
 \boxed{
 \begin{aligned}
 [M_{i\ell}](Z_1,Z_2,Z_3)
       &\equiv6\pi\,\mathcal B(V,V)_{i\ell}\pmod{\pi^2},\\
 [U_{i\ell}](Z_1,Z_2,Z_3)
       &\equiv\mathcal B(\overline V,\overline D)_{i\ell}
                         \pmod\pi.
 \end{aligned}}
 \tag{9}
\]

Here and below powers of \(\pi\) can be used as uniformizers because
the cubic splitting field is unramified at these primes.

### Proof of the block congruences

The complete row multiplier for the CM line-bundle isomorphism is integral,
has constant coefficient one, and is one modulo \(\pi\). In the
original parameters the CM formal map is

\[
 f_\pi(t)=t^p+\pi h(t),\qquad h(t)=t+O(t^2).
\]

After (4), the induced four-coordinate map has the same properties: it is
coordinatewise Frobenius modulo \(\pi\), and the linear part of its
\(\pi\)-correction is the identity. The binomial terms in
\(u^p-(u-b_i)^p-b_i^p\) have degree \(p\) and coefficients
divisible by \(p\); dividing them by \(\pi\) adds no linear term.

Modulo \(\pi^2\), the first possible total degree of the pullback's
first-order correction is \(39p+1\). Its homogeneous term for
\(C_j\) is

\[
 \pi H_j,\qquad
 H_j=u\,\frac{\partial Q_j}{\partial u}(u^p,b_1^p,b_2^p,b_3^p)
       +\sum_{a=1}^3b_a
          \frac{\partial Q_j}{\partial b_a}(u^p,b_1^p,b_2^p,b_3^p).
 \tag{10}
\]

Substitution here raises the variables, not the coefficients, to their
\(p\)-th powers. Higher homogeneous terms of \(T_j\), nonlinear
terms of \(h\), and higher terms of the multiplier cannot contribute
in this degree. The power section \(T_j^p\) starts in degree
\(40p\), also strictly higher.

From (5), the least power of \(u\) in \(Q_j\) is six. Its
coefficient is

\[
 \prod_a b_a^{12}\sum_i\beta_{ij}b_i^{-2}.
\]

In (10), differentiating the explicit \(u^6\) is the unique way to
obtain the least power \(u^{5p+1}\). Its coefficient is

\[
 6\prod_a b_a^{12p}\sum_\ell\beta_{\ell j}b_\ell^{-2p}.
\]

Every other term has \(u\)-exponent at least \(6p\). Thus the
coefficient with \(u\)-exponent \(5p+7\) in the degree-
\(39p+41\) part of (3) comes exactly from these two least-power
terms. The distinct ordered exponent patterns give the first line of (9).

For the other block, reduction of (2) gives

\[
 C_j\equiv\sum_\ell
       (\beta_{\ell j}-\beta_{\ell j}^p)F_\ell^p\pmod\pi.
\]

Its first homogeneous part has degree \(40p\). Multiplying by the
degree-40 part of \(T_j\), and taking the least possible power
\(u^{6p+6}\), proves the second line of (9). No discarded term can
have the required total degree. This proves the congruences for every
prime under consideration, including \(p=5\). There is no restriction
\(p>40\).

## 3. Exact maximal-minor valuation and constant linear independence

**Theorem.** The three sections in (3) are linearly independent in
characteristic zero. Their eighteen-row matrix has the following local
Smith exponents:

| Cubic Frobenius | Smith exponents of \(\mathcal S_p\) | Maximal-minor valuation |
|---|---|---|
| Identity | \((1,1,1)\) | \(3\) |
| Transposition | \((0,0,1)\) | \(1\) |
| Three-cycle | \((0,0,0)\) | \(0\) |

In particular,

\[
             v_{\mathfrak q}(I_3(\mathcal S_p))=r(p).
 \tag{11}
\]

**Proof.** Choose two rows \(v_i,v_\ell\) of \(V\) with a unit
two-minor. The three rows \((i,i),(i,\ell),(\ell,\ell)\) of
\(\mathcal B(V,V)\) have determinant

\[
                     4\det(v_i,v_\ell)^3.
 \tag{12}
\]

Since \(p\ge5\) and \(p\ne23\), this and the factor 6 in (9)
are units. Therefore the middle block, divided by \(\pi\), has
rank three modulo \(\pi\).

The upper-degree block is the coefficient map

\[
 \operatorname{Sym}^2(k^2)\longrightarrow k^3\otimes k^3,
 \quad vw\longmapsto Vv\otimes Dw+Vw\otimes Dv.
\]

Because \(V\) is injective, identify its image with \(k^2\).
The kernel of this symmetric differential is
\(\operatorname{Sym}^2(\ker D)\), as seen by reducing \(D\) to
rank normal form; here 2 is invertible. The ranks of \(D\) are
0, 1, and 2 for the three cubic Frobenius types, so the displayed map
has ranks 0, 2, and 3.

In the split case every entry of \(\mathcal S_p\) is divisible by
\(\pi\), and (12) gives a three-minor with valuation exactly three.
In the transposition case take two independent upper-degree rows modulo
\(\pi\), and one middle row whose quotient by \(\pi\) lies
outside their span. Their determinant has valuation exactly one. In the
three-cycle case there is a unit upper-degree three-minor. These arguments
give the stated Smith exponents and also prove characteristic-zero rank
three. Therefore the multiplication from the vector-valued family to (3)
does not introduce a constant linear relation on these three columns.
\(\square\)

The rank upper bounds also hold for the entire reduced formal series,
not just the selected rows. In the split case both \(C_j\) vanish
modulo \(\pi\). In the transposition case the rank-one coefficient
matrix in (8) gives \((C_1,C_2)=R(\ell_1,\ell_2)\) modulo
\(\pi\), for one scalar formal series \(R\) and residue-field
constants \(\ell_1,\ell_2\). Thus the full reduced triple is

\[
       R\bigl(2\ell_1T_1,\;
              \ell_2T_1+\ell_1T_2,\;
              2\ell_2T_2\bigr),
\]

which spans at most two scalar series. The selected upper-degree rows
already prove the matching lower rank. In the three-cycle case those
rows prove full rank three. Consequently the entire reduced triple has
rank exactly 0, 2, or 3, a fact used in the global divisibility argument.

There is nevertheless an exact relation with section coefficients:

\[
                T_2^2 Z_1-2T_1T_2 Z_2+T_1^2 Z_3=0
                       \quad\text{in }H^0(B,N^{p+3}).
 \tag{11a}
\]

Substituting (3) cancels its four products in pairs. Thus constant linear
independence does not justify independence after adjoining arbitrary
section multipliers. A construction that enlarges the family in that way
must quotient or otherwise account for this relation and its multiples.

### Optional low rows

Characteristic-zero independence can also be read directly in degree 80.
The degree-40 jet of \(C_j\) is exactly \(\pi^{40}Q_j\), hence
the degree-80 jets of (3) are

\[
       2\pi^{40}(Q_1^2,Q_1Q_2,Q_2^2).
\]

At the six monomials
\(u^{12}\prod_i b_i^{24-2\nu_i}\), \(|\nu|=2\), the coefficient
block is exactly \(2\pi^{40}\operatorname{Sym}^2(V)\), in ordinary
arithmetic monomial bases. Adding these six rows gives a \(24\times3\)
family. Away from 2, 23, and \(\pi\), this low block is already a
split injection, so it also rules out new bad-prime support elsewhere.
No exact valuation at 2 or 23 is asserted here.

## 4. Denominators, factorial metric, and absolute size

Every entry in (6), and every optional low row, is an algebraic integer.
The input rows and CM multiplier are integral, multiplication preserves
integrality, and the coordinate change (4) is unimodular. Thus this family
requires no arithmetic denominator clearing in the displayed split
coefficient lattice. Descent-coordinate denominators and character
projectors remain separate issues, as in the geometry note.

The change of coordinates does **not** preserve the original factorial
metric. If \(A\) denotes the four-by-four matrix in (4), then both
\(A\) and \(A^{-1}\) have Euclidean operator norm at most
\(\sqrt7\). On degree \(r\), the induced symmetric-power norm
is therefore at most \(7^{r/2}\) in either direction. This accounts for
metric transport if it is needed. No integral coordinate basis is declared
orthonormal. The absolute coefficient and minor bounds below avoid a
change of source metric altogether.

Equip \(N\) with its rigidified cubical metric, and put
\(B=\max(1,\|T_1\|_{\sup},\|T_2\|_{\sup})\), taking maxima
over coefficient embeddings. The isometric CM pullback gives
\(\|C_j\|_{\sup}\le2B^p\), and hence

\[
                         \|Z_j\|_{\sup}\le4B^{p+1}.
 \tag{13}
\]

Choose a fixed closed polydisc in the coordinates (4), of radius
\(0<\rho\le1\), with the same algebraic local frame \(e\) of
\(N\) analytified, and let \(c=\min\|e\|>0\). All selected
degrees are at most \(40(p+1)\). Cauchy's estimate therefore gives

\[
 |[u^a b^\eta]Z_j|
 \le 4(B/c)^{p+1}\rho^{-40(p+1)}
 \le C^{p+1},\qquad
 C=4B\max(1,c^{-1})\rho^{-40}.
 \tag{14}
\]

The constants depend only on the fixed geometry, sections, frame, and
chart. They do not depend on \(p\), its splitting type, or any prime
cancellation. For the eighteen-row matrix, this yields

\[
 |\det(\mathcal S_p)_I|\le6C^{3(p+1)},\qquad
 \det(\mathcal S_p^*\mathcal S_p)
                  \le18^3 C^{6(p+1)}.
 \tag{15}
\]

The Gram determinant here is the raw coefficient Gram determinant. For
the optional twenty-four-row version, replace \(18^3\) by
\(24^3\); the individual maximal-minor bound is unchanged.

## 5. A single global scalar family, and its present size obstruction

Put \(H=S^2\in H^0(B,N)\), of order 42 at the origin. For an integer
\(m\), let \(\mathcal P_m\) be the good primes
\(p\equiv1\pmod4\) with \(p\le m-1\). Choose the actual
Gaussian Frobenius \(\pi_p\) for each. Homogenize (3) by setting

\[
                 Z^{(m)}_{p,j}=H^{m-p-1}Z_{p,j}
                         \in H^0(B,N^m).
 \tag{16}
\]

This is one scalar row family in one line bundle, with
\(k=3|\mathcal P_m|\) columns. Its three columns for a given prime
have first order

\[
                       d_p=42m-42p+38.
 \tag{17}
\]

These orders are distinct as \(p\) varies. The leading triple for a
fixed \(p\) is independent by the degree-80 calculation above, and
multiplication by the nonzero leading polynomial of \(H^{m-p-1}\)
preserves independence. Taking the smallest vanishing order in a proposed
linear relation, then proceeding successively, proves that all \(k\)
columns are independent. Full Taylor jets through order \(42m\)
already detect this argument.

At the prime \((\pi_p)\), the nonzero reduced part of the \(p\)-block
is visible by degree

\[
       42(m-p-1)+40(p+1)=42m-2p-2\le42m.
\]

It has rank 0, 2, or 3. Multiplication by the nonzero leading polynomial
of \(H^{m-p-1}\) preserves that rank. Therefore every full-rank
\(k\)-minor of the global jet matrix is divisible by

\[
                         \prod_{p\in\mathcal P_m}
                                    (\pi_p)^{r(p)}.
 \tag{18}
\]

This is a divisibility assertion for one genuinely global scalar theta
family. It is a lower bound on the global minor ideal's valuations; it
does not assert equality or exclude interactions with the other blocks.

There is also an independent absolute bound for this same family. With
\(D=\max(1,B,\|H\|_{\sup})\), (13) gives
\(\|Z^{(m)}_{p,j}\|_{\sup}\le4D^m\). Cauchy's estimate in the
fixed chart, now through degree \(42m\), supplies a fixed
\(D_0\ge1\) such that each entry has absolute value at most
\(D_0^m\). Thus every \(k\)-minor satisfies

\[
          |\Delta|\le k^{k/2}D_0^{mk},\qquad
          \log|\Delta|\le mk\log D_0+\tfrac{k}{2}\log k.
 \tag{19}
\]

The cost is \(O(m|\mathcal P_m|)\), while (18) supplies the
unweighted prime sum \(\sum r(p)\log p\). This is not the final
matched determinant estimate. Repeating blocks to insert weights also
increases the rank and height cost. The remaining task is an economical
shared interpolation or relation construction that creates the required
weighted local multiplicities without paying a separate degree-sized
cost for each prime block. No RH conclusion follows from (18)--(19).
In particular, adjoining many multipliers cannot be assigned full rank
without accounting for the section-coefficient relation (11a).

## Exact structural check

Run `python -B research/coupled-theta-scalar-rows-check.py`. It verifies
the generic determinant (12) symbolically and the determinantal valuations
of the three exact Frobenius permutation block models. It samples no
rational primes. The full formal substitution, all-prime congruences,
integrality, and norm estimates are established by the proofs above.
