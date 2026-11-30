# Possible fixes to the inherited Stacks text

These are AI-reviewed suggestions, not expert-approved corrections or officially
adopted Stacks errata. Each argument below is intended to be checked directly.
Automated replay establishes which bytes would change; it does not establish
that the mathematics is correct. Expert corrections are welcome, without being
a prerequisite for making these drafts available.

This page is **separate from additions and expository expansions**. Translation
choices are a third category and are not, by themselves, defects in the English
source. [Possible new additions](POSSIBLE_ADDITIONS.md) are listed separately, or
[browse all recorded integrated differences](CHANGES_FROM_UPSTREAM.md).

**Use a correction without adopting this project:**
[download one small patch](possible-fixes/README.md), read its explanation below,
and run `git apply --check` against your checkout. Each patch touches only
inherited official source. The three related Ext proposals also have a combined
patch so they can be considered together. The patch index states its exact
coverage and pinned baseline; clean application is not a mathematical endorsement.

## Coverage and status

This initial readable selection contains **13 correction proposals**, plus
**three historical findings that need no new edit**. It is not an exhaustive
review of Stacks or of the translation findings. Eleven proposals were recovered
while reviewing this project's history; two came from French translation work.
The fuller recorded comparison linked above covers earlier integrated batches. Six further proposals, found while writing
extension chapters on 27 November 2026, are listed [at the end](#found-while-writing-extension-chapters-27-november-2026)
and are not integrated.
Forty-one more, found while placing our results in the Stacks project on 30 November 2026, are listed
[after them](#found-while-placing-our-results-in-the-stacks-project-30-november-2026); five of them
correct statements that are false as printed. Eight of the forty-one were already corrected in this draft's own
text (they are named there); the other thirty-three are not integrated.
Thirteen more, found while writing the series on schemes on 30 November 2026, are listed
[at the end](#found-while-writing-the-series-on-schemes-30-november-2026) and are not integrated.
**All thirteen of the initial selection are now integrated in this draft: two in R50 and eleven in R51.**
Upstream acceptance is not claimed. The original evidence remains
unchanged; [the separate status record](ai-integrated/review-notes/proposal-integration-status.json)
binds the later source compositions.

For the much larger already-integrated collection, use the separate
[corrections-only combined and chapter patches](upstream-corrections/README.md).
That index gives the current exported totals and exclusions. It now includes
all thirteen fixes below, so they should not be applied again after the combined
patch.

All original passages below refer to the fixed official Stacks revision
[`a04446e57ec1fbc252a871afcec7752fb2807b14`](https://github.com/stacks/stacks-project/commit/a04446e57ec1fbc252a871afcec7752fb2807b14),
not necessarily today's upstream text. The cumulative draft checked here was
[`0e40e317e02e7b05437fcc7c7f13659e140e128f`](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/commit/0e40e317e02e7b05437fcc7c7f13659e140e128f).

The initial proposal record predates source composition. The two limit-preservation
items were subsequently admitted and composed in R50; the remaining eleven in R51.
Their headings below show that later status. The history-recovery identifiers are
stable identifiers within this review, not official Stacks tags or allocated
registry IDs. [Exact operations and source identities](ai-integrated/review-notes/2026-09-19-proposed-corrections.json)
are supporting evidence after, not instead of, the arguments.

## Mathematical and proof corrections

### 1. The map on Ext goes in the opposite direction

**Integrated in this unofficial draft as R51; not officially adopted upstream.** Review ID `H100B-SOURCE-006`.
[Original display and proof](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17575-L17604),
`lemma-ext-welldefined`, lines 17587–17589 and 17601–17602.

The lemma chooses a chain map $\alpha:F_\bullet\to G_\bullet$. It prints

```tex
H^i(\Hom_R(F_{\bullet}, N))
\longrightarrow
H^i(\Hom_R(G_{\bullet}, N))
```

The proposed replacement is

```tex
H^i(\Hom_R(G_{\bullet}, N))
\longrightarrow
H^i(\Hom_R(F_{\bullet}, N))
```

**Why:** a homomorphism $u:G_j\to N$ gives $u\circ\alpha_j:F_j\to N$.
Thus applying $\operatorname{Hom}_R(-,N)$ reverses the arrow, and taking
cohomology keeps that reversed direction. The proof's displayed Hom-complex
arrow needs the same reversal. This does not alter the resolution-independence
theorem; it corrects the types of its induced maps.

### 2. The identity acts on cohomology, not homology

**Integrated in this unofficial draft as R51; not officially adopted upstream.** Review ID `H100B-SOURCE-007`.
[Original](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17584-L17594),
same lemma, line 17594.

Original: `$H_i(\alpha)$`. Replacement: `$H^i(\alpha)$`.

**Why:** this sentence refers to the maps just defined on the cohomology of
the Hom cochain complex, denoted $H^i(\alpha)$. A homological subscript denotes
a different construction on the original chain complexes.

### 3. The inverse-map argument must reverse composition too

**Integrated in this unofficial draft as R51; not officially adopted upstream.** Review ID `H100B-SOURCE-009`.
[Original](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17607-L17619),
same lemma, lines 17615–17617. Read with correction 1.

Original:

```tex
H^i(\alpha \circ \beta)$. By the above the
map $H^i(\alpha \circ \beta)$ is the {\it same}
as the map $H^i(\text{id}_{G_{\bullet}}) = \text{id}$.
```

Replacement:

```tex
H^i(\beta \circ \alpha)$. By the above the
map $H^i(\beta \circ \alpha)$ is the {\it same}
as the map $H^i(\text{id}_{F_{\bullet}}) = \text{id}$.
```

**Why:** write $\alpha^*$ for precomposition. Then
$\alpha^*\circ\beta^*=(\beta\circ\alpha)^*$ acts on
$H^i(\operatorname{Hom}_R(F_\bullet,N))$. The chain map
$\beta\circ\alpha:F_\bullet\to F_\bullet$ lifts the identity on $M_1$,
so the comparison-of-resolutions lemma makes it homotopic to $\mathrm{id}_F$.
The existing next sentence handles the other composite in the same way.

### 4. A split exact sequence has the two different endpoint modules

**Integrated in this unofficial draft as R51; not officially adopted upstream.** Review ID `H100B-SOURCE-011`; two occurrences of the same typo.
[PID example](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L13063-L13075),
line 13073, and
[local-ring proof](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L13146-L13154),
line 13152.

Original: `$M \cong M' \oplus M'$`.
Replacement: `$M \cong M' \oplus M''$`.

**Why:** each passage has just written $0\to M'\to M\to M''\to0$ with
finite free endpoints. A splitting identifies $M$ with the kernel $M'$ plus
the quotient $M''$, not with two copies of the kernel. This also gives the
rank equality used on the preceding line. The second locus was the mined
finding; source comparison exposed the same typo in the first locus.

### 5. The induction proves injectivity at the next index

**Integrated in this unofficial draft as R51; not officially adopted upstream.** Review ID `H100B-SOURCE-016`.
[Original argument](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L27688-L27704),
line 27704.

Original: `hence $\psi_i$ is injective`.
Replacement: `hence $\psi_{i + 1}$ is injective`.

**Why:** injectivity at $i$ is the induction hypothesis. The displayed quotient
with $i+1$ variables and equations is then shown to be a field. Its surjective
unital map is $\psi_{i+1}$; a unital map from a field into a field is injective.
The written conclusion should state the newly proved induction step.

### 6. A chain map uses the differential leaving its target degree

**Integrated in this unofficial draft as R51; not officially adopted upstream.** Review ID `H100B-SOURCE-017`.
[Original definition](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17454-L17468),
line 17466.

Original:

```tex
\alpha_{i-1} \circ d_{F, i} = d_{G, i-1} \circ \alpha_i
```

Replacement:

```tex
\alpha_{i-1} \circ d_{F, i} = d_{G, i} \circ \alpha_i
```

**Why:** $\alpha_i$ lands in $G_i$, whose outgoing differential is
$d_{G,i}:G_i\to G_{i-1}$. The printed $d_{G,i-1}$ has domain $G_{i-1}$,
so it cannot be composed with $\alpha_i$ as written. Both corrected sides
are maps $F_i\to G_{i-1}$.

### 7. The fibre functor must use the point fixed in this direction of the proof

**Integrated in this unofficial draft as R50; not officially adopted upstream.**
Draft ID `MC-STK-ERR-1574`; producer alias
`SPACES-SRC-00178-UNBOUND-Y`.
[Original proof](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/spaces-limits.tex#L168-L178),
`lemma-characterize-relative-limit-preserving`, line 178.

Original: `\colim_i F_y(T'_i)`.
Replacement: `\colim_i F_{y_T}(T'_i)`.

**Why:** this direction begins by fixing $y_T\in G(T)$ and aims to prove
that $F_{y_T}$ is limit preserving. The subscript $y$ belonged to the separate
forward implication. The conclusion here must use the fibre functor based
on the chosen $y_T$. This is a correction to this particular occurrence,
not certification of every nearby sentence.

### 8. The fibre-product comparison uses finite limits, not only products

**Integrated in this unofficial draft as R50; not officially adopted upstream.**
Draft ID `MC-STK-ERR-1575`; producer alias
`SPACES-SRC-00269-PRODUCTS-VS-LIMITS`.
[Original proof](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/spaces-limits.tex#L252-L269),
`lemma-fibre-product-locally-finite-presentation`, line 269.

Original: `filtered colimits commute with finite products`.
Replacement: `filtered colimits commute with finite limits`.

**Why:** the preceding display compares a filtered colimit of
$F(T_i)\times_{G(T_i)}H(T_i)$ with a fibre product of colimits. A fibre product
over a varying base is a finite limit, not merely a product. In sets, a pair
whose images agree in the colimit has representatives whose images agree
at a common later stage. Likewise, equality of two such pairs occurs at
a common later stage. This proves the displayed map is bijective and explains
the stronger fact actually being used. The producer also supplied an SGA 4
parallel; this entry's argument does not rely on an unverified quotation.

## Grammar and typography only

These five proposals do not change mathematical claims. Their review IDs are
listed so they cannot be confused with five new mathematical results.
All five are now integrated in this unofficial draft as R51, with no claim of
official upstream adoption.

| Review ID | Pinned source | Original | Smallest replacement | Reason |
|---|---|---|---|---|
| `H100B-SOURCE-013` | [homology.tex:3962](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/homology.tex#L3958-L3964) | `in stead of` | `instead of` | Single-word spelling in the bigraded-shift paragraph. |
| `H100B-SOURCE-014` | [algebra.tex:26495](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L26484-L26498) | `there exist a commutative diagram` | `there exists a commutative diagram` | The noun phrase is singular. |
| `H100B-SOURCE-015` | [algebra.tex:27084](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L27079-L27086) | `have to property that` | `have the property that` | The maps have a property; the article is mistyped. |
| `H100B-SOURCE-018` | [algebra.tex:17562](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17560-L17563) | `in stead` | `instead` | Single-word spelling; preserve the following line break and “of”. |
| `H100B-SOURCE-019` | [algebra.tex:17610](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17607-L17612) | `be a map inducing` | `to be a map inducing` | Complete the construction “Choose beta to be a map”. |

## Historical findings that require no new edit

These are deliberately outside the proposed-change count.

### The resolution cokernel is already correct in the pinned source

Review ID `H100B-SOURCE-008`.
[Pinned passage](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex#L17609-L17612).
An older excerpt had assigned the wrong resolution cokernel to $M_1$.
Both the pinned authority and the checked draft already say
`M_1 = \Coker(d_{F, 1})`, as required because $F$ resolves $M_1$.
**No edit; not a correction made by this review.**

### The negative-Ext truncation inequality was already corrected

Review ID `H100B-SOURCE-010`; existing draft ID `MC-STK-ERR-0875`, R20.
[Original](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/derived.tex#L8733-L8742)
said `$L^i = 0$ for $i < a$`; the
[checked draft](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/0e40e317e02e7b05437fcc7c7f13659e140e128f/derived.tex#L8789-L8798)
already says `$L^i = 0$ for $i > a$`.
**Why:** the immediately preceding truncation is $\tau_{\leq a}L$,
which vanishes above $a$. Preserve that correction; do not apply it twice.

### The unfinished unit sentence was already completed

Review ID `H100B-SOURCE-012`; existing draft ID `MC-STK-ERR-0771`, R16.
[Original](https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/homology.tex#L4073-L4083):
`As unit we take`.
The [checked draft](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/0e40e317e02e7b05437fcc7c7f13659e140e128f/homology.tex#L4156-L4166)
already completes it as
`As unit we take the object $\mathbf{1}$ described above.`
The proof then identifies this object with $F$ in degree zero.
**No new edit:** the historical suggestion to delete the fragment is superseded
by this already-integrated completion.

## Qualifications and continuation

These proposals were compared with the admitted correction metadata available
at the checked commit. Pending intake elsewhere may still identify a duplicate;
such a finding will be linked rather than counted twice. Neither publication
of this page nor a reserved ID means a proposed source edit has been integrated.
No upstream report or issue has been sent as part of this review.

Future additions to this log will preserve withdrawn, rejected, duplicated and
superseded suggestions outside the active proposal list, with the reason for
their disposition. The goal is a useful, inspectable record—not a claim that
every AI suggestion is right.

## Found while writing extension chapters (27 November 2026)

These came up while the first [extension chapter](extensions/stratifications/) was written (run STACKS_EXT_01), and one
of them, Tag 07LJ, in a research run on Grothendieck's notes on crystals. Each was found by an AI run (GPT-6 Astra,
ChatGPT Pro mode) and then read against the Stacks source at `a04446e` by Claude (Claude Opus 5.5 at effort max); the
official master was still at `a04446e` on 27 November 2026. They are proposals, not integrated in this draft. One patch
per tag, each checked with `git apply --check`: [possible-fixes/stacks-ext-01/](possible-fixes/stacks-ext-01/).

1. **Tag 07KQ, Lemma 60.16.1 (Crystalline Cohomology).** Item (4) reads "If $I_* \subset A_*$ is a cosimplicial
   ideal, then the induced maps $\varphi^\wedge_*, \psi^\wedge_*$ between completions are homotopic", without the
   hypothesis "if $\varphi_*$ and $\psi_*$ are homotopic" that items (1)-(3) carry and that the proof uses ("the given
   homotopy"). As printed it is false: for the constant cosimplicial ring $\mathbf{F}_2$, $K_* = M_* = A_*$, $I_* = 0$
   (so that completion is the identity), $\varphi_* = 0$ and $\psi_* = \text{id}$ would be homotopic, but homotopic
   maps induce the same map on the cohomology of the associated complexes, which is $\mathbf{F}_2$ in degree $0$.
   Proposed: add the hypothesis. The same patch corrects the proof's notation, which uses the names of the paragraph
   before the lemma: $h : K_* \to \Hom(\Delta[1], M_*)$, the product of the $M_n$, $K_*(f)$ and $M_*(f)$ in the
   homotopy equation, and $\wedge^i_{A_n}(K_n)$; three of these the edition already records as candidates P08-E445 and
   P08-E446.
2. **Tag 07LJ, Example 60.22.1.** The displayed $\delta_p(ax^2 + bxy + cy^2 + du + ev + fuv) = a^pu + c^pv$ fails at
   $p = 2$: every product of two elements of $K$ is $kk' = (de' + d'e)uv$, so the divided power condition needs
   $\delta(u + v) = \delta(u) + \delta(v) + uv = uv$, while the display gives $0$. Proposed: add $\epsilon\,de\,uv$ with
   $\epsilon = 1$ if $p = 2$ and $\epsilon = 0$ if $p$ is odd (for odd $p$ every product of three elements of $K$ is
   zero and the display is right). The example's conclusion stands: $\tau$ still maps to $uv \neq 0$.
3. **Tag 0A6W, Lemma 47.12.1 (Dualizing Complexes).** The proof's two filtrations have successive quotients indexed
   by "$p > 0$", but the Čech complexes have the terms $A_{f_{i_0}}$, with $p = 0$. With one generator $f$ the printed
   range is empty, while for $K = A_f$ the cone $R\Hom_A(A_f, A_f)$ is not zero. Proposed: $p \geq 0$, twice. The lemma
   stands, since the $p = 0$ terms also vanish under $R\Gamma_Z$ and under derived completion.
4. **Tag 0H82, Lemma 15.90.7 (More on Algebra).** (a) "any product of $n$ elements in the kernel is zero": the kernel
   $J = I/I^n \oplus N$ has $J^n \supset I^{n-1}N$, which need not vanish (for $n = 1$, $I = 0$ and $N \neq 0$ one has
   $J = N$), while $J^{n + 1} = 0$. Proposed: $n + 1$. (b) The proof applies Lemma 15.68.20 (Tag 0H75), which is stated
   for integers $a, b$, to the range $[-\infty, 0]$; that lemma's proof works unchanged there, and the patch says so.
   The lemma stands.
5. **Tag 0EUI, Lemma 29.47.10 (Morphisms).** In case (1), $B = k[t]/(t^2 - \lambda^2, t^3 - \lambda^2)$: with
   $\lambda = y/x$ and $x^3 = y^2$ one has $x = \lambda^2$ and $y = \lambda^3$, so the second generator is
   $t^3 - \lambda^3$. Proposed accordingly.
6. **Tag 023T, Proposition 35.5.2 (Descent).** "on $U_i \times_U U_j$": the base is $S$ and no $U$ is defined there.
   Proposed: $U_i \times_S U_j$.

A seventh finding, in Tag 0H90 (a missing verb), is already corrected in this draft.

## Found while placing our results in the Stacks project (30 November 2026)

These came up in the run that compared our algebraic geometry results with the Stacks project, to place each one
there or record it as new (run STACKS_PLACE_AG, 27-30 November 2026). Each was found by the AI run (GPT-6 Astra,
ChatGPT Pro mode) and then read against the Stacks source at `a04446e` by Claude (Claude Opus 5.5 at effort max),
who wrote the arguments below and the wording of the corrections to Tags 0BM9, 0BMA, 0DLD, 09PI and 09Y3; the
official master was still at `a04446e` on 30 November 2026. Five of them correct statements that are false as
printed: Tags 0BM9, 0BMA, 0DLD, 09PI (an example) and 09Y3; the others are slips in statements or proofs. They are
proposals. Tags 00JJ, 00UE, 03GF, 0435, 0A61, 0BFG, 0FJ8 and 0H9A were already corrected in this draft's own text
(this paragraph first said of all 41 that they were not; corrected the same day); the other thirty-three are not
integrated. One patch per tag, each checked with `git apply --check`:
[possible-fixes/place-ag/](possible-fixes/place-ag/). The run also recorded Tags 07KQ and 07LJ, listed above.

1. **Tag 0CEH, Example 55.16.1 (Semistable Reduction).** The affine description reads $(A \otimes_R R[[\pi]])[x]/(x^n - \pi f)$, but $R = k[[\pi]]$ and $U = \Spec(A)$ is an affine open of the curve $Z$ over $k$, so $U_R = \Spec(A \otimes_k R)$; $A$ is not an $R$-algebra. Proposed: $(A \otimes_k R)[x]/(x^n - \pi f)$.
2. **Tag 07N4, Remark 60.26.3 (Crystalline Cohomology).** The computation $LK' = LK\det(L)\det(M) = \ldots$ uses a matrix $M$ that is not defined. From $KL = p^i$ one has $\det(K)\det(L) = p^{ri}$, and the computation goes through with $\det(K)$. Proposed: $\det(K)$, three times.
3. **Tag 07MS, Remark 60.24.8 (Crystalline Cohomology).** The remark is set in Remark 60.24.1 (Tag 07MJ), with a morphism $(S, \mathcal{I}, \gamma) \to (S', \mathcal{I}', \gamma')$. The base change map pulls complexes on $S'$ back to $S$, along $S \to S'$, as its global form $\otimes^{\mathbf{L}}_{A'} A$ shows, but is written $L(S' \to S)^*$. Proposed: $L(S \to S')^*$.
4. **Tag 07MU, Remark 60.24.9 (Crystalline Cohomology).** In the presentation $C' = A'/I'[x_1, \ldots, x_n]/(\bar f'_1, \ldots, \bar f'_c)$ the $\bar f'_j$ are elements of $A'/I'[x_1, \ldots, x_n]$, not of $A'/I'$. The divided power envelopes adjoin $c$ variables $\xi_1, \ldots, \xi_c$, so the two Koszul-regular sequences end at $\xi_c - f'_c$ and $\xi_c - f_c$, not at the index $n$. Proposed accordingly, three places.
5. **Tag 0BYA, Section 53.9 (Algebraic Curves).** The homogeneous coordinate ring of $\mathbf{P}^2_k$ is written $k[T_0, T_2, T_2]$, twice. Proposed: $k[T_0, T_1, T_2]$.
6. **Tag 0BM9, Lemma 58.20.3 (Fundamental Groups of Schemes).** The functor $V \mapsto \Gamma(V, \mathcal{O}_V)$ is said to be an equivalence onto all finite normal $A$-algebras $B$ such that $\Spec(B) \to X$ is étale over $U$. For $A = k[x, y]_{(x, y)}$ and $B = A \times k$, with $k = A/\mathfrak m$, the algebra $B$ is finite and normal (its local rings are those of $A$ and the field $k$) and étale over $U$ (it is $A$ there). The quasi-inverse $B \mapsto \Spec(B) \times_X U$ sends it to $U$, whose ring of functions is $A \neq B$, so $B$ is not in the essential image. Proposed: add that every irreducible component of $\Spec(B)$ dominates $X$, which excludes exactly the factors supported at the closed point; the proof then works as written.
7. **Tag 0BMA, Lemma 58.21.3 (Fundamental Groups of Schemes).** Part (2), any finite $A \to B$ with $B$ normal which induces a finite étale morphism on punctured spectra is étale, fails for the same $B = A \times k$ over $A = k[x, y]_{(x, y)}$, which is regular of dimension $2$: $A/\mathfrak m$ is not flat over $A$. The proof's case $d = 2$ applies going down for an integral extension of a normal domain, which needs $B$ to be a domain over $A$. Proposed: the same hypothesis as for Tag 0BM9, that every irreducible component of $\Spec(B)$ dominates $X$. Part (1) is not affected.
8. **Tag 0EY6, Lemma 58.21.5 (Fundamental Groups of Schemes).** Part (b) reads ``a unique isomorphism $Y' \times_X U' = V'$'', but no $Y'$ is defined; the proof applies the uniqueness in (2) to $Y \times_X U'$. Proposed: $Y \times_X U' = V'$.
9. **Tag 0AGQ, Lemma 54.3.1 (Resolution of Surfaces).** ``wotj exceptional divisor''. Proposed: ``with''.
10. **Tag 0BI7, Lemma 54.15.3 (Resolution of Surfaces).** The multiplicities are taken at the point $q$ of the blowup $X'$, against $E \subset X'$ and $Z' \subset X'$, but of $Y$, which lives on $X$: $m_q(Y \cap E)$ and $m_q(Y \cap Z')$. The proof computes $m_q(Y', E) = 1$ and the drop for the strict transform $Y'$. Proposed: $Y'$, twice.
11. **Tag 0BXJ, Lemma 31.29.5 (Divisors).** For $n = 0$ one has $\mathbf{P}^0_R = \Spec(R)$, whose Picard group is trivial when $R$ is a UFD, so $\mathbf{Z} \to \Pic$, $m \mapsto \mathcal{O}(m)$, is not injective. Proposed: $n \geq 1$.
12. **Tag 0BTD, Lemma 58.13.2 (Fundamental Groups of Schemes).** In the definition of $I_y$, ``$\sigma \in D$'' refers to the group $D$ of the earlier one-point setup; the line before defines $D_y$. Proposed: $\sigma \in D_y$.
13. **Tag 03GF, Example 10.147.3 (Commutative Algebra).** The roots are $\alpha_0, \ldots, \alpha_{p - 1}$, so the derivative of $T^p - 1 = \prod(T - \alpha_j)$ at $\alpha_i$ is the product of the $(\alpha_i - \alpha_j)$, $j \neq i$, from $(\alpha_i - \alpha_0)$ to $(\alpha_i - \alpha_{p - 1})$; the display starts and ends with $(\alpha_i - \alpha_1)$. Proposed accordingly.
14. **Tag 03VD, Section 64.27 (The Trace Formula).** The Weil conjectures are quoted with $|\alpha| = q^{1/2}$ for the eigenvalues of Frobenius on $H^i$; the absolute value is $q^{i/2}$ (for $i = 0$ the eigenvalue is $1$). Proposed: $q^{i/2}$.
15. **Tag 0BFG, Lemma 39.9.8 (Groupoid Schemes).** Nothing excludes $d = 0$, for which $[0]$ is not finite when $\dim(A) > 0$; the proof needs $d^2 > 0$, where it uses an ample invertible module of degree $0$ on a curve. Proposed: $d$ a nonzero integer (the proof works for every such $d$).
16. **Tag 0DV7, Lemma 59.67.1 (Étale Cohomology).** ``given $\mathcal{G}$ we can take $\mathcal{F} = g^{-1}\mathcal{F}$''. Proposed: $g^{-1}\mathcal{G}$.
17. **Tag 0H9A, Lemma 21.33.5 (Cohomology on Sites).** In the square, the lower left vertex has unbalanced parentheses and an underived tensor product. Proposed: $R(f')_*(L(g')^*K) \otimes^{\mathbf{L}}_{\mathcal{O}_{\mathcal{D}'}} R(f')_*(L(g')^*L)$, the source of the relative cup product to its right.
18. **Tag 0EV2, Lemma 38.35.3 (More on Flatness).** In parts (2) and (3) the coverings of $T_i$ are $\mathcal{V}_i$ and $\mathcal{V}'_i$, but twice the source is written $\mathcal{V}$, the covering of $T$ of part (1). Proposed: $\mathcal{V}_i$, twice.
19. **Tag 0DV3, Lemma 59.57.6 (Étale Cohomology).** Part (2), $H^i(G, M) = 0$ if $M$ is a $\mathbf{Q}$-vector space, carries no range of $i$, and $H^0(G, M) = M^G$ need not vanish. Proposed: for $i > 0$, as in part (1).
20. **Tag 0DLD, Lemma 99.16.2 (Quot and Hilbert Spaces).** $f : X \to Y$ is a morphism over the base $S$ and the conclusions concern base changes $V \to Y$, but the hypotheses are stated over $S$: $E$ is $S$-perfect, with no negative self-Exts on the fibres over points of $S$. These do not suffice. For $S = \Spec(k)$, $X = Y = \Spec(A)$ with $A = k[\epsilon]/(\epsilon^2)$, $f = \text{id}$ and $E = k = A/(\epsilon)$, the object $E$ is $S$-perfect without negative self-Exts, but its pullback to $V = \Spec(k) \to Y$ is $k \otimes^{\mathbf{L}}_A k$, with cohomology $k$ in every degree $\leq 0$, so $\Ext^{-1}(E_V, E_V) \neq 0$. Proposed: $E$ is $Y$-perfect, and the condition on the fibres $X_y$ over all $y : \Spec(k) \to Y$, as in Lemma 99.16.1 (Tag 0DLC), from which the lemma is derived.
21. **Tag 0A61, Remark 15.73.7 (More on Algebra).** The composition $hom(L^\bullet, M^\bullet) \otimes hom(K^\bullet, L^\bullet) \to hom(K^\bullet, M^\bullet)$ evaluates $hom(K^\bullet, L^\bullet) \otimes K^\bullet \to L^\bullet$ and then $hom(L^\bullet, M^\bullet) \otimes L^\bullet \to M^\bullet$; the text has $hom(L^\bullet, K^\bullet) \otimes L^\bullet \to M^\bullet$. Proposed accordingly.
22. **Tag 09KD, Lemma 22.6.2 (Differential Graded Algebra).** The target of the morphism of triangles $(a, b, c)$ repeats the source's objects $K_1, L_1, C(f_1)$. Proposed: $(K_2, L_2, C(f_2), f_2, i_2, p_2)$.
23. **Tag 09PP, Lemma 23.6.11 (Divided Power Algebra).** The proof lifts $T_j$, of degree $1$, to $f_j$, of degree $0$; the elements $b_j \in B_1$ with $\text{d}(b_j) = f_j$ were chosen for this. Proposed: $T_j \mapsto b_j$.
24. **Tag 09PI, Example 23.6.3 (Divided Power Algebra).** The claimed divided powers $\gamma_n(T^{(i)}) = T^{(ni)}$ contradict the axiom $\gamma_n(\gamma_i(x)) = \frac{(ni)!}{n!(i!)^n}\gamma_{ni}(x)$; for $n = i = 2$ the coefficient is $3$. Proposed: $\gamma_n(T^{(i)}) = \frac{(ni)!}{n!(i!)^n} T^{(ni)}$, and the same coefficients in the formula for $\gamma_n$ of a sum (they are integers).
25. **Tag 0H5Y, Remark 62.9.8 (Relative Cycles).** On the diagonal $u_1 = u_2$, $v_1 = v_2$ the function field is $k(u_1, v_1)$ and the point is $(u_1, v_1)$; the text has $k(u_1, u_2)$, which is $k(u_1)$ there, and $(u_1, v_2)$. Proposed accordingly.
26. **Tag 0FJ8, Example 10.55.3 (Commutative Algebra).** ``$M \cong M' \oplus M'$'' for a split sequence $0 \to M' \to M \to M'' \to 0$; and $[R/(d_i)] = [(d_i)] - [R]$, with the sign reversed (the value $0$ is right). Proposed: $M' \oplus M''$ and $[R] - [(d_i)]$.
27. **Tag 0AFY, Lemma 15.121.1 (More on Algebra).** In the proof the second short exact sequence ends in $N^{a + 3}$ instead of $N^{a + 2}$, the alternating sum lacks its exponent, $\sum (-1)[M^n]$, and for $f : M^\bullet \to L^\bullet$ the cone sits in $0 \to L^\bullet \to C(f)^\bullet \to M^\bullet[1] \to 0$, written with $K^\bullet$, the kernel of the paragraph before. Proposed accordingly, five places.
28. **Tag 0FG1, Example 45.3.2 (Weil Cohomology Theories).** ``$\text{Corr}^0(X \times Y)$''; the group of correspondences is $\text{Corr}^0(X, Y)$, as everywhere else in the chapter. Proposed accordingly.
29. **Tag 00JJ, Lemma 10.55.8 (Commutative Algebra).** ``$M \cong M' \oplus M'$'', as in Tag 0FJ8. Proposed: $M' \oplus M''$.
30. **Tag 0G88, Lemma 50.23.5 (de Rham Cohomology).** The cup product of $i^{-1}\alpha \in H^q$ and $\gamma^0(1) \in H^0$ lies in $H^q(Z, \ldots)$, not in $H^{q + c}(Z, \ldots)$; the degree $c$ is in the sheaf $\mathcal{H}^c_Z$, and the lemma's target is $H^q$. Proposed: $H^q$.
31. **Tag 00UE, Proposition 10.144.4 (Commutative Algebra).** Step 2 descends $R \to S$ to $R_0 \to S_0$ and writes $R = R \otimes_{R_0} S_0$. Proposed: $S = R \otimes_{R_0} S_0$.
32. **Tag 09PQ, Lemma 23.6.12 (Divided Power Algebra).** The comparison changes only the resolution $A$ of $S$; no $T'$ is defined. Proposed: $A' \otimes_R T$.
33. **Tag 08V5, Lemma 92.23.1 (The Cotangent Complex).** In the long exact sequence of the triangle $Lf^*L_{\mathcal{O}_\mathcal{B}/\mathcal{O}_{\mathcal{B}'}} \to L_{\mathcal{O}/\mathcal{O}_{\mathcal{B}'}} \to L_{\mathcal{O}/\mathcal{O}_\mathcal{B}}$ the map out of $\Ext^1(Lf^*L_{\mathcal{O}_\mathcal{B}/\mathcal{O}_{\mathcal{B}'}}, \mathcal{G})$ goes to $\Ext^2(L_{\mathcal{O}/\mathcal{O}_\mathcal{B}}, \mathcal{G})$, where the obstruction lives; the text has $\Ext^1$. Proposed: $\Ext^2$.
34. **Tag 08SP, Lemma 92.16.1 (The Cotangent Complex).** The parenthetical $\NL_{A'/A} = \tau_{\geq -1} L_{A'/A}$ reverses the pair of the display, $\NL_{A/A'}$, for the surjection $A' \to A$. Proposed: $\NL_{A/A'} = \tau_{\geq -1} L_{A/A'}$.
35. **Tag 017U, Lemma 14.18.5 (Simplicial Methods).** $z_i$ lies in $\Ker(d_0) \cap \ldots \cap \Ker(d_{i - 1})$, by the decomposition displayed just before, not in the kernel of $d_0, \ldots, d_i$. Proposed: $d_{i - 1}$.
36. **Tag 09DI, Definition 92.19.1 (The Cotangent Complex).** $\mathcal{P}_\bullet$ is the standard resolution of $\mathcal{B}$ over $\mathcal{A}$, but the parenthetical says $\mathcal{P}_\bullet \to \mathcal{A}$. Proposed: $\mathcal{P}_\bullet \to \mathcal{B}$.
37. **Tag 0D2I, Lemma 15.6.8 (More on Algebra).** Part (3) fixes a flat $B'$-module $L'$ but writes $L$ on the right hand side, three times. Proposed: $L'$.
38. **Tag 048J, Definition 83.4.1 (Quotients of Groupoids).** For $\phi : U \to X$ and $\chi : X \to Y$ the factorization is $\psi = \chi \circ \phi$; the text has $\phi \circ \chi$, twice. Proposed accordingly.
39. **Tag 049W, Lemma 83.4.5 (Quotients of Groupoids).** Likewise $\phi_{red} = \chi \circ \phi$ for $\chi : X \to X_{red}$; the text has $\phi \circ \chi$. Proposed accordingly.
40. **Tag 0435, Lemma 8.8.2 (Stacks).** In the hint, the descended object $y$ of $\mathcal{X}_U$ agrees with $y_i = F(x_i)$, not with $G(x_i)$, an object of $\mathcal{S}'$. Proposed: $F(x_i)$.
41. **Tag 09Y3, Lemma 5.28.6 (Topology).** Not every finite partition has a refining finite stratification. In a finite stratification a maximal nonempty stratum is open, and for $\mathbf{R} = \mathbf{Q} \amalg (\mathbf{R} \setminus \mathbf{Q})$ no stratum of a refinement contains a nonempty open set. The proof uses that $\overline{X_i} \setminus X_i$ is closed, that is, that $X_i$ is locally closed, and with that hypothesis it works. Proposed: a finite partition into locally closed subsets. The next lemma (Tag 09Y4) treats constructible ones.

## Found while writing the series on schemes (30 November 2026)

These came up in the run that writes the paper series *Cohomology and motives IV: schemes* (run VOL_III_D_SCHEMES,
29-30 November 2026), which reads the Stacks statements it uses at the source. Each, except Tag 0F1N, was found by the AI run (GPT-6 Astra,
ChatGPT Pro mode) and then read against the Stacks source at `a04446e` by Claude (Claude Opus 5.5 at effort max), who found 0F1N while reading a paper of the series,
and who wrote the arguments below and the wording of the corrections to Tags 03U2, 03RP, 06PK and 0F1N; the official master was
still at `a04446e` on 30 November 2026. All are slips in proofs, examples or the scope of a statement. They are
proposals, not integrated in this draft. One patch per tag, each checked with `git apply --check`:
[possible-fixes/iii-d/](possible-fixes/iii-d/).

Of the 31 entries the run had recorded by its checkpoint 39, twelve of these thirteen tags are new (01ZC came with checkpoint 34); Tag 0F1N is not in the run's table. Thirteen tags (07P2, 031J, 051C,
00RC, 0921, 0H93, 0H94, 09CK, 064C, 013R, 08Q8, 00LT, 05A9) are already corrected in this draft's own text, two (08SP, 0BFG) are
listed above, and one entry is not an error (Tag 06PK, the $\text{pr}_1$ of line 3209: the second projection, counted from $0$).

1. **Tag 07EL, Theorem 15.41.1 (More on Algebra).** In the proof that (5) implies (2), the extension of $\xi'$ is written $\xi'' : \Omega_{A/\mathbf{F}_p} \otimes_A K$ without its target; the composition $D'$ that follows needs a $K$-linear map to $J$. Proposed: $\to J$.
2. **Tag 0EGU, Lemma 15.102.1 (More on Algebra).** Proof of (6). For $x \in H_n$ the class of $y = z + w$ with $z \in \Ker(\beta)$ and $w \in I^{n - c_1}L$, and for $f \in I^{c_1}$, the text says that $fx$ is the image of the class of $fy$ in $H$, but $fy$ need not lie in $\Ker(\beta)$. Since $fw \in I^nL$, the class $fx$ is that of $fz + fw \equiv fz$, and $fz$ has a class in $H$. Proposed: $fz$.
3. **Tag 062I, Lemma 15.31.6 (More on Algebra).** The identity $JM/J^2M = (M/JM)^{\oplus r}$ is followed by ``is a finite free module'', which fails for a general $M$: for $R = \mathbf{Z}[t]$, $f_1 = t$ and $M = (\mathbf{Z}/2\mathbf{Z})[t]$ the sequence is $M$-regular and $JM/J^2M = \mathbf{Z}/2\mathbf{Z}$ over $R/J = \mathbf{Z}$. The proof does not use it. At the end the coefficients $m_I \in M$ are said to lie in $J$; what is proved is $m_I \in JM$. Proposed: delete the clause, and $JM$.
4. **Tag 068Z, Lemma 31.22.8 (Divisors).** Proof of (1). The finite presentation of $i$ is invoked to generate $\mathcal{I}$, the ideal of $Y$ in $X$, by $f_1, \ldots, f_n$; this is the hypothesis on $j : Y \to X$. Proposed: $j$.
5. **Tag 03U2, Example 64.14.5 (The Trace Formula).** For $\varphi = [n]$ on an elliptic curve the fixed points are said to be the $(n - 1)$-torsion points, of cardinality $(n - 1)^2$. If the characteristic divides $n - 1$ there are fewer of them (for $y^2 = x^3 - x$ in characteristic $3$, which is supersingular, and $n = 4$ there is one), while $V(\varphi)$ counts multiplicities; and $n = 1$ is excluded in the theorem. The fixed point scheme is $E[n - 1]$, of degree $(n - 1)^2$ for $n \not = 1$. Proposed accordingly.
6. **Tag 03RP, Proposition 39.9.11 (Groupoid Schemes).** $A = \Spec(k)$ is an abelian variety in the sense of the chapter, and then $A[n] = \Spec(k)$ is étale over $k$ for every $n$; the lemma cited for (6) (Tag 0BFH) assumes $A$ nonzero. And in (5), $A[0] = A$ is not finite when $\dim(A) > 0$, as for Tag 0BFG. Proposed: $\dim(A) > 0$ in (6), and $n \not = 0$ in (5).
7. **Tag 08ND, Lemma 14.34.3 (Simplicial Methods).** The maps to be compared with the identities are endomorphisms of $V \circ X$ and of $X \circ U$, hence the augmentation followed by the section, $h \circ (1_V \star \epsilon)$ and $h \circ (\epsilon \star 1_U)$; in the order printed they are the identities of $V$ and of $U$. Proposed: the order reversed, twice.
8. **Tag 08NC, Lemma 14.34.2 (Simplicial Methods).** The simplicial data constructed from $Y, d, s$ are written $X, s^n_i, s^n_i$. Proposed: $X, d^n_i, s^n_i$.
9. **Tag 019A, Lemma 14.23.6 (Simplicial Methods).** The factorization $\varphi \circ \delta^n_i = \delta^m_j \circ \psi \circ \delta^n_i$ needs $\psi$ to be defined on $[n]$; the text has $\psi : [n - 1] \to [m - 1]$. Proposed: $\psi : [n] \to [m - 1]$.
10. **Tag 06PH, Lemma 80.11.7 (Bootstrap).** The map of the torsor condition is written $G \times_S X \to X \times_{X/G} X$, twice, while $G$ acts on $X$ over $B$ and the action is defined on $G \times_B X$ only (for $S = \Spec(k)$, $B = X = \mathbf{A}^1_k$ and $G$ trivial, $G \times_S X$ is a plane). Proposed: $G \times_B X$.
11. **Tag 01ZC, Proposition 32.6.1 (Limits of Schemes).** The existence part is stated as ``there exists an $i \in I$ and a morphism $g_i : T_i \to X$ such that $g = f_i \circ g_i$'', for $f_i : T \to T_i$; the composite $T \to T_i \to X$ is $g_i \circ f_i$, and the uniqueness paragraph that follows writes it so. Proposed: $g = g_i \circ f_i$.
12. **Tag 0F1N, Lemma 59.97.8 (Étale Cohomology).** In the last paragraph of the proof the complex $E$ is truncated to a bounded complex of arbitrary sheaves of $\mathbf{Z}/n\mathbf{Z}$-modules, and a bounded complex of flat sheaves is chosen for $F$. Lemma 0F1J, which is applied next, asks that $E$ have tor amplitude in $[a, \infty]$ for some $a$, and nothing on $F$ but that it is bounded below; a bounded complex of arbitrary sheaves need not have bounded-below tor amplitude (for $n = \ell^2$ the sheaf $\mathbf{Z}/\ell$ has $\text{Tor}_i^{\mathbf{Z}/\ell^2}(\mathbf{Z}/\ell, \mathbf{Z}/\ell) \ne 0$ for every $i$). Proposed: exchange the roles, so that $F$ is truncated and the flat complex is chosen for $E$. The statement is unaffected.
13. **Tag 06PK, Lemma 97.18.2 (Criteria for Representability).** In the translation of $h : U' \times_{g, U, t} R \to R \xrightarrow{s} U$ the arrow to $X$ is labelled $\text{pr}_1$. Projections are numbered from $0$ in this chapter, so $\text{pr}_1$ goes to $R = G \times_B X$, and $h$ is $s \circ \text{pr}_1$. Proposed: $s \circ \text{pr}_1$.
