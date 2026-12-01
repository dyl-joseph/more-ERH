# Coupled theta Frobenius rows with an exact root-count minor valuation

**1 December 2026.** This note constructs an actual coupled theta-jet matrix,
not a change-of-metric comparison. For each good ordinary prime in the proposed
CM geometry, its maximal-minor ideal has valuation exactly the cubic root
count. Its rank, integrality and an absolute size bound are proved independently
of prime cancellation. The matrices depend on the prime; a single growing
family with the final matched estimate is still missing.

The geometric sections and compatible CM line-bundle isomorphisms are proved
in [coupled-theta-geometry.md](coupled-theta-geometry.md). All Taylor rows below
use the integral formal parameter and the ordinary monomial lattice; no
orthonormal basis is asserted to be integral.

## 1. The genuine coupled sections and their primitive jets

Let \(E:y^2=x^3-x\), with origin \(O\) and formal parameter \(t=-x/y\).
Let \(K=\mathbf Q(\alpha)\), \(\alpha^3-\alpha-1=0\), and let \(L\)
be its splitting field, with roots \(\alpha_1,\alpha_2,\alpha_3\).
Over \(L\), the variety \(E\times\operatorname{Res}_{K/\mathbf Q}E_K\)
is \(E^4\), with factors labelled \(0,1,2,3\).

Write \(\Theta_j=\{P_j=O\}\), \(\Delta_{0i}=\{P_0=P_i\}\),
\(D_i=\Delta_{0i}-\Theta_0-\Theta_i\), and
\(\mathcal L_i=\mathcal O(2\sum_j\Theta_j+D_i)\).
Its canonical effective-divisor section \(s_i\) has divisor
\(\Theta_0+\Theta_i+\Delta_{0i}+2\sum_{j\ne0,i}\Theta_j\).
Put

\[
 \mathcal M=\bigotimes_{i=1}^3\mathcal L_i,\qquad
 S=\prod_{i=1}^3s_i,\qquad \mathcal N=\mathcal M^2,
 \qquad F_i=S^2x(P_0-P_i)\in H^0(E^4,\mathcal N).
 \tag{1}
\]

The pole of \(x(P_0-P_i)\) is cancelled by the double diagonal in
\(S^2\). These are globally defined sections coupled through the common
factor and the three diagonals.

For exact formal formulas, let \(\mathcal F(u,v)\in\mathbf Z[[u,v]]\)
be the elliptic formal group, and put

\[
 h_i=\mathcal F(t_0,-t_i),\qquad X(t)=t^2x(t)\in\mathbf Z[[t]],
 \quad X(0)=1.
\]

In the product divisor trivialization, the section coefficient in (1) is

\[
 F_i(\mathbf t)=t_0^6(t_1t_2t_3)^{10}
           \prod_{h\ne i}h_h^2\,X(h_i).
 \tag{2}
\]

It has no terms below degree 40. Its homogeneous degree-40 part is

\[
 Q_i(\mathbf t)=t_0^6(t_1t_2t_3)^{10}
                   \prod_{h\ne i}(t_0-t_h)^2.
 \tag{3}
\]

Let \(m_i\) denote the four-component multiindex with component 6 at 0,
component 10 at \(i\), and component 12 at the other two labels. Then

\[
                    [\mathbf t^{m_i}]Q_j=\delta_{ij}.
 \tag{4}
\]

Indeed the exponent 6 of \(t_0\) forces the constant-in-\(t_0\) term
from both remaining squared factors. This yields a primitive integral
three-by-three jet minor, uniformly in every characteristic.

## 2. Descent and the saturated trace-zero coefficient lattice

Use the two elements

\[
 b_1=\alpha,\qquad b_2=3\alpha^2-2
 \tag{5}
\]

of the trace-zero lattice in \(\mathcal O_K\). They form its integral
basis: since \(\mathcal O_K=\mathbf Z[\alpha]\), a coefficient triple
\((a,b,c)\) has trace \(3a+2c\), so trace zero means
\((a,b,c)=(-2k,b,3k)\). No projector denominator is discarded.

Set

\[
 \beta_{i1}=\alpha_i,\qquad \beta_{i2}=3\alpha_i^2-2,
 \quad V=(\beta_{ij})_{1\le i\le3,\ 1\le j\le2},
 \qquad T_j=\sum_{i=1}^3\beta_{ij}F_i.
 \tag{6}
\]

The Galois action permutes both factors in each summand, so these sections
descend to the variety over \(\mathbf Q\). Their split-coordinate jet
coefficients are integral in \(L\).

Both columns of \(V\) sum to zero. Away from 3 and 23, they span the
two-dimensional augmentation space. This follows either by adjoining the
constant column and taking its determinant, \(3\prod_{i<j}(\alpha_j-
\alpha_i)\), or directly from its two-by-two minors. If \(i,j,k\) are
distinct, those minors are

\[
 \beta_{i1}\beta_{j2}-\beta_{j1}\beta_{i2}
   =(\alpha_j-\alpha_i)(3\alpha_i\alpha_j+2)
   =(\alpha_j-\alpha_i)f'(\alpha_k).
 \tag{7}
\]

Their factors can be nonunits only above 23. In particular \(V\) has
rank two at every prime considered below.

More precisely, put
\(\delta=(\alpha_1-\alpha_2)(\alpha_1-\alpha_3)(\alpha_2-\alpha_3)\),
so \(\delta^2=-23\). In row order \((1,2),(1,3),(2,3)\), the minors
in (7) are exactly \(-\delta,\delta,-\delta\). Thus
\(I_2(V)=(\delta)\). The first determinantal ideal is the unit ideal,
because each \(\alpha_i\) is an algebraic unit.

## 3. Exact global Frobenius-difference sections

Fix a rational prime \(p\equiv1\pmod4\). Thus \(p\ge5\), and in
particular \(p\ne23\). Choose the Gaussian integer \(\pi\) of norm
\(p\) whose CM endomorphism on the given model of \(E\) reduces to its
actual Frobenius at the Gaussian prime \((\pi)\). Let
\(J=L(i)\), and choose a prime \(\mathfrak q\) of \(J\) over
\((\pi)\). The local valuation is normalized by
\(v_{\mathfrak q}(\pi)=1\).

The diagonal CM endomorphism on the split factors is globally defined over
\(\mathbf Q(i)\). It differs from Frobenius on the nonsplit Weil
restriction by the cubic label action. Let

\[
 \Phi_\pi:[\pi]^*\mathcal N\xrightarrow{\sim}\mathcal N^p
\]

be the rigidified isomorphism. Define actual sections of the same bundle

\[
        C_{p,j}=\Phi_\pi([\pi]^*T_j)-T_j^p
                   \in H^0(E^4,\mathcal N^p),\qquad j=1,2.
 \tag{8}
\]

This compares the CM pullback of the descended theta section with its
ordinary \(p\)-th power. The difference is essential: taking only the
determinant of the normalized permutation would not give (8).

Here are exact formal row formulas. Let \(\varphi_\pi(t)=[\pi](t)\),
and let \(u_\pi(\mathbf t)\) be the coefficient of \(\Phi_\pi\) in
the fixed divisor trivialization. Then

\[
 c_{p,j}(\mathbf t)
   =u_\pi(\mathbf t)\sum_i\beta_{ij}
              F_i(\varphi_\pi(t_0),\ldots,\varphi_\pi(t_3))
           -\left(\sum_i\beta_{ij}F_i(\mathbf t)\right)^p.
 \tag{9}
\]

All the data in this formula are specified algebraically. More explicitly,
if

\[
 \psi_\pi(X)=\pi\prod_{0\ne P\in\ker[\pi]/\{\pm1\}}(X-x(P)),
 \qquad
 \mu_\pi(t)=\frac{\psi_\pi(x(t))t^p}{\varphi_\pi(t)},
\]

then the multiplier for \(\mathcal N\) is

\[
 u_\pi(\mathbf t)=\mu_\pi(t_0)^6
       \prod_i\mu_\pi(t_i)^{10}\prod_i\mu_\pi(h_i)^2.
 \tag{10}
\]

The division-function normalization makes \(\mu_\pi(0)=1\).
The geometric companion proves

\[
 \varphi_\pi(t)\in\mathbf Z[i][[t]],\qquad
 \mu_\pi(t)\in\mathbf Z[i][[t]],\qquad
 \varphi_\pi(t)\equiv t^p\pmod\pi,\qquad
 u_\pi(\mathbf t)\equiv1\pmod\pi.
 \tag{11}
\]

Thus (9) has algebraic-integer coefficients in \(\mathcal O_J\), with
no denominator clearing in these split formal coordinates. The bad reduction
at 2 does not create denominators in (10): when \(\pi\) is a local unit,
no nonzero point of its kernel belongs to the integral formal group, so each
\(x(P)\) is integral; the displayed quotient is an integral unit. At
\((\pi)\), integrality follows from the good integral rigidified
isomorphism. This argument concerns formal coefficients; it does not replace
a nonsplit integral chart by an integral orthonormal one.

## 4. Nine exact jet rows

Define two triples of multiindices

\[
 \eta_i=p m_i,\qquad
 \xi_i=p m_i-(p-1)e_0.
 \tag{12}
\]

Their total degrees are \(40p\) and \(39p+1\), respectively. Let
\(A_p\) be the nine-by-two matrix with three successive row blocks
\([\mathbf t^{m_i}]c_{p,j}\),
\([\mathbf t^{\xi_i}]c_{p,j}\), and
\([\mathbf t^{\eta_i}]c_{p,j}\). The low, middle, and top orders are
40, \(39p+1\), and \(40p\). This completely specifies the row map.

Let \(g\in S_3\) be arithmetic Frobenius at the chosen prime, so
\(\alpha_i^p\equiv\alpha_{g(i)}\pmod{\mathfrak q}\). Write
\(P_gV\) for the matrix with row \(i\) equal to row \(g(i)\) of
\(V\).

**Theorem 1 (the three decisive jet blocks).** In the local ring at
\(\mathfrak q\),

\[
 \begin{aligned}
 A_p^{\mathrm{low}}&=\pi^{40}V,\\
 A_p^{\mathrm{middle}}&\equiv6\pi V\pmod{\pi^2},\\
 A_p^{\mathrm{top}}&\equiv(I-P_g)V\pmod\pi.
 \end{aligned}
 \tag{13}
\]

**Proof of the low block.** The section \(T_j\) starts in degree 40,
\(u_\pi(0)=1\), and \(\varphi_\pi(t)=\pi t+O(t^2)\).
The \(p\)-th power term starts in degree \(40p>40\). Taking the
degree-40 coefficients in (4) gives the exact identity.

**Proof of the top block.** Reduce (9) modulo \(\pi\). Frobenius on
the integral geometric coefficients gives

\[
 c_{p,j}\equiv
       \sum_i(\beta_{ij}-\beta_{ij}^p)F_i^p\pmod\pi.
\]

Its degree-\(40p\) coefficients at \(\eta_i\) are precisely the
claimed differences, by (4).

**Proof of the middle block.** Write
\(\varphi_\pi(t)=t^p+\pi a(t)\pmod{\pi^2}\), where
\(a(t)=t+O(t^2)\), because the linear coefficient is exactly \(\pi\).
The leading homogeneous part of \(T_j\) is
\(P_j=\sum_i\beta_{ij}Q_i\), of degree 40. At total degree
\(39p+1\), expansion to first order in \(\pi\) gives exactly

\[
 \pi\sum_{l=0}^3 t_l\,(\partial_lP_j)(t_0^p,\ldots,t_3^p).
 \tag{14}
\]

Indeed a higher source degree contributes at least \(40p+1\) after one
such insertion. Higher terms of \(a\) have too high a degree. Both
\(T_j^p\) and the multiplier correction \((u_\pi-1)T_j(\mathbf t^p)\)
start in degree at least \(40p\). At the selected exponent \(\xi_i\),
the residue pattern of the exponents modulo \(p\) selects only \(l=0\).
The coefficient is then \(6\beta_{ij}\), by (4), since \(m_i\) has
component 6 at 0. This proves the second line of (13). ∎

The factor 6 is a unit for every prime here. No lower bound such as
\(p>40\) is necessary.

### Corollary 2: exact integral Smith exponents

The matrix \(A_p\) has characteristic-zero rank two. Its two local Smith
exponents at \(\mathfrak q\) are

| Cubic Frobenius | Smith exponents of \(A_p\) |
|---|---|
| identity | \((1,1)\) |
| transposition | \((0,1)\) |
| three-cycle | \((0,0)\) |

To prove this, the middle block divided by \(\pi\) has rank two modulo
\(\pi\), so the characteristic-zero rank is two. The top block has
rank 0, 1, or 2, respectively, because \(V\) spans the augmentation
space. In rank zero every entry is divisible by \(\pi\), while the
middle block has a two-minor of valuation exactly two. In rank one, a unit
top row and a suitable middle row give a two-minor of valuation exactly one.
In rank two there is a unit two-minor. These arguments give the exponents
displayed, not merely rank-deficiency lower bounds.

## 5. A coupled symmetric differential produces exactly r(p)

The rank deficiency in the preceding table is \(2,1,0\), whereas the
desired root count is \(3,1,0\). A fixed integral coupling corrects it.
If \(a_1,a_2\) are the columns of \(A_p\), define the eighteen-by-three
matrix

\[
 \boxed{\mathcal R_p=
 \begin{pmatrix}
  2a_1&a_2&0\\
  0&a_1&2a_2
 \end{pmatrix}.}
 \tag{15}
\]

This is the symmetric differential

\[
 \operatorname{Sym}^2(V_0)\longrightarrow V_0\otimes T_0,
 \qquad vw\longmapsto v\otimes A_p(w)+w\otimes A_p(v),
\]

where \(V_0\) has integral basis \(e_1,e_2\) and \(T_0\) is the
nine-row target. The arithmetic source basis is
\(e_1^2,e_1e_2,e_2^2\). In the induced Hermitian metric its squared
norms are \(1,1/2,1\), respectively; the middle basis vector is not
silently rescaled to become integral and orthonormal.

Equivalently, (15) is exactly the selected jet matrix of the three actual
sections
\((2C_{p,1},0)\), \((C_{p,2},C_{p,1})\), and \((0,2C_{p,2})\)
of \(\mathcal N^p\oplus\mathcal N^p\). The two copies use the same
nine coefficient rows. Thus the coupling is a map between specified theta
section lattices, not an unrelated matrix appended to a Frobenius trace.

**Theorem 3 (exact prime-sensitive maximal minors).** Let
\(I_3(\mathcal R_p)\) be the ideal generated by all maximal minors.
Then \(\mathcal R_p\) has characteristic-zero rank three and

\[
                \boxed{v_{\mathfrak q}(I_3(\mathcal R_p))=r(p).}
 \tag{16}
\]

Here \(r(p)\) is 3, 1, or 0 for the three splitting types. Thus a
three-cycle gives a unit maximal minor, whereas a completely split prime
divides every maximal minor to exactly the common order three.

**Proof.** Unimodular changes in the source and target of \(A_p\) induce
unimodular changes on the symmetric source and tensor target in (15), so
Smith form may be used. If the exponents of \(A_p\) are \(a\le b\),
the only relevant rows of (15), after Smith reduction, are

\[
 \begin{pmatrix}
 2\pi^a&0&0\\
 0&\pi^b&0\\
 0&\pi^a&0\\
 0&0&2\pi^b
 \end{pmatrix}.
\]

The maximal-minor ideal is \((\pi^{2a+b})\), since 2 is a unit.
The Smith exponents are \(a,a,b\), and the characteristic-zero rank is
three. Applying Corollary 2 yields \(2a+b=3,1,0\). ∎

### The exact global determinantal ideal

The low block in (13) controls every other finite prime as well. Let
\(\mathfrak D_p=I_3(\mathcal R_p)\subseteq\mathcal O_J\).
Then

\[
 \boxed{\mathfrak D_p=(4)(\pi)^{r(p)}\mathfrak b_p,
       \qquad \mathfrak b_p\mid(\delta),}
 \tag{16a}
\]

where \(\mathfrak b_p\) is integral and supported only above 23.
In particular,
\(\mathfrak D_p\mathcal O_J[1/46]=(\pi)^{r(p)}\).

**Proof.** The first determinantal ideal of \(V\) is one and
\(I_2(V)=(\delta)\). Over each local DVR its Smith exponents are
therefore \(0,v(\delta)\). The symmetric differential of this matrix
has maximal-minor ideal \((4\delta)\): in the diagonal calculation
above, the two possible nonzero three-minors are
\(4t^{v(\delta)}\) and \(4t^{2v(\delta)}\).
Consequently the low rows of \(\mathcal R_p\) alone have
maximal-minor ideal \((4\pi^{120}\delta)\).

At a prime away from 2, 23, and \(\pi\), these low rows already have a
unit minor. At a prime above 2, the low rows of \(A_p\) are split
injective, so its full local Smith exponents are \((0,0)\); the
maximal-minor ideal of its symmetric differential is exactly \((4)\).
At a prime above 23, the valuation of \(\mathfrak D_p\) lies between
zero and \(v(\delta)\), since \(4\pi\) is a unit there. At a prime
over \((\pi)\), Theorem 3 supplies the exact value \(r(p)\).
These valuations prove (16a). ∎

This ideal is an actual saturation index of the same row map. Set

\[
 \Lambda_p^{\mathrm{sat}}
   =(\mathcal R_p J^3)\cap\mathcal O_J^{18}.
\]

Local Smith form, followed by ideal norm, gives

\[
 \begin{aligned}
 D_p&=[\Lambda_p^{\mathrm{sat}}:\mathcal R_p\mathcal O_J^3]
       =N_{J/\mathbf Q}\mathfrak D_p\\
    &=2^{24}p^{6r(p)}N\mathfrak b_p,
       \qquad 1\le N\mathfrak b_p\le23^6.
 \end{aligned}
 \tag{16b}
\]

The factor 6 is \([J:\mathbf Q(i)]\). Equations (16a)--(16b) are
global ideal identities derived from the theta rows. They do not assert
that a chosen single three-minor equals this ideal's generator, or that
the saturation has an independently computed archimedean volume.

## 6. An independent absolute bound for this same family

Fix the translation-invariant-curvature Hermitian metric on \(\mathcal N\)
whose rigidification has norm one. The rigidified \(\Phi_\pi\) is an
isometry: the two curvatures agree, since \(|\pi|^2=p\), and the ratio
of the metrics is a constant on the compact torus, fixed by the
rigidification. Consequently, with a fixed \(B\ge1\) bounding the
supremum norms of both \(T_j\) at all embeddings,

\[
             \|C_{p,j}\|_{\sup}\le B+B^p\le2B^p.
 \tag{17}
\]

Choose a fixed complex coordinate polydisc of radius \(0<\rho\le1\)
at the origin, with the fixed local frame of \(\mathcal N\) bounded
below in norm by \(c>0\). Cauchy's coefficient estimate, applied in the
same formal coordinates, gives a fixed \(C_0\ge1\) such that

\[
 |\sigma((A_p)_{ij})|\le C_0^p
 \quad\text{for every entry and every embedding }\sigma:J\hookrightarrow\mathbf C.
 \tag{18}
\]

For instance \(C_0=\max(1,2B c^{-1}\rho^{-40})\) suffices. The
constants are attached to the fixed geometry and sections, never to the
splitting type or to a prime sum. Every entry of (15) is at most
\(2C_0^p\), and the Leibniz formula gives

\[
           |\sigma(\Delta)|\le48C_0^{3p}
 \tag{19}
\]

for every maximal minor \(\Delta\) of \(\mathcal R_p\).
All these minors are algebraic integers, by (9)--(11). This is an absolute
size and denominator estimate for the actual prime-sensitive family.

Since \([J:\mathbf Q]=12\), any nonzero maximal minor bounds the norm
of its maximal-minor ideal by

\[
 \log N_{J/\mathbf Q}I_3(\mathcal R_p)
       \le12\log48+36p\log C_0.
 \tag{20}
\]

The exact lower value of this same index is given by (16b). Thus the
comparison uses one specified family throughout. Its constants and its
order in \(p\) do not furnish the final matched estimate.

## 7. Precise limitations and the next construction

**Truncation before Frobenius reaches the first nonzero jet loses the
splitting information.** Since every \(F_i\) starts in degree 40,
the reduction of (9) starts in degree \(40p\). Every Taylor row of order
strictly below \(40p\) is divisible by \(\pi\), for every splitting
type. The middle block is deliberately retained to measure its exact first
valuation, but the top block is necessary to distinguish the types. A
fixed jet truncation cannot perform this detection for arbitrarily large
\(p\).

**Normalizing every graded jet by \(\pi^r\) is incompatible with this
integral comparison.** At a three-cycle the top block has a unit two-minor.
Dividing its degree-\(40p\) rows by \(\pi^{40p}\) introduces large
local denominators. Conversely, if one adds the degree-40 rows and divides
those by \(\pi^{40}\), their primitive minor is a unit independently
of splitting. The resulting maximal-minor ideal no longer has the forced
root-count valuation. Either operation must be charged to the arithmetic
index; it cannot be hidden in a metric normalization.

**The map depends on \(p\).** Its index cannot be summed into the desired
prime inequality without a global construction that controls those
dependencies. For example, the block direct sum of \(n-p\) copies of
\(\mathcal R_p\), over ordinary primes \(p\le n\), has maximal-minor
ideal equal to the product of the individual ideals to those powers.
The available upper budget from (20) is

\[
 O\!\left(\sum_{p\le n}(n-p)p\right)=O(n^3/\log n),
\]

whereas the target prime weight is of order \(n^2\). This is a bound
comparison, not a lower bound on the actual archimedean determinant. It
proves that merely multiplying the estimates (20) does not yield the
required main-term match.

## 8. A single common-level family: rank and divisibility are attainable

There is a concrete first global assembly which improves on independent
block multiplication. Let \(H=S^2\in H^0(\mathcal N)\), of vanishing
order 42. For an integer \(m\ge5\), let
\(\mathcal P_m=\{p\le m:p\equiv1\pmod4\}\), and choose the actual
CM Frobenius lift \(\pi_p\) for each prime. Denote the three
vector-valued sections producing (15) by \(G_{p,1},G_{p,2},G_{p,3}\).
Define

\[
       \Theta_{p,k}=H^{m-p}G_{p,k}
       \in H^0(\mathcal N^m\oplus\mathcal N^m),
       \qquad p\in\mathcal P_m,\quad 1\le k\le3.
 \tag{21}
\]

Let \(\mathcal A_m\) be their joint Taylor-coefficient matrix through
total degree \(42m\), retaining both components. It has
\(R=3\#\mathcal P_m\) columns, all in one common geometric level.

**Proposition 4.** This matrix has characteristic-zero rank \(R\).
All its coefficients are algebraic integers, and

\[
 I_R(\mathcal A_m)\subseteq
             \prod_{p\in\mathcal P_m}(\pi_p)^{r(p)}.
 \tag{22}
\]

**Proof of rank.** The first nonzero order of the three columns associated
to \(p\) is

\[
                 d_p=42(m-p)+40.
\]

These orders are distinct for distinct primes. Up to the nonzero common
factor \(\pi_p^{40}H_{42}^{m-p}\), their leading vector polynomials are
\((2P_1,0),(P_2,P_1),(0,2P_2)\), where \(H_{42}\) is the leading
part of \(H\). They are independent because \(P_1,P_2\) are
independent. In a putative constant linear relation, take the smallest
\(d_p\) occurring: its three leading coefficients must vanish, forcing
those three constants to be zero. Iteration proves independence. All the
required degrees are below \(42m\), so the stated jet matrix detects it.

**Proof of divisibility.** At a prime over \((\pi_p)\), the full formal
series of the three \(G_{p,k}\) have rank \(3-r(p)\) modulo the
prime, by the same Frobenius and symmetric-differential calculation as
above. Multiplication by \(H^{m-p}\) cannot increase rank. Thus this
three-column block has rank at most \(3-r(p)\), and the entire matrix
has rank at most \(R-r(p)\). Integral Smith form forces every maximal
minor to have valuation at least \(r(p)\). The Gaussian primes chosen
for different rational primes are relatively prime, proving (22).
Integrality follows from the integral series already established. ∎

An independent absolute bound also survives this assembly. The supremum
norm of every section in (21) is at most \(C^m\), for a constant fixed
by the geometry. The same fixed-chart Cauchy estimate through degree
\(42m\) gives an entry bound \(C_2^m\), uniformly at all complex
embeddings. Hadamard therefore bounds every nonzero maximal minor by
\(R^{R/2}C_2^{mR}\). Taking the norm of the determinantal ideal gives
the same-family comparison

\[
 6\sum_{p\in\mathcal P_m}r(p)\log p
 \le\log N I_R(\mathcal A_m)
 \le12mR\log C_2+6R\log R.
 \tag{23}
\]

No cancellation is used. This proves the rank and divisibility of a single
growing family, but the estimate is too coarse: it has no factor \(m-p\)
in the forced prime multiplicity, while its upper budget is
\(O(m\#\mathcal P_m+\#\mathcal P_m\log\#\mathcal P_m)\).
The next construction is a controlled common-level prolongation of (21)
that creates the required multiplicities without paying the independent
block height cost. Its rank, integral index and matched leading terms
remain to be proved. Moreover this branch covers only
\(p\equiv1\pmod4\); the other primes require an additional compatible
construction. None of (16), (20), or (23) establishes an RH claim.

## Verification

`python -B research/coupled-theta-minors-check.py` checks the primitive
degree-40 pivots, the exact factor 6 in the intermediate rows, the saturated
trace-zero basis identities, and the determinantal Smith calculation for all
six elements of \(S_3\). It uses exact polynomial arithmetic with a formal
uniformizer. It performs no prime sweep and certifies no RH statement.
