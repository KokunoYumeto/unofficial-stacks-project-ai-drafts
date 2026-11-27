# Independent re-proof of the two nonfaithfulness assertions

Run: STACKS_EXT_01. Worker: /root/independent_counterexamples.
Model: GPT-6 Astra Pro (same model as the authoring worker).
Effort setting: inherited; not separately reported by the runtime.
Freeze time: 2026-11-27 19:44:32 UTC (20:44:32 Europe/Berlin).

## Exposure and scope

Before this freeze I read the task and the statement-only packet
`ours/checks/audit_paper7/MAIN_STATEMENT_ONLY_PACKET.md`. I did not open the
paper, its proof overview, its explicit example, prior audits or computations,
or any other worker's proof. I saw the paper's list of principal claims in the
inherited context, but no manuscript proof. I made two searches in the attached
Stacks algebra files for elementary polynomial facts; they did not furnish a
result used below. No external published theorem is used. The proof below is a
fresh reconstruction of `thm:counterexample` and
`cor:noetherian-counterexample`, directly from the definition of a crystal.
It does not assume the Frobenius/crystal equivalence or any comparison theorem.

Outcome: COMPLETE independent re-proof of both existence assertions, by the
same model. This is not an independently trained model or a human check.

## 1. The coefficient module and its divisible chain

Fix any prime p. Set A = F_p[t] and M = A[t^{-1}]/A, as an A-module. For n >= 0
put s_0 = 0, s_n = 1 + p + ... + p^{n-1}, and let e_n denote the class of
`t^{-s_n}` in M. Thus e_0 = 0, e_n != 0 for n >= 1, and

    t^{p^n} e_{n+1} = e_n   (n >= 0).

This is an equality of Laurent monomial classes, since
s_{n+1} = s_n + p^n. In particular t e_1 = 0. The module M is not finitely
generated: any finite collection of Laurent polynomial classes has bounded
negative exponents and is killed by some power t^d, while M is not killed by
any power of t.

The two examples will use the same equation `q(z) = z^p - t z`.

## 2. A natural section on every infinitesimal test

For the moment use base A and put B = A[x]/(x^p - t x), X = Spec(B).
The polynomial is monic of degree p, so polynomial division gives the A-basis
`1, x, ..., x^{p-1}` of B. Thus X -> Spec(A) is finite free of rank p and
finitely presented.

Let U -> T be any nilpotent closed immersion over A, with a map U -> X. This
covers both the small and big sites. On an affine open V = Spec(C) of T let
J be the defining ideal of U intersect V. The coordinate x pulls back to an
element xbar of C/J. Choose a lift z in C. Choose n large enough that
J^{p^n} = 0 and define

    sigma_V = z^{p^n} tensor e_n in C tensor_A M.

The construction is well defined for the following separate reasons.

* If z' is another lift, z' - z belongs to J. Since the ring has
  characteristic p, `(z')^{p^n} - z^{p^n} = (z' - z)^{p^n} = 0`.
* The relation on U says `q(z) in J`. Therefore, whenever J^{p^n} = 0,
  `z^{p^{n+1}} = t^{p^n} z^{p^n}`. Consequently

      z^{p^{n+1}} tensor e_{n+1}
        = z^{p^n} tensor t^{p^n}e_{n+1}
        = z^{p^n} tensor e_n.

  This proves independence of all sufficiently large choices of n.
* For any map of tests, the image of a chosen lift remains a lift. After
  increasing n enough for both ideals, the displayed formula commutes with
  the induced ring map. It therefore commutes with restriction to affine
  opens and agrees on overlaps. The local sections glue to a section
  sigma_T of O_T tensor_A M, natural for all test morphisms.

These arguments are local on T and require neither affineness of T nor a
globally chosen lift. If the convention permits only locally bounded
nilpotence, the same construction still glues using local bounds.

When T = U and J = 0, one can choose n = 0, so sigma_T = z tensor e_0 = 0.
In particular sigma_X = 0. This also shows that the restriction is zero on
every identity test, not merely at the single affine X.

## 3. Detecting that the section is nonzero

Take

    C = A[z]/((z^p - t z)^p),
    J = (z^p - t z) C.

Then J^p = 0 and C/J = B, so X -> Spec(C) is a small-site test. The monic
polynomial `(z^p - t z)^p = z^{p^2} - t^p z^p` has degree p^2. Division by this
monic polynomial shows that C is A-free on `1,z,...,z^{p^2-1}`. Tensoring that
basis decomposition with M gives a direct sum of p^2 copies of M. The section
sigma_T is `z^p tensor e_1`. Its coefficient e_1 is nonzero, and p < p^2, so
sigma_T != 0.

This nonvanishing argument works for every prime, including p = 2. No
flatness of M is being asserted or used.

## 4. The regular Noetherian base counterexample

For every test define E_T = O_T tensor_A M, with the canonical pullback
isomorphisms. Because tensor pullback is associative, these values and maps
form a quasi-coherent crystal E. The structure sheaves form the structure
crystal O. Multiplication by the natural section sigma_T gives a morphism
of crystals

    sigma : O -> E.

Section 3 proves that sigma is nonzero; Section 2 proves sigma_X = 0. The
restriction of sigma to stratified modules is zero because its underlying
map at X is zero. Thus restriction is not faithful.

The ring A = F_p[t] is a principal ideal domain and a regular Noetherian
ring of dimension one. The fibres of X/A are
`kappa(s)[x]/(x^p - t(s) x)`. This is a quotient of a polynomial ring in one
variable over a field by a nonzero polynomial. That polynomial is a
nonzerodivisor, so each fibre is a hypersurface and hence a complete
intersection. The source crystal is rank one and locally free. The target
has arbitrary, noncoherent coefficients: B tensor_A M, as an A-module, is a
direct sum of p copies of M. If it were finitely generated as a B-module,
finite generation of B over A would make it finitely generated over A,
contradicting the non-finite-generation of M. Thus the counterexample is
outside the coherent comparison theorem.

This proves `cor:noetherian-counterexample` with explicit small-site and
big-site witnesses.

## 5. Rank-one automorphisms over a non-Noetherian base

Form the square-zero extension R = A direct-sum M, with multiplication

    (a,m)(b,n) = (ab, an + bm).

The copy of M is an ideal with M^2 = 0. We use the same t from A and write
e_n for the corresponding element of that ideal. The recurrence of
Section 1 remains valid in R. Put

    B_R = R[x]/(x^p - t x),   X_R = Spec(B_R).

Again B_R is finite free of rank p over R. R is non-Noetherian since its
ideal M is not finitely generated; multiplication on M factors through A.

For any infinitesimal test U -> T over R with U -> X_R, use local lifts z
and define sigma_T = e_n z^{p^n} in O_T for large n. The well-definedness,
gluing and naturality proofs in Section 2 apply word for word with tensor
products replaced by multiplication in R-algebras. Since M^2 = 0,
sigma_T^2 = 0. Hence multiplication by 1 + sigma_T is an automorphism of
O_T with inverse multiplication by 1 - sigma_T. Naturality makes these
maps an automorphism u of the rank-one structure crystal.

On X_R the section sigma is zero, so u restricts to the identity. On the
test `Spec(R[z]/((z^p - t z)^p))` the section is e_1 z^p and is nonzero,
by the same monic-basis argument. Thus u is a nonidentity automorphism
with identity restriction. This proves `thm:counterexample` for every
prime p, already among rank-one locally free crystals.

## 6. Smallest worked case

For p = 2, s_1 = 1 and e_1 is the class of t^{-1}. The detecting test over A
is

    C = F_2[t,z]/(z^4 - t^2 z^2),   J = (z^2 - t z).

It has J^2 = 0 and free A-basis 1,z,z^2,z^3. The section `z^2 tensor e_1`
is nonzero. Modulo J it becomes `t z tensor e_1 = z tensor t e_1 = 0`.
Over R = A direct-sum M it is the square-zero scalar e_1 z^2, and
`(1+e_1 z^2)^2 = 1`. This is a nontrivial involution on the detecting test
and the identity on X_R.

## 7. Fresh computational checks

Program: `programs/independent_counterexample_checks.py`.
Command from the final ZIP root:

    python3 programs/independent_counterexample_checks.py

Actual output is recorded in
`programs/outputs/independent_counterexample_checks.json`.
The program passed for p = 2,3,5,7,11 and four transition levels. It uses
exact sparse-polynomial arithmetic in

    F_p[t,e,z]/(e^2, t^N e, z^{p^2} - t^p z^p)

for N = s_4, representing e_n by t^{N-s_n} e. It verifies the coefficient
recurrence, the nilpotent test relation, eventual compatibility, lift
independence under z -> z + q(z)(1+t+z+z^2), nonvanishing on the test,
vanishing on X, and the unit inverse. These are finite-prefix checks;
the infinitely divisible module and the proof for every prime are
established algebraically above. The finite ring models are not claimed
to be full infinite-sequence counterexamples.
