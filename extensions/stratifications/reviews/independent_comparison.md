# Statement-only re-proof: coherent and flat comparison

Run: STACKS_EXT_01. Worker: /root/independent_comparison.
Model: GPT-6 Astra Pro (same model as root); effort: inherited, not exposed.
Date: 2026-11-27. Reconstruction frozen before opening the manuscript or
any earlier proof/audit/computation. The present report is the frozen record.

## Exposure and permitted inputs

I saw the user task and the clean MAIN_STATEMENT_ONLY_PACKET.md, including
its definitions and assertions. I did not read ours/paper/main.tex,
ROOT_COMPLETE_PROOF_REVIEW.md, any former proof reconstruction, or another
worker's proof. Root sent the bibliographical lead for Stacks Tag 0H75,
which I read directly; it did not supply an argument from the manuscript.

I used Jiang's attached report.tex, in particular Theorem 2.1
(label bigtheorem2), Proposition 6.2 (closedstackequi), Theorem 6.3
(stackequi), and Appendix B. These are derived categories, with derived
pullback. Section 6 and Appendix B have an underived Noetherian base and
finite-type separated schemes/tests. I do not attribute arbitrary tests
or ordinary coherent coefficients to Jiang's statements. I separately
supply these extensions below. Printed page locators are to be filled
from the source build by the root; my first build attempt exposed a missing
pdflatex format and did not produce a PDF.

The exact Stacks statements read include algebra-lemma-limit-complete
(Tag 09B8), algebra-lemma-finite-over-complete-ring (031D),
algebra-lemma-complete-by-sub (090T), algebra-lemma-completion-tensor
(00MA), algebra-lemma-completion-flat (00MB),
algebra-lemma-completion-Noetherian (05GH),
more-algebra-lemma-limit-flat (0912),
more-algebra-proposition-noetherian-naive-completion-is-completion (0922),
more-algebra-lemma-derived-completion-pseudo-coherent (0A06),
more-algebra-lemma-when-derived-completion-is-completion (0EEU),
more-algebra-lemma-check-tor-dimension-modulo-nilpotent (0H75),
dualizing-lemma-complete-and-local (0A6W), and
dualizing-proposition-torsion-complete (0A6X). Statements and their printed
proofs were read, with their actual hypotheses retained.

## Outcome

The two assertions thm:coherent and thm:flat admit a complete reconstruction
from the stated hypotheses and the published derived comparison. No
counterexample was found. The result is a same-model statement-only
independent re-proof, not a human or a formally verified proof. The steps
below include the two potentially dangerous bridges: ordinary coherent
crystals cannot simply be inserted into a derived limit, and Jiang's tests
are not arbitrary tests.

## 1. Work affine and set up completed diagrams

Both categories and their morphisms glue over open coverings of X and S.
It therefore suffices to take S=Spec R, X=Spec A, where R is Noetherian,
A is a flat finitely presented R-algebra. These conditions imply that A
and every finite tensor power A^{tensor_R(q+1)} are Noetherian, and the
maps A -> A^{tensor_R(q+1)} from vertices are flat. Affine morphisms are
separated and the structure morphism has Tor-amplitude zero. These are
exactly the hypotheses needed in Jiang's finite-type derived comparison.

For a Noetherian algebra B and ideal J, write Lhat_J for derived
completion. Stacks 0922 identifies it with Rlim_n(- tensor_B^L B/J^n).
The complete/torsion equivalence in Stacks 0A6X transforms Jiang's
supported categories into derived-complete categories. The pullback
functors become completed derived pullbacks. To see the functoriality,
the cone between a complex and its torsion approximation is a finite
Cech construction of localizations at elements of J; after pulling
back to a ring with J contained in its completing ideal, each such
localization has zero completion. Thus completing before pulling
back and completing again does not alter the completed pullback.

Consequently Jiang 2.1 and 6.3 give an equivalence between derived
crystals on his finite-type infinitesimal site and the limit of the
derived-complete diagonal diagram of A^{tensor_R(q+1)}. At q=0
completion is trivial and the value is the underlying complex on X.
This is a derived assertion; no ordinary-heart conclusion is assumed.

## 2. Enrich an ordinary stratification

Let M be a finite A-module with ordinary stratification. At level q put
B_q=A^{tensor_R(q+1)}, let J_q be the diagonal ideal, and consider

    K_q = Lhat_{J_q}(B_q tensor_A^L M).

Since B_q is A-flat, the uncompleted tensor is an ordinary finite
B_q-module. Stacks 0A06 shows that K_q is the ordinary completed module,
concentrated in degree zero. It is finite over the completed ring.
The isomorphisms on every finite diagonal neighborhood induce
isomorphisms of these complete modules. The cocycle and identity
conditions remain true by taking inverse limits. Every completed
derived pullback needed in the diagram is the corresponding K_q,
because its composite vertex pullback starts from M and B_q is
A-flat. Maps between degree-zero modules have discrete mapping spaces
in the derived category (there are no negative Ext groups). Thus the
ordinary cocycle determines the full coherent object of the derived
limit; no unspecified higher coherence is being asserted.

If M is an arbitrary flat A-module, the same construction works.
B_q tensor_A M is flat over B_q. Its derived J_q-completion is the
ordinary inverse limit of its quotient modules: there is no Tor,
and the inverse system is surjective. Stacks 0912 proves that this
completion is flat over the Noetherian completed ring. Its finite
quotients are the prescribed ordinary pullbacks (09B8). Once again
all K_q are ordinary modules, so that the ordinary cocycle gives
the derived object without additional choices.

Jiang therefore supplies a derived crystal K with K_X=M for either
class of coefficients.

## 3. Taking H^0 supplies an ordinary crystal

Here is the connectivity argument, without a boundedness assumption.
If C -> B=C/J has nilpotent kernel and B tensor_C^L K belongs to
D^{<=0}(B), then K belongs to D^{<=0}(C). Indeed, for a B-module V,

    V tensor_C^L K = V tensor_B^L(B tensor_C^L K)

is connective. The finite filtration of C by powers of J has B-module
successive quotients, so its triangles imply the assertion for K.
This is the one-sided version of the filtration argument of 0H75.
For a test U -> T, the derived restriction to U is Lu^* M and is
connective, so K_T is connective. For any map h of tests, right
exactness of derived tensor on connective objects gives

    H^0(Lh^* K_T) = h^* H^0(K_T).

Thus E_T=H^0(K_T) is an ordinary quasi-coherent crystal on the
finite-type site. Its ordinary diagonal stratification is the one
we started with, by the description in Section 2.

When M is flat, Lu^*M is a flat module. Tag 0H75, with amplitude
[0,0], implies that K_T is itself a flat ordinary module for every
test; therefore the constructed crystal is flat-valued.

When M is finite, H^0(K_T)/JH^0(K_T)=u^*M is finite. A nilpotent
Nakayama argument implies H^0(K_T) is finite: lift finitely many
generators, quotient by their span, and apply Q=JQ repeatedly until
J^N=0. On Noetherian finite-type tests these modules are coherent.
We prove finite presentation on arbitrary tests in Section 6.

## 4. Recovering an arbitrary ordinary crystal: the missing bridge

We must prove that no ordinary coherent or flat-valued crystal is
lost by the derived construction. Putting its values into a derived
limit directly would be invalid, because ordinary pullback need not
be derived pullback.

Choose a polynomial presentation P=R[t_1,...,t_m] -> A, with kernel I,
and put C=hat_P_I. Write E_n for the value of an ordinary crystal E
on the canonical test Spec A -> Spec(P/I^n). Its transitions give

    E_n = E_{n+1}/I^n E_{n+1}.

Let N=lim E_n. By 09B8, N is complete and N/I^nN=E_n.
If E_X is finite, nilpotent Nakayama makes every E_n finite, and
031D makes N finite over C. If E is flat-valued, every E_n is flat
over P/I^n=C/I^nC, and 0912 makes N flat over C.

Now use the formal smooth embedding presentation. Its level q is
the completion of P^{tensor_R(q+1)} along the diagonal copy of X.
For any chosen vertex, its map from C is flat. Here is a verification
of this sometimes implicit point. The uncompleted tensor power is
flat over P. Its Noetherian completion D is therefore P-flat by
00MB. Since the image of I lies inside the completing ideal, D is
I-complete by 090T. Thus D/I^nD is flat over P/I^n=C/I^nC; apply
0912 to D=lim D/I^nD to conclude C-flatness.

The module supplied by E at this formal level is the completion of
D tensor_C N. In the finite case the latter is already complete;
in the flat case its completion is flat and agrees with its derived
completion by 0912 and 0922. Consequently these are exactly the
completed derived vertex pullbacks of N. The ordinary crystal
isomorphisms give the derived descent data, again with discrete
mapping spaces. The smooth formal presentation of the de Rham
stack, used explicitly in Jiang's proof of Theorem 6.3, therefore
produces a derived crystal K(E). On every finite test its H^0
recovers E, since the test factors locally through P/I^n and
H^0(B tensor_C^L N)=B tensor_C N.

It remains to prove that K(E)_X is E_X in degree zero, rather than
a complex with the same H^0. For flat-valued E this follows at once
from flatness of N. For coherent E it is the substantive Tor step
in the following section.

## 5. The graph completion forces Tor-vanishing

Put M=E_X=N/IN and let

    D = (A tensor_R P)^hat_J,
    J = ker(A tensor_R P -> A).

The first factor is A and the P factor maps to A by the chosen
presentation. In fact D=A[[u_1,...,u_m]], with t_i acting as a_i+u_i.
Both A and P map flatly to D: for A this is polynomial extension
followed by Noetherian completion; for P use R-flatness of A and
Noetherian completion. By 090T D is I-complete, and its quotients
D/I^nD are flat over P/I^n. Applying 0912 over C proves that C -> D
is flat.

Moreover D/ID is the completion of A tensor_R A along the diagonal.
It is flat over either A-factor, because A is R-flat and completion
is flat. The diagonal multiplication provides a retraction to A,
so A -> D/ID is faithfully flat. Since IC lies in the Jacobson
radical of C and every maximal ideal of C contains IC, C -> D is
faithfully flat as well: its reduction is already surjective on
the spectrum of C/IC.

At the finite graph neighborhoods, the crystal identifies the
pullback of E_n from P/I^n with the pullback of M from X. Taking
limits and using finiteness gives the isomorphism

    D tensor_C N = D tensor_A M.

All rings in this formula have their specified factor maps; those
maps commute. Tensor it in the derived sense over C with A. The
left side has higher Tor groups

    D tensor_C Tor_i^C(N,A),

because D is C-flat. On the right, D is A-flat and C-flat, so
associativity gives

    (D tensor_A M) tensor_C^L A
       = (D/ID) tensor_A^L M
       = (D/ID) tensor_A M.

The last equality uses A-flatness of D/ID through the first factor.
There are no higher Tor groups. Faithful flatness of C -> D implies
Tor_i^C(N,A)=0 for every i>0. Hence

    A tensor_C^L N = M.

The derived enhancement K(E) has exactly the required value on X.
This argument also applies to morphisms, since completion and all
the displayed identifications are natural.

The diagonal derived object of K(E) is now the unique enrichment
in Section 2 of the ordinary stratification of M. Jiang's derived
equivalence identifies it with the derived crystal constructed
there. Taking H^0 gives a natural isomorphism E = G(res(E)).
Conversely res(G(M))=M, including all stratification maps. This
proves full faithfulness and essential surjectivity, not only
existence of a crystal attached to a stratification.

## 6. Arbitrary tests and the small/big comparison

No arbitrary test is attributed to Jiang. The following elementary
extension proves the stronger formulation.

On an affine test U=Spec B -> T=Spec B' with nilpotent kernel J',
and a map U -> X=Spec A, lift the images of the finitely many
polynomial generators t_i from B to B'. This gives P -> B'. Since
I maps into J', some power I^n maps to zero. Hence the test admits
a morphism to the canonical finite-type small test

    (X, Spec(P/I^n)).

Assign to it B' tensor_{P/I^n} E_n. Increasing n gives the same
module by the crystal property. Two choices of coordinate lifts
jointly give a map from P tensor_R P to B'; the ideal of the
diagonal X maps into J'. Thus they factor through a common finite
neighborhood of X in Spec(P tensor_R P). The given crystal
isomorphisms on that finite-type small test identify the two
answers. A third choice is treated using P tensor_R P tensor_R P;
the cocycle makes these identifications transitive. The same
construction for a map of tests proves functoriality and the
crystal condition. Localization gives Zariski descent, so affine
answers glue. The argument proves uniqueness as well, because any
extension must pull back from those canonical tests.

This works for arbitrary big tests, and the canonical tests all
belong to the finite-type small site. Therefore ordinary crystals
on the small or big site, and finite-type or arbitrary classical
tests, are equivalent in the situation at hand. The construction
does not rely on coherent or flat coefficients.

For coherent input, E_n is a finite module over the Noetherian ring
P/I^n, hence finitely presented; its base change to any B' remains
finitely presented. When B' is Noetherian that module is coherent.
For flat input, base change of the flat E_n is flat. For finite
locally free input, the two conclusions together show finite
presentation and flatness, hence finite local freeness. Thus all
extra assertions about values and coefficient classes follow.

## 7. Approaches considered and resolved

1. Directly interpreting ordinary crystals as derived crystals fails:
   derived pullback can have higher Tor. Sections 4--5 supply an
   enhancement via the smooth formal embedding and prove the exact
   Tor-vanishing needed at X.
2. Direct ordinary faithfully flat descent along C -> D is insufficient
   without more work: the stratification supplies maps on completed
   multiple products, not automatically on the uncompleted tensor
   product D tensor_C D. I did not use this invalid shortcut. Jiang's
   derived formal-groupoid comparison supplies the descent, while
   C -> D is used only to detect Tor-vanishing.
3. One cannot claim Jiang already covers arbitrary tests. Section 6
   extends by coordinate lifts and compares all choices on double and
   triple formal neighborhoods.
4. No claim that coherent coefficients are flat over X is made.
   H^0 of the derived crystal is essential in that case.

## Final scope

Both assigned main statements have been reconstructed in full, including
nonseparated X by open gluing, locally Noetherian base, arbitrary classical
tests, both site sizes, no characteristic restriction, and the assertions
about coherent, finite-presentation, flat, and finite locally free values.
The only external substantial theorem is Jiang's derived comparison at
its verified finite-type Noetherian scope, together with the exact Stacks
completion and Tor facts listed above. No manuscript proof was used.
