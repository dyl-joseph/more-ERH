# The saturated character lattice and the scalar-axis jet obstruction

**1 December 2026.** This note verifies the character-space refinement proposed
after commit `73968f7` and records the rank obstruction that an actual theta row
map must avoid. The arithmetic lattice is kept throughout; an orthonormal
character basis is never declared integral. These are finite algebraic results,
with no prime-distribution or RH assumption.

## 1. The precise character module

Let \(F=\mathbb Q(\sqrt{-23})\), let
\(M_a=\operatorname{Sym}^a(\mathcal O_F^3)\), and let \(R\) cyclically
permute the three coordinate vectors. Write

\[
 N_a=\binom{a+2}{2},\qquad
 \epsilon_a=\begin{cases}1&3\mid a,\\0&3\nmid a,\end{cases}
 \qquad q_a=\frac{N_a-\epsilon_a}{3}.
\]

Use the ordinary symmetric monomials \(m_\nu\), \(|\nu|=a\), as the
arithmetic basis. In the tensor-induced reference Hermitian norm used in
[global-metric-transport.md](global-metric-transport.md), this basis is
orthogonal with

\[
 \|m_\nu\|_0^2=w_\nu:=\frac{\nu_1!\nu_2!\nu_3!}{a!}.
 \tag{1}
\]

This convention identifies \(m_\nu\) with the averaged symmetric tensor.
The displayed factorials remain part of the metric; changing to normalized
monomials would change the arithmetic coordinate lattice.

Over characteristic zero define

\[
 C=1+R+R^2,\qquad W_a=\ker C,\qquad
 \Lambda_a=W_a\cap M_a=\ker(C:M_a\longrightarrow M_a).
 \tag{2}
\]

After adjoining a primitive cube root of unity, \(W_a\) is exactly the
sum of the two nontrivial character spaces. Definition (2) needs no such
extension. It is defined over \(F\), indeed over \(\mathbb Q\).

### Proposition 1: an integral basis and the exact projector cost

The monomial permutation has \(q_a\) orbits of size three and
\(\epsilon_a\) fixed monomials. On each size-three orbit write its basis
as \(m_0,m_1,m_2\), with \(Rm_i=m_{i+1}\). Then

\[
 b_1=m_0-m_1,\qquad b_2=m_1-m_2
 \tag{3}
\]

give a basis of its part of \(\Lambda_a\). In particular,

\[
 \operatorname{rank}_{\mathcal O_F}\Lambda_a=2q_a,
 \qquad
 \operatorname{rank}_{\mathcal O_F}M_a^{C_3}=q_a+\epsilon_a.
 \tag{4}
\]

The lattice \(\Lambda_a\) is saturated in \(M_a\). The rational
projector

\[
 e_W=1-\frac C3=\frac{2-R-R^2}{3}
 \tag{5}
\]

satisfies

\[
 \Lambda_a\subseteq e_WM_a\subseteq\tfrac13\Lambda_a,
 \qquad
 e_WM_a/\Lambda_a\simeq(\mathcal O_F/3\mathcal O_F)^{q_a}.
 \tag{6}
\]

Thus the additive index is \(9^{q_a}\); the projector introduces no
denominator outside 3. At each of the two primes of \(F\) above 3 the
quotient has length \(q_a\). If \(q_a>0\), the denominator 3 is genuine.

**Proof.** A monomial is fixed precisely when its three exponents are equal.
All other orbits have size three. On such an orbit, \(C\) sends a
coefficient vector to its coordinate sum times \(m_0+m_1+m_2\), so its
kernel has exactly the basis (3). On a fixed monomial, \(C\) is
multiplication by 3 and has zero kernel. The quotient by this kernel is
torsion-free, which proves saturation directly.

In the basis (3),

\[
 e_Wm_0=\frac{2b_1+b_2}{3},\qquad
 e_Wm_1=\frac{-b_1+b_2}{3},\qquad
 e_Wm_2=\frac{-b_1-2b_2}{3}.
\]

Their differences generate \(\mathcal O_Fb_1+\mathcal O_Fb_2\), and
their common class has annihilator \(3\mathcal O_F\). This proves (6).
The first two projected vectors form a basis of \(e_WM\) on that orbit
whose change-of-basis determinant relative to (3) is \(1/3\).
Finally, \(|\mathcal O_F/3\mathcal O_F|=9\). Writing
\(\omega=(1+\sqrt{-23})/2\), its equation
\(\omega^2-\omega+6=0\) has distinct roots 0 and 1 modulo 3, giving
the two stated local lengths. ∎

On a size-three orbit the three values \(w_\nu\) in (1) agree. Thus
the reference Gram block of (3) is exactly

\[
 w_\nu\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
 \tag{7}
\]

Consequently the full reference Gram determinant of the saturated basis is

\[
 \det G_{0,\Lambda_a}=3^{q_a}\prod_{\mathcal O}w_{\mathcal O}^{2},
 \tag{8}
\]

where the product runs over size-three monomial orbits. In particular,
determinant one for a metric *operator* on \(W_a\) does not make the
arithmetic Gram determinant in (8) equal to one.

## 2. The user's determinant-one restriction is valid

Let \(U\) be the cyclic embedding matrix from
[global-frame-determinants.md](global-frame-determinants.md), and set
\(H=U^*U\). The circulant matrix \(U\) commutes with \(R\). In the
selected embedding it is Hermitian and satisfies \(U^TU=I\). Hence

\[
 H=U^2,\qquad \overline U=U^{-1},\qquad
 \overline H=H^{-1},\qquad HR=RH.
 \tag{9}
\]

The same operator identities hold on \(\operatorname{Sym}^a\), with
the induced Hermitian metric and the real reference factorial Gram matrix.
Write \(H_a=\operatorname{Sym}^a H\). The space \(W_a\) is invariant
under \(H_a\) and under coordinatewise complex conjugation.

**Proposition 2.** Relative to the reference metric (1),

\[
                  \det(H_a|W_a)=1.
 \tag{10}
\]

**Proof.** If \(H_av=\lambda v\) with \(v\in W_a\), positivity gives
\(\lambda>0\). Conjugating and using (9) yields
\(H_a^{-1}\overline v=\lambda\overline v\), so
\(H_a\overline v=\lambda^{-1}\overline v\). Thus eigenvalues on
\(W_a\), with multiplicity, pair with their reciprocals. Their product
is one. Equivalently, in the real basis (3), conjugation sends the
restricted operator to its inverse; its positive determinant is therefore
its own reciprocal. ∎

The arithmetic meaning is
\(\det G_{H,\Lambda_a}=\det G_{0,\Lambda_a}\), with the common
value (8). The codimension estimate from the earlier note now legitimately
applies *inside this particular \(W_a\)*, of dimension \(2q_a\), with
spectral parameter at most \(a\log9\). This removes the earlier ambient
determinant uncertainty for this subspace. It says nothing by itself about
the rank of a theta section-to-jet map.

## 3. All scalar jets along factor 0 kill the nontrivial characters

Before applying the rank obstruction, the difference between geometric labels
and descended arithmetic coefficients must be fixed.

### Integral trace descent of a cyclic section family

Suppose a common line bundle is defined over \(F\), and three integral
sections \(F_0,F_1,F_2\) over \(L\) are independent and satisfy
\(\tau F_i=F_{i+1}\), with \(\operatorname{Gal}(L/F)=\langle\tau\rangle\).
The Galois action here includes its action on coefficients. Let \(n_j\)
be the integral self-dual normal basis from the earlier frame note, indexed
so that \(\tau n_j=n_{j+1}\). Define actual descended sections

\[
 s_j=\operatorname{Tr}_{L/F}(n_jF_0)
     =\sum_{i=0}^2\tau^i(n_j)F_i
     =\sum_{i=0}^2n_{j+i}F_i.
 \tag{11}
\]

Then

\[
 \left(\bigoplus_i\mathcal O_LF_i\right)^{\operatorname{Gal}(L/F)}
       =\bigoplus_j\mathcal O_Fs_j.
 \tag{12}
\]

The coefficient matrix \(V=(n_{j+i})_{i,j}\) obeys
\(V^TV=I\) and \(\det V=\pm1\). It differs from the earlier \(U\)
only by row ordering, so \(V^*V=H\). In particular, both \(V\) and
\(V^{-1}\) have integral entries. Trace descent in (11) introduces no
denominator at 3 or 23.

To prove (12), an invariant \(\sum_i a_iF_i\) has
\(a_i=\tau^i(a_0)\). Expand \(a_0\) in the \(\mathcal O_F\)-basis
\((n_j)\) of \(\mathcal O_L\). This gives exactly (11)--(12).
The inverse matrix identity also proves that the base change of the right
side to \(\mathcal O_L\) is the entire labelled section lattice on the
left, before taking invariants.

Consequently the actual degree-\(a\) arithmetic coefficient module is
\(\operatorname{Sym}^a(\bigoplus_j\mathcal O_Fs_j)\). After extension
to \(\mathcal O_L\), its conversion to labelled monomials in the
\(F_i\) is \(\operatorname{Sym}^a V\), an integral invertible matrix.
If a jet selection has the identity matrix on those labelled monomials,
the same selection has matrix \(\operatorname{Sym}^a V\) on the
descended monomials, and still has unit determinant. A primitive jet-rank
statement therefore survives this descent. This assertion presupposes an
actual integral jet map; it does not construct one from the frame alone.

There is also a distinct *geometric* cyclic action that permutes the factors
and fixes coefficients in \(L\). On a cyclic section family it sends
\(F_i\mapsto F_{i+1}\), and (11) gives \(s_j\mapsto s_{j-1}\).
Since this geometric action commutes with the semilinear Galois action,
it descends over \(F\). Its norm operator remains \(1+R+R^2\), so
the saturated character lattice in (2)--(8) is the correct one for these
descended coefficients. The untraced symbols \(F_i\) with arbitrarily
chosen \(\mathcal O_F\)-coefficients are not themselves a descended
arithmetic basis.

All assertions here can be made away from the bad prime 2 of the elliptic
curve. The extension \(L/F\) is unramified, with the explicit integral
normal basis already proved. The relative trace step imposes no new fixed
23 denominator; it must not be confused with a separate descent from
\(F\) to \(\mathbb Q\).

### The detector's rational trace-zero lattice has a fixed index at 23

The two rationally descended sections used in
[coupled-theta-minors.md](coupled-theta-minors.md) use the coefficients
\(b_1=\alpha_1\), \(b_2=3\alpha_1^2-2\) in the trace-zero part of
\(\mathcal O_K\). They are not literally an integral basis of the full
\(\mathcal O_F\)-lattice \(\Lambda_1\subset\mathcal O_L\).
Their exact index is easy to compute.

Fix

\[
 \delta=(\alpha_1-\alpha_2)(\alpha_1-\alpha_3)(\alpha_2-\alpha_3),
 \qquad \delta^2=-23,
\]

and use \(\tau(\alpha_i)=\alpha_{i+1}\). The normal-basis
coordinates \(c_i=\operatorname{Tr}_{L/F}(\alpha_1n_i)\) satisfy

\[
 c_1=-3,\qquad c_2+c_3=3,\qquad c_2-c_3=\delta.
\]

The first equality uses \(\alpha_i n_i=-1\). The second uses
\(\sum n_i=1\) and \(\operatorname{Tr}_{L/F}(\alpha_1)=0\).
For the third, expand the two cyclic sums and the displayed Vandermonde
product; their difference is \(\delta\). Also
\(b_2=1-3n_1=-2n_1+n_2+n_3\). In the saturated basis
\((n_1-n_2,n_2-n_3)\), the two coefficient columns are therefore

\[
 \boxed{
 \begin{pmatrix}
  -3&-2\\[2pt]
  (\delta-3)/2&-1
 \end{pmatrix},\qquad \det=\delta.}
 \tag{12a}
\]

All entries belong to \(\mathcal O_F\). Consequently

\[
 \Lambda_1/(\mathcal O_Fb_1+\mathcal O_Fb_2)
       \simeq\mathcal O_F/(\delta),
 \qquad
 [\Lambda_1:\mathcal O_Fb_1+\mathcal O_Fb_2]=23.
 \tag{12b}
\]

For the asserted cyclic quotient, the first row entries \(-3,-2\)
generate the unit ideal, so integral elementary operations reduce (12a)
to \(\operatorname{diag}(1,\delta)\). Reversing the cyclic ordering
changes the sign of \(\delta\) but not its ideal or the index.

Equivalently, the split embedding matrix of these two coefficients has
maximal-minor ideal \((\delta)\), whereas the full normal-basis change
has unit determinant. This fixed loss is supported only above 23 and is
a unit at all ordinary primes used in the detector. It is distinct from
the projector's denominator 3 in (5)--(6). The growing symmetric-power
construction uses the full saturated \(\Lambda_a\) already specified;
one must not silently replace it with symmetric powers of this index-23
rank-two sublattice.

Work over a splitting field, where the proposed abelian variety is
\(E_0\times E_1\times E_2\times E_3\). The cyclic group fixes
\(E_0\) and permutes the other three factors. Let

\[
 C_0=E_0\times\{O\}\times\{O\}\times\{O\}.
\]

This subvariety is fixed pointwise. Use equivariant rigidifications when
identifying the restrictions of the label-permuted line bundles to
\(C_0\). Equivalently, in a local formal calculation use parameters
\(t_0,t_1,t_2,t_3\) with \(R\) fixing \(t_0\) and cyclically
permuting the others, and a trivially linearized coefficient line.

### Proposition 3: the factor-0 scalar jet obstruction

Let \(J\) be a torsion-free scalar jet module on \(C_0\), of any finite
order, carrying this trivial \(C_3\)-action. Every equivariant map

\[
                   T:M_a\longrightarrow J
\]

vanishes on \(\Lambda_a\). The same conclusion holds on \(W_a\)
over characteristic zero. All positive-size minors of the restricted map
are therefore zero.

**Proof.** For \(v\in\ker C\), equivariance gives
\(0=T(Cv)=3T(v)\). Torsion-freeness of \(J\) implies \(T(v)=0\).
For an explicit orbit family of functions \(s_i=R^is_0\), restriction
to \(C_0\) makes their scalar functions identical; every coefficient
\([t_0^r](s_0-s_1)|_{t_1=t_2=t_3=0}\) is zero, for every \(r\).
The same proof applies to monomial orbit differences (3). ∎

This obstruction requires the stated equivariance and trivial scalar
target. Retaining three labelled target copies gives a permutation target
and avoids the rank-zero statement, but it does not by itself produce a
coupling: on an orbit of sections with a common scalar restriction \(f\),
that labelled restriction is just \(f\) times the identity on the label
module. Similarly, inserting additional Galois trace coefficients changes
the coefficient module; it must be analyzed as a different map, not as a
counterexample to this proposition.

The integral argument is stronger than an argument made only after
reduction modulo primes. At characteristic 3, a nonsaturated modular
character decomposition can create apparent invariant vectors; it does
not change the characteristic-zero zero map proved above.

## 4. The first possible escape is transverse, with a rank constraint

Formal transverse jets have nontrivial characters. For each fixed axis
order \(r\ge0\), the coefficient target

\[
 t_0^r\operatorname{span}\{t_1,t_2,t_3\}
\]

is the rank-three permutation module, with its rank-two augmentation
submodule spanned by

\[
        t_0^r(t_1-t_2),\qquad t_0^r(t_2-t_3).
 \tag{13}
\]

Thus transverse degree one is the first *representation-theoretically*
possible scalar-jet target for a nontrivial character. Actual theta
sections may vanish to higher order; (13) asserts availability of a target,
not surjectivity of the section map.

For a single axis order, an equivariant map from \(W_a\), of dimension
\(2q_a\), into the target (13) has rank at most two. If all axis orders
\(0\le r\le R_0\) are included but transverse degree remains one,
its rank is at most \(2(R_0+1)\). In particular, injectivity on \(W_a\)
requires \(R_0+1\ge q_a\). This is a necessary rank condition, not a
proof that enough independent jets exist.

More generally, for transverse homogeneous degree \(j\), the nontrivial
target has dimension \(2q_j\) per axis-order channel. Its saturated
arithmetic basis is again given by the differences (3), with the appropriate
factorial metric (1). Integral coefficient extraction
\([t_0^r t^\nu]\) does not divide by a factorial; if one instead uses
unnormalized derivatives, the conversion factors must be retained.

For example, three distinct monomials forming a cyclic orbit give a
primitive formal rank-two map by the two differences (3): in those three
coefficient rows the matrix is

\[
 \begin{pmatrix}1&0\\-1&1\\0&-1\end{pmatrix},
 \tag{14}
\]

whose maximal minors generate the unit ideal. A section construction whose
leading jets contain such an orbit proves a genuine rank statement with
no denominator 3. Whether its later Frobenius comparison forces the required
prime divisibility is a separate question. The geometric row construction
must supply those sections and identify their leading coefficients; formal
target dimensions alone do not do so.

## Verification

Run `python -B research/coupled-theta-character-lattice-check.py`.
The script checks the orbit lattice, the projector index, and the factorial
Gram determinant in representative finite degrees, together with the exact
rank-zero and primitive rank-two coefficient matrices. The formulas and
proofs above hold for every degree. These are algebraic convention checks,
not a prime or zero survey and not a Lean formalization.
