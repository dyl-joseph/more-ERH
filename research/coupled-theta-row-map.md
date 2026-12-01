# An actual prime-sensitive theta row map

**1 December 2026. Continuation from private-repository commit `73968f7`.**

This continuation constructs actual coupled theta sections, proves their
prime-sensitive maximal-minor valuations, and bounds the absolute size and
denominators of those same rows without any target prime cancellation.
It also places the prime blocks in a single growing section-to-jet map and
proves its rank. The resulting size estimate is too weak to give the final
weighted prime inequality. No new RH statement is asserted.

The main local result is a scalar theta-jet matrix whose maximal-minor
valuation is exactly

\[
                 r(p)=3,1,0
\]

for split, transposition, and three-cycle Frobenius, respectively, at each
prime \(p\equiv1\pmod4\). The matrix is built from a Frobenius
**difference** and coupled products of actual sections. It is not the
determinant of a normalized permutation.

## 1. Results and precise scope

| Construction | Proved here | Remaining limitation |
|---|---|---|
| Saturated nontrivial character lattice \(\Lambda_a\) | Exact projector index, original factorial Gram, and determinant-one metric restriction | Does not itself give prime divisibility. |
| Coupled sections \(F_i\) and their symmetric products | Entire formal row formula, growing primitive jet injection, and absolute coefficient bounds | Their first-jet maximal-minor ideal is the unit ideal. |
| CM commutator and scalar coupled rows | Exact local Smith exponents and maximal-minor valuation \(r(p)\); integral coefficients and independent size bounds | This construction uses the ordinary branch \(p\equiv1\pmod4\). |
| One common-degree theta family | Characteristic-zero full rank, simultaneous prime divisibility, and a size bound for the same global minors | The bound does not supply the weights \(n-p\) or a matched main term. |

Detailed proofs are in [the character-lattice note](coupled-theta-character-lattice.md),
[the geometry note](coupled-theta-geometry.md),
[the commutator/minor note](coupled-theta-minors.md), and
[the scalar-row note](coupled-theta-scalar-rows.md).

## 2. The user's character-space refinement, with the arithmetic cost

Let \(F=\mathbb Q(\sqrt{-23})\), and let \(R\) cyclically permute
the three coordinates of \(M_a=\operatorname{Sym}^a(\mathcal O_F^3)\).
Use the saturated lattice

\[
 \Lambda_a=\ker(1+R+R^2:M_a\longrightarrow M_a).
\]

Put \(N_a=\binom{a+2}{2}\), \(\epsilon_a=1_{3\mid a}\), and
\(q_a=(N_a-\epsilon_a)/3\). On each size-three monomial orbit,
\((m_0-m_1,m_1-m_2)\) is an integral basis of its summand in
\(\Lambda_a\). Consequently \(\operatorname{rank}\Lambda_a=2q_a\).

The projector and its exact cost are

\[
 e_W=\frac{2-R-R^2}{3},\qquad
 e_WM_a/\Lambda_a\simeq(\mathcal O_F/3\mathcal O_F)^{q_a}.
 \tag{1}
\]

Its additive index is \(9^{q_a}\). In the original factorial metric,
with \(w_\nu=\nu_1!\nu_2!\nu_3!/a!\), each difference-basis
Gram block is

\[
 w_\nu\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\qquad
 \det G_{0,\Lambda_a}=3^{q_a}\prod_{\mathcal O}w_{\mathcal O}^{2}.
 \tag{2}
\]

The identities \(HR=RH\) and \(\overline H=H^{-1}\) imply that
the positive eigenvalues of \(\operatorname{Sym}^aH\) on the real
subspace \(W_a\) pair with their reciprocals. Therefore

\[
               \det((\operatorname{Sym}^aH)|W_a)=1.
 \tag{3}
\]

The earlier codimension bound applies inside \(W_a\), of dimension
\(2q_a\). Equation (3) concerns the metric operator relative to (2);
it does not set the arithmetic Gram determinant to one.

The rational trace-zero coefficients used below have one further, fixed
arithmetic cost. With \(n_i=1-\alpha_i^2\) the integral relative normal
basis and \(\delta^2=-23\), the columns of
\(\alpha_1,3\alpha_1^2-2\) in
\((n_1-n_2,n_2-n_3)\) are

\[
 \begin{pmatrix}-3&-2\\(\delta-3)/2&-1\end{pmatrix}.
 \tag{4}
\]

Its determinant is \(\delta\). This sublattice has additive index 23
in \(\Lambda_1\), supported at 23. It is not silently identified
with the full saturated character lattice. The growing section family in
the geometry note uses the full \(\Lambda_a\) through integral trace
descent; (1) and (4) describe different arithmetic costs.

## 3. Actual sections in one common line bundle

Let \(L\) be the splitting field of \(x^3-x-1\), with roots
\(\alpha_1,\alpha_2,\alpha_3\), and let

\[
 E:y^2=x^3-x,\qquad
 B=E\times\operatorname{Res}_{K/\mathbb Q}E_K.
\]

Over \(L\), write \(B_L=E^4\), with factors \(0,1,2,3\).
Write \(\Theta_j=\{P_j=O\}\), \(\Delta_i=\{P_0=P_i\}\),
and \(D_i=\Delta_i-\Theta_0-\Theta_i\). For
\(L_i=\mathcal O(2\Theta+D_i)\), take the canonical section
\(s_i\) of the effective divisor

\[
 \Theta_0+\Theta_i+\Delta_i+2\sum_{j\ne0,i}\Theta_j.
\]

Set

\[
 S=s_1s_2s_3,\quad M=L_1L_2L_3,\quad N=M^2,\quad H=S^2.
\]

Then \(H\in H^0(B,N)\), and the three coupled sections

\[
                 F_i=S^2x(P_0-P_i)\in H^0(B_L,N)
 \tag{5}
\]

are regular because their double diagonal poles are cancelled by \(S^2\).
They belong to one common bundle. This is necessary: for \(i\ne j\),
\(H^0(L_i^nL_j^{-n})=0\); the difference class has degree \(-2n\)
on an explicit elliptic curve, whereas effective divisors on an abelian
variety are nef.

Let \(t=-x/y\), let \(\mathcal F_E\) be the integral formal group,
and put

\[
 d_i=\mathcal F_E(t_0,-t_i),\qquad
 X(t)=t^2x(t)=\frac{1+\sqrt{1+4t^4}}2\in\mathbb Z[[t]].
\]

In the divisor frame the entire local coefficient of (5) is

\[
 f_i(\mathbf t)=t_0^6(t_1t_2t_3)^{10}
                \prod_{h\ne i}d_h^2\,X(d_i).
 \tag{6}
\]

Its initial degree is 40. For \(|\nu|=a\), the entire row of
\(\prod_iF_i^{\nu_i}\) is

\[
 t_0^{6a}\prod_i t_i^{10a}
       \prod_i d_i^{2(a-\nu_i)}X(d_i)^{\nu_i}.
 \tag{7}
\]

At degree \(40a\), the coefficient matrix selected by
\((6a;12a-2\nu_1,12a-2\nu_2,12a-2\nu_3)\) is exactly the
identity. Its leading coefficients have total absolute sum at most
\(16^a\). This proves growing primitive rank and a size bound, and
also proves why this unmodified family has no forced prime divisibility.

## 4. The Frobenius difference and its exact rows

Take

\[
 V=(\beta_{ij}),\quad
 \beta_{i1}=\alpha_i,\quad \beta_{i2}=3\alpha_i^2-2,\qquad
 T_j=\sum_i\beta_{ij}F_i.
 \tag{8}
\]

The sections \(T_j\) descend to \(B/\mathbb Q\). The two
coefficients form the integral trace-zero basis of \(\mathcal O_K\).
The three two-minors of \(V\) are \(-\delta,\delta,-\delta\);
hence \(V\) spans the augmentation space at every prime below.

Fix \(p\equiv1\pmod4\) and its actual Gaussian CM Frobenius
\(\pi\), with \(\pi\bar\pi=p\). The rigidified isomorphism
\(\Phi_\pi:[\pi]^*N\simeq N^p\) gives actual sections

\[
             C_{p,j}=\Phi_\pi([\pi]^*T_j)-T_j^p.
 \tag{9}
\]

For a completely specified formal formula, put

\[
 \varphi_\pi(t)=[\pi](t),\qquad
 \psi_\pi(Z)=\pi\prod_{\{Q,-Q\}\subset E[\pi]\setminus\{O\}}
                    (Z-x(Q)),\qquad
 \mu_\pi(t)=\frac{\psi_\pi(x(t))t^p}{\varphi_\pi(t)},
\]

and

\[
 u_\pi(\mathbf t)=\mu_\pi(t_0)^6
       \prod_i\mu_\pi(t_i)^{10}\prod_i\mu_\pi(d_i)^2.
\]

Then the exact coefficient series in the same arithmetic frame is

\[
 c_{p,j}(\mathbf t)=
 u_\pi(\mathbf t)\sum_i\beta_{ij}
       f_i(\varphi_\pi(t_0),\ldots,\varphi_\pi(t_3))
       -\left(\sum_i\beta_{ij}f_i(\mathbf t)\right)^p.
 \tag{10}
\]

The geometry note proves
\(\mu_\pi\in\mathbb Z[i][[t]]\), \(\mu_\pi(0)=1\),
\(u_\pi\equiv1\pmod\pi\), and
\(\varphi_\pi(t)\equiv t^p\pmod\pi\).
Thus all displayed split-coordinate coefficients are in
\(\mathcal O_{L(i)}\), with no denominator clearing.

For reference, the first missing valuation estimate already occurs in
the following nine-by-two matrix. Let \(m_i=(6;10,12,12)\), with
the 10 in position \(i\). Extract the three triples of coefficients
at \(m_i\), \(pm_i-(p-1)e_0\), and \(pm_i\). The resulting
\(A_p\) has blocks

\[
 \boxed{\pi^{40}V,\qquad 6\pi V\pmod{\pi^2},\qquad
                         (I-P_g)V\pmod\pi.}
 \tag{11}
\]

Here \(g\) is cubic Frobenius. For the middle block, write
\(\varphi_\pi(t)=t^p+\pi a(t)\pmod{\pi^2}\), with
\(a(t)=t+O(t^2)\). Degree \(39p+1\) forces one linear insertion
into the degree-40 homogeneous part. The selected exponent residues
isolate the factor-0 derivative, whose coefficient is \(6\beta_{ij}\).
Higher terms, the multiplier correction, and \(T_j^p\) occur too late.
Since \(p\ge5\), 6 is a unit. This proves the estimate for every
prime in the stated branch, without a \(p>40\) restriction.

## 5. Scalar theta rows with maximal-minor valuation exactly r(p)

The scalar coupled family is

\[
 G_{p,1}=2T_1C_{p,1},\qquad
 G_{p,2}=T_1C_{p,2}+T_2C_{p,1},\qquad
 G_{p,3}=2T_2C_{p,2},
 \tag{12}
\]

all sections of \(N^{p+1}\). Their exact row formulas are the
products and sums of (6), (8), and (10).

Use the integral linear coordinates \(z=t_0\), \(b_i=t_0-t_i\).
For each ordered pair \((i,l)\in\{1,2,3\}^2\), define

\[
 M_{il}=\prod_{j=1}^3
       b_j^{12(p+1)-2\mathbf1_{j=i}-2p\mathbf1_{j=l}}.
\]

Select nine middle rows \([z^{5p+7}M_{il}]G_{p,k}\), and nine
top rows \([z^{6p+6}M_{il}]G_{p,k}\). Their degrees are
\(39p+41\) and \(40p+40\). This is an explicit
\(18\times3\) scalar theta-jet matrix \(\mathcal S_p\).

Its middle block divided by \(\pi\), modulo \(\pi\), is

\[
 6\bigl(2\beta_{i1}\beta_{l1},
        \beta_{i1}\beta_{l2}+\beta_{i2}\beta_{l1},
        2\beta_{i2}\beta_{l2}\bigr).
 \tag{13}
\]

Its top block modulo \(\pi\) has the same formula without 6,
replacing the second row \(\beta_l\) by
\(((I-P_g)V)_l\). The middle block has rank three; the top block
has ranks zero, two, and three for the three splitting types. Therefore

| Frobenius | Smith exponents of \(\mathcal S_p\) | \(v_{\mathfrak q}I_3(\mathcal S_p)\) |
|---|---|---|
| identity | \((1,1,1)\) | 3 |
| transposition | \((0,0,1)\) | 1 |
| three-cycle | \((0,0,0)\) | 0 |

The valuation is normalized by \(v_{\mathfrak q}(\pi)=1\).
The scalar-row note proves (13), including the uniqueness of the selected
ordered-pair monomials and the integral coordinate change.

There is also a vector-valued version built directly from (11):
\(\left(\begin{smallmatrix}2a_1&a_2&0\\0&a_1&2a_2\end{smallmatrix}\right)\).
It is the jet matrix of \((2C_1,0),(C_2,C_1),(0,2C_2)\).
Its additional low rows control every other finite prime, giving

\[
 I_3(\mathcal R_p)=(4)(\pi)^{r(p)}\mathfrak b_p,
 \qquad \mathfrak b_p\mid(\delta).
 \tag{14}
\]

Thus the fixed bad-prime cost is explicit rather than hidden in a
normalization. Equation (14) is asserted for this vector-valued matrix;
the scalar matrix has the exact local valuation in the table.

## 6. Absolute size and denominators of the same scalar rows

Use the canonical rigidified metric on \(N\). The map
\(\Phi_\pi\) is an isometry: both curvature forms equal \(p\)
times that of \(N\), and their metric ratio is constant on the compact
torus, equal to one by rigidification. Choose
\(B_0\ge\max(1,\|T_1\|_\sup,\|T_2\|_\sup)\), uniformly
over the finitely many embeddings. Then

\[
 \|C_{p,j}\|_\sup\le2B_0^p,\qquad
                  \|G_{p,k}\|_\sup\le4B_0^{p+1}.
 \tag{15}
\]

Choose a fixed closed polydisc \(|z|,|b_i|\le\rho\le1\) in the
same algebraic chart, and let \(c>0\) be the minimum norm of the
chosen frame of \(N\). Set

\[
           C_s=4B_0\max(1,c^{-1})\rho^{-40}.
\]

Cauchy's estimate in this very frame gives, at every embedding,

\[
 |(\mathcal S_p)_{ij}|\le C_s^{p+1},\qquad
 \boxed{|\det(\mathcal S_p)_I|\le6C_s^{3(p+1)}}.
 \tag{16}
\]

Every entry and minor is an algebraic integer. These constants are fixed
geometric constants, defined independently of \(p\) and its splitting
type. No cancellation in a prime sum is used to bound them.

The change from \(\mathbf t\) to \((z,\mathbf b)\) is unimodular
over \(\mathbb Z\), so introduces no arithmetic denominator. It is
not an isometry. The factorial metric is transported by its symmetric
power; the scalar-row note records its explicit operator bound. Raw minor
bounds (16) do not declare the chosen coefficient basis orthonormal.
The projector index (1) and the fixed trace-zero index (4) remain separate.

## 7. One growing global theta family: rank, divisibility, and size

For an integer \(m\ge6\), let
\(\mathcal P_m=\{p<m:p\text{ prime},\ p\equiv1\pmod4\}\),
and put \(k=3\#\mathcal P_m\). Define scalar sections in one bundle:

\[
                  Z_{p,j}=H^{m-p-1}G_{p,j}\in H^0(B,N^m).
 \tag{17}
\]

Let \(\mathcal A_m\) be their full Taylor coefficient matrix through
degree \(42m\), in the same \((z,\mathbf b)\) chart. It has
\(\binom{42m+4}{4}\) rows and \(k\) columns, all integral over
\(J=L(i)\).

**Rank.** The initial order of \(H\) is 42. The initial order of each
triple (12) is 80, with leading polynomials
\(2\pi^{40}(P_1^2,P_1P_2,P_2^2)\), where \(P_j\) is the
degree-40 part of \(T_j\). These three polynomials are independent:
the primitive symmetric-power injection (7) identifies them with the
independent quadratics in two independent linear forms. Thus the initial
order of the \(p\)-triple in (17) is

\[
                     42m-42p+38.
 \tag{18}
\]

These orders are distinct for distinct \(p\), and all are below
\(42m\). In any linear relation the nonzero triple of lowest order
cannot cancel; removing it and repeating proves full column rank \(k\).
This proves rank for the finite jet matrix itself, not just for abstract
global sections.

**Divisibility.** At \(\mathfrak q\mid\pi_p\), the reduction of
the \(p\)-triple has rank at most \(3-r(p)\) as entire formal
series. Multiplication by \(H^{m-p-1}\) cannot increase that rank.
The other \(k-3\) columns contribute at most their number, so the
full matrix has rank at most \(k-r(p)\) modulo \(\mathfrak q\).
Smith form therefore proves

\[
           I_k(\mathcal A_m)\subseteq
                \prod_{p\in\mathcal P_m}(\pi_p)^{r(p)}.
 \tag{19}
\]

This is a lower divisibility bound; equality is not asserted because
different prime blocks can produce additional dependencies.

**Absolute size.** Put
\(D=\max(1,B_0,\|H\|_\sup)\), uniformly over embeddings, and
\(C_*=4D\max(1,c^{-1})\rho^{-42}\). Then
\(\|Z_{p,j}\|_\sup\le4D^m\), so every coefficient of
\(\mathcal A_m\) has absolute value at most \(C_*^m\).
Hadamard bounds every maximal minor by

\[
              \boxed{|\Delta|\le k^{k/2}C_*^{mk}}.
 \tag{20}
\]

There is also a bound in the original degree-wise factorial metric on the
truncated target, expressed in the original \(\mathbf t\) coordinates.
The unimodular substitution to \((z,\mathbf b)\), and its inverse,
have operator norm at most \(\sqrt7\). Thus their degree-\(r\)
symmetric powers have norm at most \(7^{r/2}\). With
\(d_m=\binom{42m+4}{4}\), the squared Gram determinant of the same
arithmetic columns consequently satisfies

\[
 \det\bigl(\mathcal A_m^*G_{\mathrm{fact}}\mathcal A_m\bigr)
       \le\left(7^{42m}d_m C_*^{2m}\right)^k.
 \tag{20a}
\]

Here \(G_{\mathrm{fact}}\) is the transported target Gram matrix,
not an assertion that the coefficient basis is orthonormal. When a source
\(\Lambda_a\) is used, its reference Gram factors remain those in (2).

Since \([J:\mathbb Q]=12\) and \([J:\mathbb Q(i)]=6\), (19)
and any nonzero minor in (20) give the same-family global inequality

\[
 \boxed{
 6\sum_{p\in\mathcal P_m}r(p)\log p
 \ \le\ \log N_{J/\mathbb Q}I_k(\mathcal A_m)
 \ \le\ 12mk\log C_*+6k\log k.}
 \tag{21}
\]

This is an unconditional absolute size bound for an actual global theta
determinant ideal. It neither assumes the target prime cancellation nor
merely renames the target prime sum as a determinant. Its present upper
budget is nevertheless too large, and its lower bound is unweighted.

## 8. Precise obstructions and the next construction

Scalar jets along factor 0 alone kill the nontrivial geometric \(C_3\)
characters. Keeping the transverse variables in (6) avoids that rank-zero
obstruction. The primitive first jets in (7), on the other hand, have a
unit minor and cannot by themselves yield prime divisibility.

For the commutator (10), every row below degree \(40p\) reduces to zero
for every splitting type. Thus a fixed truncation cannot distinguish
unbounded primes. The middle row measures the first valuation; the top row
retains the Frobenius difference. Dividing the associated graded action by
\(\pi^r\) does not assemble an integral full-jet map: the degree-\(p\)
coefficient of \([\pi](t)/\pi\) is nonintegral. An integral
linearizing coordinate \(h=t+\cdots\) would give
\(\bar h(t^p)=0\) modulo \(\pi\), a contradiction.

The next issue is specifically the **weighted multiplicity and its size
cost**. Taking independent copies of the \(p\)-matrix \(n-p\) times
does force \((n-p)r(p)\), but the proved size budget is proportional to
\(\sum_{p<n}(n-p)(p+1)\), before any sharp main-term calculation.
The present results do not turn this into the required matched estimate.

A concrete next map is multiplication by the coupled columns in a shared
graded section algebra. For example, with an explicitly chosen primitive
multiplier sublattice \(Q_{m-p-1}\subset H^0(N^{m-p-1})\), consider

\[
 \bigoplus_{p<m}Q_{m-p-1}^{\oplus3}\longrightarrow H^0(N^m),\qquad
 (q_{p,j})\longmapsto\sum_{p,j}q_{p,j}G_{p,j}.
 \tag{22}
\]

The rows are exactly the convolutions of (7) and (12). The full saturated
character lattices \(\Lambda_a\), or specified primitive sublattices
of them, provide integral candidate multipliers with the metric and index
already recorded in (1)--(3). At a selected prime the local relations of
its three columns persist for each multiplier. To obtain a useful global
minor, one must prove how many of those columns remain independent and
how much of the local defect survives after relations are removed.

There is already a precise reason not to assume full rank for unrestricted
multiplier spaces. The scalar columns satisfy the exact relation

\[
             T_2^2G_{p,1}-2T_1T_2G_{p,2}+T_1^2G_{p,3}=0.
 \tag{23}
\]

The coefficients are actual sections of \(N^2\). Therefore the full
multiplication map (22) has a nonzero kernel as soon as its multiplier
space contains these coefficients times a common section, in particular
for the full \(H^0(N^{m-p-1})\) when \(m\ge p+3\).
For the vector-valued version, the corresponding relation is
\(C_2^2(2C_1,0)-2C_1C_2(C_2,C_1)+C_1^2(0,2C_2)=0\).

The next construction must quotient by these explicit multiplication
relations, track arithmetic saturation, and then prove a rank and norm
estimate for that same quotient. Counting all multiplier columns as
independent would be a provable error. Nothing here establishes the
required weighted multiplicities after that quotient, the missing
\(p\equiv3\pmod4\) branch, or the final matched main term.

## Verification and attribution

The companion checks verify exact algebraic identities, orbit lattices,
selected monomial positions, and finite-dimensional Smith models. Their
recorded output is in [coupled-theta-checks.txt](coupled-theta-checks.txt).
They perform no prime sweep. The all-degree, CM integrality, and analytic
size arguments are written proofs, not a new Lean formalization.

Standard background on divisor classes and polarizations is attributed to
[Milne, Abelian Varieties](https://www.jmilne.org/math/CourseNotes/AV.pdf).
The canonical cubical metric is discussed in
[Künnemann, §5](https://www.numdam.org/item/CM_1995__99_2_109_0.pdf).
The specific rows, rank calculations, lattice costs, and bounds used above
are proved in this continuation and its companions.
