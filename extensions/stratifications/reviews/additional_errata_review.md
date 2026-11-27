# Independent source verification of additional Stacks errata

Run STACKS_EXT_01; worker /root/independent_comparison.
Model GPT-6 Astra Pro; effort inherited/not exposed; date 2026-11-27.
Type: targeted source check, including a counterexample to one printed
assertion. No Stacks source was changed.

I read each complete source unit, not just the reported lines:

- algebra.tex lines 34929--34970, label
  algebra-lemma-principal-parts-diagonal, Tag 0H90.
- crystalline.tex lines 2736--2834, label
  crystalline-lemma-homotopy-tensor, Tag 07KQ, together with the
  immediately preceding definition of cosimplicial module homotopy
  (lines 2707--2734).
- The homotopy definition and coordinate equation in simplicial.tex
  lines 4877--4929, especially equation-property-homotopy-cosimplicial
  (Tag 07KB), to verify the types and the counterexample.

The source SHA256 values are:

| Source | SHA256 |
|---|---|
| stacks/algebra.tex | fdbe752528ebb5c0487904cc2655b99710d3dd18c21363ac1363953128123ed4 |
| stacks/crystalline.tex | 25c778aca7ac20e5393e22457ccc0febd529f7bbd9d897942b45ec15b681c84d |
| stacks/simplicial.tex | 62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa |

## Tag 0H90: grammar correction verified

At algebra.tex lines 34938--34939, the text reads:

    and such that the universal differential operators of order $k$
    to the map given by $m \mapsto \text{class of }1 \otimes m$.

Replace these two lines by:

    and such that the universal differential operator of order $k$
    corresponds to the map given by $m \mapsto \text{class of }1 \otimes m$.

The operator is the single universal map D_univ:M->P^k_{S/R}(M), which
is explicitly used in the printed proof at lines 34965--34967. The
proposed singular noun and added verb state exactly the identification
proved. This is a grammatical omission, not a false mathematical result.

## Tag 07KQ: the requested proof-variable corrections

The statement has maps phi_*,psi_*:K_*->M_*. Its homotopy components
must therefore have source K_n and target M_n. The requested three
corrections are all definite:

| Lines | Printed fragment | Proposed fragment |
|---|---|---|
| 2780 | `h : M_* \longrightarrow \Hom(\Delta[1], N_*)` | `h : K_* \longrightarrow \Hom(\Delta[1], M_*)` |
| 2785 | `\prod\nolimits_{\alpha \in \Delta[1]_n} K_n` | `\prod\nolimits_{\alpha \in \Delta[1]_n} M_n` |
| 2792 | `h_{m, \alpha} \circ M_*(f) = N_*(f) \circ h_{n, \alpha \circ f}` | `h_{m, \alpha} \circ K_*(f) = M_*(f) \circ h_{n, \alpha \circ f}` |

N_* has no definition in the lemma. The corrected equation is exactly
the general homotopy equation in Simplicial, Tag 07KB, with U=K_* and
V=M_*. Each side then has source K_n and target M_m. The later tensor
and completion formulas already use these correct source and target
modules.

Reading the same intact proof also reveals a related notation omission
at line 2813: the domain `\wedge_{A_n}(K_n)` should be
`\wedge^i_{A_n}(K_n)`. The displayed map is the ith exterior power
of h_{n,alpha}, and its target already has the exponent i.

## Tag 07KQ(4): a genuinely missing hypothesis

Statement id for the printed assertion:
`ERRATA:07KQ:item-completion`.
Suggested corrected-statement id:
`ERRATA:07KQ:item-completion-corrected`.

At crystalline.tex lines 2768--2774, item (4) starts only with

    If $I_* \subset A_*$ is a cosimplicial ideal, then the induced maps

and claims that the induced completion maps are homotopic. In contrast,
items (1)--(3) explicitly assume that phi_* and psi_* are homotopic.
The initial sentence of the lemma assumes only that they are
homomorphisms, so the required condition is not inherited from a
common hypothesis.

Replace the start of item (4) by:

    If $\varphi_*$ and $\psi_*$ are homotopic, and
    $I_* \subset A_*$ is a cosimplicial ideal, then the induced maps

and keep its displayed completion maps and conclusion. This is a
mathematical hypothesis correction, not merely a variable or grammar fix.

### Counterexample to the printed assertion

Take the constant cosimplicial ring A_*=F_2, the constant source and
target modules K_*=M_*=F_2, the maps phi_*=0 and psi_*=identity, and
the zero cosimplicial ideal I_*=0. Completion changes none of these
rings, modules, or maps, because every quotient by I^n is the original
object.

These two maps are not homotopic. Here is a direct proof using the
source's definition. Any elementary homotopy h has degree-zero endpoint
components h_{0,0},h_{0,1}. Apply the homotopy naturality equation to
alpha=id:[1]->[1] and to the two maps f_0,f_1:[0]->[1]. All the structure
maps of the constant modules are identities, so

    h_{1,id} = h_{0,0}  and  h_{1,id} = h_{0,1}.

Thus every elementary homotopy between maps of these constant modules
has equal endpoints. A finite zigzag of elementary homotopies also has
equal endpoints. The zero map and the identity are distinct, so they
are not homotopic. The printed item (4) is therefore false even over
a field and for rank-one modules. The same argument works over Z.

Equivalently, the normalized cochain complex of this constant module
is F_2 in degree zero and zero in every other degree. The two maps on
H^0 are 0 and 1. A chain-homotopy boundary in degree zero is necessarily
zero, so their difference cannot be a boundary.

### Corrected statement and complete proof

**Corrected statement.** Let A_* be a cosimplicial ring, let K_* and M_*
be cosimplicial A_*-modules, and let phi_*,psi_*:K_*->M_* be homotopic
homomorphisms. Let I_* be a cosimplicial ideal of A_*. The induced maps
between the degreewise I_*-adic completions of K_* and M_* are homotopic.
There is no Noetherianity, flatness, or finite-generation hypothesis.

**Proof.** It suffices to treat a single elementary homotopy, since the
same construction can then be applied to every homotopy in a zigzag.
Let h_{n,alpha}:K_n->M_n be its components. Each component is A_n-linear,
so it takes I_n^r K_n into I_n^r M_n for every positive integer r. It
therefore induces a compatible map on each quotient and a map
h^hat_{n,alpha}:K_n^hat->M_n^hat on inverse limits. The cosimplicial
structure maps preserve the powers of the corresponding ideals because
I_* is a cosimplicial ideal. Thus the original naturality equations

    h_{m,alpha} K_*(f) = M_*(f) h_{n,alpha compose f}

pass first to every quotient and then to the inverse limits. The
endpoint equations pass to these limits as well, giving the completed
phi and psi as the two endpoint maps. Hence the family of completed
components is a homotopy between the completed maps. No exactness of
inverse limits is used: only passage of equalities of compatible maps
to inverse limits is required. This proves the corrected statement.

### Original finite computation supporting the counterexample

Program: programs/check_completion_erratum.py.
Exact command, from the final-package top directory:

    python programs/check_completion_erratum.py > programs/output/completion_erratum.json

The command actually run in the workspace, whose top directory contains
`deliverable/`, was:

    python deliverable/programs/check_completion_erratum.py > deliverable/programs/output/completion_erratum.json

Output: programs/output/completion_erratum.json.

The program computes that the normalized degree-zero difference is 1
in F_2 while the only possible degree-zero homotopy boundary is 0. It
also enumerates all 32 assignments to the degree-zero and degree-one
homotopy components and verifies that the two-coface equations permit
only endpoint pairs (0,0) and (1,1). This is finite arithmetic support
for the direct proof above, not a formal verification of normalization
or of the entire corrected theorem.

## Consequence for the extension chapter

The extension chapter does not use Tag 07KQ. Its completed Cech homotopy
is constructed explicitly. Thus these errors require errata records but
no mathematical repair to the chapter. Tag 0H90 is used only for its
valid principal-parts identification; its grammatical correction does
not change that result. All original Stacks source files remain intact.
