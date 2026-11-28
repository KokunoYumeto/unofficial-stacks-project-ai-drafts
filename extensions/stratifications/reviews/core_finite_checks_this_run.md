# Independent finite checks for the core arguments

Worker: `/root/independent_core`; GPT-6 Astra Pro, effort not exposed.
Recorded at 2026-11-27T23:43:31.141242+00:00. The program was written in this run
without consulting any previous program. All calculations use exact integer
coefficients or exact finite monomial arithmetic.

Program: `programs/core_finite_checks_this_run.py`.
Certificate: `certificates/core_finite_checks_this_run.json`.

## Graph Čech signs

In augmented degree `q >= -1`, the test ring is
`C^q = Z[c,x_0,...,x_q]`, with `C^-1 = Z[c]`. The `i`th coface inserts
an exponent zero in tensor position `i`; its alternating sum is the cochain
differential. The homotopy evaluates `x_0` at `c` and renumbers the other
variables. This is the first-factor evaluation for the graph of
`Z[x] -> Z[c]`, `x -> c`.

The program checked every monomial of total degree at most 3, including its
`c` exponent, in degrees -1 through 4. There were 209 monomials in total.
For each, it checked `d^2=0` and `h d + d h = id` (418 identities), and it
also checked 1,008 individual extra-codegeneracy identities
`h d_0=id` and `h d_i=d_(i-1) h` for `i>0`. All passed.

The program also checked 85 identities on the graph-ideal generators
`x_j-c`: the homotopy sends the first generator to zero and the others to
the corresponding graph generators; cofaces send each generator to the
appropriately renumbered graph generator. These are finite checks of the
continuity formulas used in the proof.

These calculations verify signs on the displayed finite polynomial basis.
They do not prove the identities for all algebras or modules and do not
prove completed exactness, flatness, or nilpotent dévissage. The independent
proof supplies those steps by algebra homomorphisms, continuity, and the
finite filtration. The certificate makes no claim of formal verification.

## Square-zero-extension nilpotence exponent

For each integer `n=1,...,8`, the program used
`R'=F_2[t,u]/(t^n,u^2)` and `J=(t,u)`. It enumerated all products of `n`
and `n+1` generators of `J`, 1,530 products in total. At length `n`,
exactly the basis monomial `t^(n-1)u` survives. At length `n+1`, all products
are zero. All checks passed.

This confirms, within the specified finite family, both the need to replace
exponent `n` by `n+1` in the square-zero-extension step discussed for Stacks
Tag 0H82 and the validity of the corrected exponent. The general argument
is separate: a nonzero product can use at most one factor from the
square-zero module, and a product with one such factor and `n` ideal
factors is zero because `I^n N=0`. This computation does not independently
certify the entire unbounded-connectivity theorem.

Reproduce from the final folder with
`python programs/core_finite_checks_this_run.py`.
