# The minimum number of arrows in a finite poset of type ℝP²

The minimum is **49**, counting identities. FINMON had already proved this result in its Theorem 3.5, `returns/FINMON/sections/C.tex`, lines 178–251 of the restored FINMON primary. The argument below checks the order-two case needed by CATHOT G.17. The FINMON theorem also handles torsion of arbitrary prime order.

Let \(X\) be the order complex of a finite poset \(P\) of the homotopy type of \(\mathbb{RP}^2\). The coefficient sequence \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\) has a nonzero connecting morphism from \(H_2(X;\mathbb F_2)\) to \(H_1(X;\mathbb Z)\), since the latter is cyclic of order two. Choose a mod-two 2-cycle \(z\) with nonzero image whose support contains as few triangles as possible. Let \(K\) consist of its triangles and all their faces. Write \(v,e,t\) for their numbers of vertices, edges and triangles.

Every nonzero mod-two 2-cycle supported in \(K\) equals \(z\). Indeed, any different one \(w\) would split \(z\) into the two cycles \(w,z+w\), both supported on strictly fewer triangles. One has nonzero connecting image in \(X\), by additivity. Likewise \(K\) is connected since splitting over its connected components would contradict the same minimality. Thus \(b_0(K;\mathbb F_2)=b_2(K;\mathbb F_2)=1\). Naturality shows that \(H_1(K;\mathbb Z)\) has a nonzero 2-torsion element. This finitely generated group thus has nonzero tensor product with \(\mathbb F_2\), giving \(b_1(K;\mathbb F_2)\ge1\). Consequently

\[
v-e+t=\chi(K)\le1.
\]

Every supporting edge occurs an even positive number of times in the boundary count, so \(3t\ge2e\) and \(e\ge3v-3\). Let \(P'\subseteq P\) be the induced subposet on these \(v\) vertices. The connecting class passes through \(H_1(BP';\mathbb Z)\), so that group has 2-torsion as well. Cianci and Ottina, *Poset splitting and minimality of finite models*, arXiv:1512.06088, Theorem 5.7, prove that a connected finite \(T_0\)-space with at most twelve points has free fundamental group. Its first integral homology is therefore torsion-free. This applies to the connected induced subposet \(P'\) and proves \(v\ge13\). Counting the identities and comparabilities of \(P\) gives

\[
|\operatorname{Mor} P|\ge v+e\ge4v-3\ge49.
\]

For equality, quotient the boundary of a regular octahedron by its antipodal involution. Every closed face maps injectively to the quotient, yielding a regular cell decomposition of \(\mathbb{RP}^2\). Its face poset has three vertices, six edges and four triangles. There are 12 vertex–edge incidences, 12 edge–triangle incidences and 12 vertex–triangle incidences. Adding its 13 identities gives 49 morphisms. Its order complex is the barycentric subdivision of the stated cell structure.
