# Recovered two-component and tensor-interval examples

Source: Fullness and finite comparisons in Grothendieck’s linearization question, 27 November 2026, main.tex lines 425–572 and 741–835. The two theorem profiles lose their attached proofs in the inventory; the deposited article contains both full arguments.

## The double-dual defect category and its derived scalar functor

Let $k$ be a field. For a vector space $V$ put $V^*=\operatorname{Hom}_k(V,k)$ and $E(V)=V^{**}/\operatorname{ev}_V(V)$, where $\operatorname{ev}_V$ is the canonical evaluation map, and use the induced maps to make $E$ a functor. Define $\mathcal N$ to have objects
\[
(X_0,X_1,b:X_0\to X_1,a:E(X_1)\to X_0),
\qquad ba=0,\quad aE(b)=0.
\]
A morphism from $(X_0,X_1,b,a)$ to $(X'_0,X'_1,b',a')$ is a pair of linear maps $(f_0,f_1)$ satisfying $f_1b=b'f_0$ and $f_0a=a'E(f_1)$. Then $\mathcal N$ is a complete and cocomplete abelian category with enough projectives. Its exact fully faithful functor $\kappa_{\mathcal N}V=(V,0,0,0)$ has adjoints
\[
\varphi_{\mathcal N}\dashv\kappa_{\mathcal N}\dashv\psi_{\mathcal N},
\qquad
\varphi_{\mathcal N}X=\operatorname{coker}a,\quad
\psi_{\mathcal N}X=\ker b.
\]
For every vector space $V$ and integer $r\ge0$,
\[
L_{2r}\varphi_{\mathcal N}(\kappa_{\mathcal N}V)=E^r(V),
\qquad
L_{2r+1}\varphi_{\mathcal N}(\kappa_{\mathcal N}V)=0,
\]
where $E^0$ is the identity functor. The derived counit $\mathbb L\varphi_{\mathcal N}(\kappa_{\mathcal N}V)\to V[0]$ is an isomorphism for $V=k$ and fails to be one for $V=k^{(\mathbb N)}$. Countable coproducts in $\mathcal N$ are not exact.

Exactness of $E$ follows from splitting of vector-space short exact sequences. Kernels and cokernels are computed on both components and inherit the structure maps using exactness. The free object on $(R,S)$ has components $R\oplus E(S),R\oplus S$ with structural arrows the inclusions through $R$ and $E(S)$. It represents a pair of arbitrary linear maps into the underlying components; these objects are projective and cover every object. Products are componentwise. Coproducts are constructed as a coequalizer between free objects on the direct sums of the underlying generators and of the relations provided by the free-forgetful counits; maps out are exactly families commuting with both structural arrows. Testing a scalar target or source gives the two claimed adjoints. With $S(V)=(0,V)$ the kernel of the free object on $(V,0)$ onto the scalar is $S(V)$, and the kernel of the free object on $(0,V)$ onto $S(V)$ is the scalar on $E(V)$. Splicing repeatedly and applying cokernel of $a$ leaves $E^r(V)$ in even degrees with zero differentials. For countable free $V$, choose a nonzero functional on $k^{\mathbb N}/k^{(\mathbb N)}$; it gives a double-dual element which cannot be evaluation since it vanishes on the coordinate vectors. The free map on $(0,k)\to(k,0)$ used by the two-step sequence is monic because $E(k)=0$; its countable sum has this nonzero defect in its kernel.

## Unitization of an abelian scalar category

Let $k$ be a field and let $\mathcal N$ be a complete and cocomplete $k$-linear abelian category with enough projectives. Suppose $\varphi_{\mathcal N}\dashv\kappa_{\mathcal N}\dashv\psi_{\mathcal N}$, where $\kappa_{\mathcal N}:\operatorname{Vect}_k\to\mathcal N$ is exact and fully faithful and $\varphi_{\mathcal N},\psi_{\mathcal N}:\mathcal N\to\operatorname{Vect}_k$. Define $\mathcal A$ to have objects $(V,X,h)$ with $V\in\operatorname{Vect}_k$, $X\in\mathcal N$, and $h:\kappa_{\mathcal N}V\to X$; a morphism to $(W,Y,g)$ is a pair $(f:V\to W,t:X\to Y)$ satisfying $th=g\kappa_{\mathcal N}f$. Then $\mathcal A$ is a complete and cocomplete abelian category with enough projectives. It admits a symmetric monoidal $k$-bilinear product preserving colimits in each variable and having unit $(k,\kappa_{\mathcal N}k,1)$. Its scalar adjunctions are $\varphi_{\mathcal A}\dashv\kappa_{\mathcal A}\dashv\psi_{\mathcal A}$, where
\[
\varphi_{\mathcal A}(V,X,h)=\varphi_{\mathcal N}X,\qquad
\kappa_{\mathcal A}U=(U,\kappa_{\mathcal N}U,1),\qquad
\psi_{\mathcal A}(V,X,h)=V.
\]
Every $\kappa_{\mathcal A}U$ is projective. The functor $i:\mathcal N\to\mathcal A$, $i(X)=(0,X,0)$, is exact, preserves coproducts and projective objects, and satisfies $\varphi_{\mathcal A}i=\varphi_{\mathcal N}$.

Triples form the comma category of the scalar embedding and the identity; kernels, cokernels, limits and colimits are taken componentwise since the scalar functor preserves all of them. Form the tensor of $(V,X,h),(W,Y,g)$ with scalar part $V\otimes W$ and second part the pushout of the copowers $V\odot Y$ and $W\odot X$ over $\kappa(V\otimes W)$. Copower with a vector space is characterized by its Hom adjunction, hence preserves colimits, and the original scalar embedding identifies copowers of scalars with their tensor. Iterating the pushout yields the single colimit with one leg for each chosen nonscalar factor, giving associativity, symmetry and coherence by the universal property. Testing an arrow from a scalar triple leaves a map into the first component; testing one into a scalar triple gives the old scalar left adjoint of the second component. Scalar triples are projective because vector spaces are projective; triples with zero first component built on an old projective are also projective. Their direct sums cover every triple, and the latter embedding preserves sums and exact sequences componentwise.

## Derived functors on nonnegative chain objects

Let $k$ be a field, let $\mathcal B$ be an abelian category with enough projectives, and let $\theta:\mathcal B\to\operatorname{Vect}_k$ be an additive right-exact functor. Write $\operatorname{Ch}_{\ge0}(\mathcal B)$ for the abelian category of nonnegative homological chain complexes in $\mathcal B$, and let $H_0$ be zeroth homology. For $C\in\operatorname{Ch}_{\ge0}(\mathcal B)$ there is a natural identification
\[
L(\theta H_0)(C)\simeq\mathbb L\theta(C)\qquad\text{in }D_{\ge0}(k),
\]
where $D_{\ge0}(k)$ is the connective derived category of $k$-vector spaces. On the left, the total left-derived functor is evaluated by resolving $C$ as an object of the abelian chain category; on the right, $C$ is regarded as a complex in $\mathcal B$.

Resolve the chain object by projectives in the abelian category of connective chains. Each resolving row is a retract of a sum of degree-zero projective stalks and projective disks, hence has projective terms, projective zeroth homology and no higher homology. Totalizing the first-quadrant resolution gives a projective complex quasi-isomorphic both to the given chain object and to the complex of zeroth homologies of the rows. There are only finitely many terms on any diagonal. Between bounded-below projective complexes a quasi-isomorphism is a homotopy equivalence, since its acyclic projective cone splits inductively. Thus applying the additive functor to this latter comparison still gives a quasi-isomorphism. The two augmentations identify the derived functors naturally.

## Linearization can be an equivalence while raw countable sums fail

For every field $k$ there exists a complete and cocomplete $k$-linear abelian symmetric monoidal category $\mathcal M$ with enough projectives and scalar adjunctions $\varphi\dashv\kappa\dashv\psi$, where $\kappa:\operatorname{Vect}_k\to\mathcal M$ is exact, satisfying the source's fixed scalar and interval conditions. Write $\mathbf1$ for its monoidal unit, $\alpha:\mathbf1\to J$ for the interval, $F=\mathbb L\varphi$, $Q=\operatorname{coker}\alpha$, $W=\{f:F(f)\text{ is an isomorphism}\}$ and $\mathcal C=\mathcal M[W^{-1}]$. In particular the canonical counit $F(\kappa V)\to V[0]$ is an isomorphism for every vector space $V$, while $\alpha\otimes1_X:X\to J\otimes X$ is monic and $F(J\otimes X)=0$ for every $X$.

The following properties hold simultaneously.
\begin{enumerate}
\item Tensor product preserves all colimits in each variable, and both $J\otimes-$ and $Q\otimes-$ are exact.
\item There is a countable family $(X_s)$ for which the canonical map
\[
\bigoplus_s L_2\varphi(X_s)\longrightarrow
L_2\varphi\!\left(\bigoplus_s X_s\right)
\]
is the map $0\to E(k^{(\mathbb N)})$ with nonzero target. Here $V^*=\operatorname{Hom}_k(V,k)$, $\operatorname{ev}_V:V\to V^{**}$ is evaluation, $E(V)=V^{**}/\operatorname{ev}_V(V)$ and $k^{(\mathbb N)}$ is the countable direct sum of copies of $k$.
\item The class $W$ is not closed under countable coproducts.
\item Nevertheless the induced functor $F:\mathcal C\to D_{\ge0}(k)$ is an equivalence.
\end{enumerate}

Begin with the double-dual-defect abelian category and its tensor unitization, taking connective chains in the latter. The scalar functor is the degree-zero stalk of a projective scalar object and the scalar left adjoint is $\varphi_{\mathcal A}H_0$. The chain-derived comparison identifies its derived functor with derived $\varphi_{\mathcal A}$ on chains. Tensor with the unit disk is the cone on the identity, exact and contractible via $(x,y)\mapsto(0,x)$; its quotient is exact shift. The unitized tensor preserves colimits. For copies of the embedded original scalar $k$, degree-two scalar homology vanishes individually but becomes $E(k^{(\mathbb N)})$ on their sum by the two-step resolution. The canonical map from the original embedded scalar to the new unitized scalar is a weak equivalence at $k$ but its countable sum fails this degree-two test. Finally, termwise scalar objects are projective, so the derived adjunction to them has invertible counit on every scalar complex. An adjunction with invertible counit localizes at the maps inverted by its left adjoint: each unit becomes invertible in that localization. First inverting quasi-isomorphisms of connective chains and then applying this adjunction gives the claimed equivalence.
