# Independent reconstruction of the lifted-Frobenius statement

Receipt: **2026-11-27 UTC**, by a statement-only message from the coordinator. Reconstruction recorded at **2026-11-27T23:41:47Z** (2026-11-28 Europe/Berlin). Worker: `/root/independent_singular`, GPT-6 Astra Pro; effort is not exposed. This is an independent **same-model** reconstruction, not a distinct-model check.

Before writing this record I had not opened `frobenius_revision.tex`, another worker's proof of the new statement, or the relevant proof in Berthelot's 2010 paper. Previously read material included the ordinary-characteristic-p statement packet, the old chapter's cusp and counterexample proofs, and the sources identified in `singular_literature.tsv`. Those contained no proof of this new lifted-Frobenius statement.

## Statement received

S has a nilpotent quasi-coherent ideal a containing p, S_0=V(a), and sigma:S -> S lifts the absolute Frobenius of S_0. The scheme X is smooth over S. A map Phi:X -> X_1=X times_(S,sigma) S lifts the relative Frobenius of X_0/S_0. Write X_i=X times_(S,sigma^i) S and Phi_i:X_i -> X_(i+1) for its twists. The claim is equivalence between ordinary quasi-coherent infinitesimal crystals on X/S and systems of arbitrary quasi-coherent M_i on X_i with Phi_i^*M_(i+1)~=M_i, with value M_0 on X. Both small and big ordinary infinitesimal sites allow every classical nilpotent test.

## 1. The lifted Frobenius maps are finite faithfully flat

The reduction of Phi modulo a is the relative Frobenius of a smooth characteristic-p scheme. It is finite locally free and universally homeomorphic. A nilpotent thickening of an affine scheme is affine; hence finiteness of a morphism can be lifted through a nilpotent ideal once its reduction is finite. More explicitly, over a target affine open, source affineness follows from this fact, and a finite generating set of B/aB over A/aA lifts to generators of B over A: the quotient by their A-span equals its product by a, and iterating gives zero because a is nilpotent.

Here is the coefficient-free flatness argument, including the step that a nilpotent reduction alone would not suffice to prove. Locally write the base as R, the target as an R-flat algebra A, and the source as an R-flat algebra B. R-flatness of A and B follows from smoothness of X_i/S; it does not require sigma to be flat. The algebra B/aB is locally free over A/aA. After localizing the target so that it is free of rank r, lift its basis to a surjection A^r -> B. Because A is R-flat, a free R-resolution of R/a becomes an A-flat resolution of A/aA. Therefore

    Tor_j^A(B,A/aA) = Tor_j^R(B,R/a) = 0  for j>0.

For the kernel K of A^r -> B this gives K/aK=0. Nilpotence then gives K=0. Thus B is free of rank r over A on these opens. Surjectivity follows from the underlying topological map of the reduction, so Phi is finite faithfully flat. The same holds for every twist and every finite composite. This proof works over a non-Noetherian base and with no finite-generation condition on the objects later descended.

## 2. A contraction estimate on the ordinary diagonal

Work in affine charts; all assertions concern finite neighbourhoods of the small diagonal and consequently glue in the nonseparated case. Let J_i denote the diagonal ideal for X_i/S. The defining lifting property gives

    (Phi_i times Phi_i)^*J_(i+1) subset J_i^p + a J_i.

To check this in mixed characteristic, modulo a each pulled-back function from X_(i+1) is a finite sum of base coefficients times p-th powers. For a function x on X_i, the difference between its p-th powers on the two factors lies in J_i^p+pJ_i: expand (x+d)^p-x^p, use that every intermediate binomial coefficient is divisible by p, and d lies in J_i. An error term in a O_(X_i) contributes aJ_i, since both projections are over S. As p lies in a, this proves the displayed containment. It is important here that one does not replace the mixed-characteristic binomial expansion by the characteristic-p identity.

Let Psi_(i,n)=Phi_(i+n-1)...Phi_i:X_i -> X_(i+n), and let K_(i,n) be the ideal defining its kernel pair inside X_i times_S X_i. Thus K_(i,n) is the pullback of J_(i+n). Since p>=2, the preceding estimate gives

    K_(i,n) subset J_i (J_i+a)^n.

This follows by induction: one pullback sends J_(i+1) into J_i(J_i+a), and sends J_(i+1)+a into J_i+a because the morphism is over S. If a^N=0, expansion of the right side shows

    K_(i,n) subset J_i^m whenever n >= m+N-2.

Indeed, its nonzero terms have the form a^j J_i^(n-j+1), with j<=N-1. This deliberately weak linear bound is sufficient; no sharper estimate is required.

## 3. Kernel pairs are cofinal nilpotent neighbourhoods

Each Psi_(i,n) is a universal homeomorphism, because its reduction modulo a is one and nilpotent thickenings do not change the universal topological assertion. The diagonal of its kernel pair is therefore a surjective closed immersion. Its ideal is locally finitely generated: Psi_(i,n) is finite locally free, hence of finite presentation, and the diagonal is of finite presentation. Every generator is nilpotent, so a finite generating set gives a common nilpotence exponent without a Noetherian assumption. Equivalently, for fixed i,n, locally some power of J_i lies in K_(i,n).

Together with Section 2, this proves that the kernel-pair neighbourhoods and the ordinary powers of the diagonal ideal are cofinal in both directions. The same argument works on any fixed finite Cartesian power, using the ideal generated by pairwise differences. All bounds may be taken locally, which is enough for arbitrary non-quasi-compact smooth schemes and the chapter's local diagonal convention.

## 4. Stratifications and divided modules

Given a divided system (M_i), the iterated transition identifies M_0 with Psi_(0,n)^* M_n. It therefore gives a canonical descent isomorphism on the kernel pair of Psi_(0,n), with its triple cocycle. These comparisons are compatible as n increases. Cofinality in Section 3 converts them into compatible ordinary stratification isomorphisms on every finite diagonal neighbourhood, with the identity and cocycle required by the definition.

Conversely, restrict a stratification on M_0 to the kernel pair of each Psi_(0,n). Ordinary faithfully flat descent for quasi-coherent modules along the finite faithfully flat map Psi_(0,n) supplies M_n on X_n. The restriction of the descent datum for n+1 to the kernel pair for n agrees with that for n. Full faithfulness of the latter descent equivalence supplies the unique transition isomorphism Phi_n^* M_(n+1)~=M_n compatible with their pullbacks to X. These identifications have the required associativity by uniqueness. Morphisms descend in exactly the same way. The two constructions are quasi-inverse and preserve M_0.

No flatness, finite presentation, or finite generation is assumed for M_n. The descent is ordinary tensor descent, so this is an equivalence of the coefficient categories actually stated.

## 5. Smooth ordinary crystals on every test

For smooth X/S, an arbitrary nilpotent test U -> T with a map U -> X has, Zariski locally on T, a lift T -> X. This is the infinitesimal lifting property of a smooth morphism, used on affine charts. It is valid for every nilpotent ideal, without a Noetherian or finite-presentation condition on T, and for arbitrary U -> X in the big site.

Given a stratified M, pull back M along such a lift. Two lifts agree on U, so their paired map from T factors locally through a sufficiently high finite diagonal neighbourhood. The stratification identifies the two pullbacks, its cocycle supplies the gluing, and the same construction gives the crystal transition maps for every morphism of tests. Conversely a crystal determines the diagonal comparisons; its value on a test with a lift is already the pullback of its value on X. This proves full faithfulness and essential surjectivity directly on both all-tests sites.

Combining Sections 4 and 5 proves the received statement, with E_X=M_0.

## Scope and remaining checks at recording time

* The argument does not require S to be locally Noetherian, sigma to be flat, X to be globally affine or separated, or the coefficients to have finite rank.
* Nilpotence of a, not merely p-power torsion of individual sections without a local uniform exponent, is used in the diagonal contraction argument. If a is only locally nilpotent as an ideal without a nilpotence bound, this proof does not apply as written.
* The formal-smoothness comparison allows every ordinary nilpotent classical test. No divided-power structure is imposed.
* Standard inputs used are finite local freeness of relative Frobenius for smooth characteristic-p schemes, affineness through a nilpotent thickening, and faithfully flat descent for quasi-coherent modules. These inputs have not yet received new exact Stacks locators in this supplementary record.
* Exact comparison with Berthelot's published lifted-Frobenius result and the other worker's snippet remains for the post-recording audit. No unblinded comparison is claimed in this file.

No unresolved mathematical step has been identified in the argument above. The stated standard inputs and the later citation check remain separately visible.
