"""Build the thirteen November pairing statements with an explicit finite domain in each one."""
import json
from pathlib import Path
from collections import Counter

cohorts=[["cubic-ct-height200-485","cubic_ct_height485.tex",485,483,0,[64842,123369],1661,"The two zero matrices occur at the parameters −101/6 and −136/41. In the first November basis the support was {2,3,67,101,107}. In the second, 17 and 37 were the possibly contributing places. A valuation divisible by three at 37 gives the trivial symbol against the unit 17."],["cubic-ct-matrix203","cubic_ct_matrix203.tex",203,201,2,[],806,"The four-dimensional quotients occur at D=220110 and 258060. In the ordered basis 2,3,5,11, their six upper entries are (1,0,0,1,1,1) and (0,1,2,0,1,0), respectively. Their Pfaffians are 1 and −1 modulo three."],["cubic-ct-matrix215","cubic_ct_matrix215.tex",215,205,10,[],1003,"The ten four-dimensional quotients have nonzero Pfaffian. The remaining 205 are two-dimensional. Each four-dimensional rank calculation requires all six upper entries."],["cubic-ct-matrix223","cubic_ct_matrix223.tex",223,220,3,[],930,"The dimension-four models are D=5199150,5782890,8902740. For D=5199150 the ordered upper entries in the printed four-dimensional basis are (1,0,0,1,2,2); their Pfaffian is 2 modulo three."],["cubic-ct-matrix411","cubic_ct_matrix411.tex",411,407,0,[970278,1141278,1447950,1728084],1638,"All quotients have dimension two. The four zero pairings contribute order-nine layers. The other 407 scalars are nonzero over the three-element field."],["cubic-ct-matrix566","cubic_ct_matrix566.tex",566,561,0,[2131950,3000450,3200868,3892534,3952366],2272,"The original arithmetic audit repaired thirty incomplete point-image records, and explicitly used the improved rank bound at D=3302502. The independent December quotient computation checks the point-image and quotient ranks separately."],["cubic-ct-nine","cubic_ct_nine.tex",9,8,1,[],54,"D=499290 gives the four-dimensional space. Its printed Pfaffian −2 equals 1 modulo three. The eight two-dimensional quotients have respective nonzero entries 1,1,2,2,2,1,2,2 in the order D=1849260,1901338,1922340,1940202,2019270,2050620,2075830,2100210."],["cubic-ct-completed361","cubic_ct_completed361.tex",361,354,0,[4774212,5044692,6032586,6591300,6699300,10349898,11925276],1500,"The two-dimensional quotient has zero form exactly at the seven listed values. Only the first and second torsion layers follow from the zero rank alone."],["cubic-ct-adaptive27","cubic_ct_adaptive27.tex",27,0,27,[],612,"The 27 ordered four-element quotient bases require 162 upper entries. For example the first displayed row, D=527340, has upper entries (0,1,1,2,1,0) and Pfaffian 1."],["cubic-ct-residual10","cubic_ct_residual10.tex",10,10,0,[],41,"In its choice of witnesses the November verifier used 77 local terms and 203 inverse-product identities. The independent December witnesses produce the same ten matrix ranks."],["cubic-ct-residual66","cubic_ct_residual66.tex",66,66,0,[],246,"At D=166370,219414,262010 the opposite isogeny Selmer space has dimension one and the rational-point image fills it. The remaining 63 opposite Selmer spaces vanish. All resulting opposite isogeny Tate–Shafarevich kernels are zero."],["cubic-ct-residual24","cubic_ct_residual24.tex",24,24,0,[],96,"The printed oriented scalars consist of thirteen ones and eleven twos. The November exact computation recorded 211 local terms and 64 exact representatives."],["cubic-ct-residual23","cubic_ct_residual23.tex",23,23,0,[],89,"The printed oriented scalars consist of thirteen ones and ten twos. Its 211 local terms involved 63 exact representatives; these records concern a separate list from the preceding 24."]]
data_keys="height485 matrix203 matrix215 matrix223 matrix411 matrix566 nine completed361 adaptive27 residual10 residual66 residual24 residual23".split()
data=json.loads(Path("integration/rows/certificates/lib-0244-cubic/pairings.json").read_text())
inputs=json.loads(Path("staging/root-remaining/lib-0244/data.json").read_text())
all_labels=[r["D"] for group in data.values() for r in group]
assert len(all_labels)==len(set(all_labels))==2623
integer_parameters=[30,51,60,69,85,102,106,116,132,142,150]
integer_fibres={x*(x-1) for x in integer_parameters}
assert integer_fibres <= {r["D"] for r in data["height485"] if r["pairing_rank"]==2}

def numbers(items): return ", ".join(str(x) for x in items)

def make(position, spec, key):
    label,file,count,n2,n4,zero,terms,edition_check=spec
    rows=sorted(data[key],key=lambda r:r["D"])
    expected={(2,2):n2,(4,4):n4,(2,0):len(zero)}
    assert Counter((r["quotient_dimension"],r["pairing_rank"]) for r in rows)==Counter({k:v for k,v in expected.items() if v})
    assert len(rows)==count and sum(r["local_terms"] for r in rows)==terms
    assert sorted(zero)==[r["D"] for r in rows if r["pairing_rank"]==0]
    statement=("Let A_D and C_D be the elliptic curves y²=x³+16D² and y²=x³−432D² over the rationals, with the degree-three isogeny φ having kernel generated by (0,4D) and its dual ψ. Write Sha(E) for the subgroup of H¹(ℚ,E) whose classes are trivial over every completion. "
        "Take D in the following set of positive cube-free coefficients: "+numbers(r["D"] for r in rows)+". "
        "Each D is the positive cube-free representative of ab(a−b) for coprime integers a,b with b positive, a different from zero and b, and max(|a|,b) at most 200. The isogeny kernel Sha(A_D)[φ] vanishes throughout. ")
    if n2:
        D2=[r["D"] for r in rows if (r["quotient_dimension"],r["pairing_rank"])==(2,2)]
        if n2==count:statement+="In every case "
        elif count<20:statement+="For D in {"+numbers(D2)+"}, "
        else:statement+="Outside the exceptions identified below, "
        statement+="Sha(A_D)[3∞] vanishes and Sha(C_D)[3∞] is the direct sum of two cyclic groups of order three. "
    if n4:
        D4=[r["D"] for r in rows if r["quotient_dimension"]==4]
        statement+=("For each listed D, " if n4==count else "At D in {"+numbers(D4)+"}, ")+"Sha(A_D)[3∞] vanishes and Sha(C_D)[3∞] is the direct sum of four cyclic groups of order three. "
    if zero:
        statement+="At D in {"+numbers(zero)+"}, Sha(A_D)[3] is the direct sum of two groups of order three and Sha(C_D)[9] is the direct sum of two groups of order nine. "
    if position>1:
        statement+="The listed coefficients are disjoint from those of the preceding pairing cohorts. "
    if not zero:
        statement+="The Cassels–Tate form on Sha(C_D)[ψ] is nondegenerate. "
    if position==1:
        statement+="For each coefficient the kernel Sha(C_D)[ψ] is a two-dimensional vector space over the field of three elements. "
    statement+="These conclusions about bounded torsion and the indicated primary groups hold without a finiteness assumption on either full Tate–Shafarevich group. Here [3∞] denotes the group of elements killed by some power of three."
    proof=("For each coefficient the finite table in the accompanying certificate gives a reduced parameter and an alternating matrix in a full quotient basis. The source descent supplies the exact Mordell–Weil ranks and complete rational images on the isogenous pair. For the multiplicative isogeny, combine the valuation vectors of its rational image with those of the complementary classes and eliminate modulo three. The combined rank is the entire Selmer dimension, and the selected classes contribute their full number independently. The dimension on the opposite side is exhausted by the complementary rational image, using the isogeny index identity: the two rational Kummer image dimensions sum to the rank plus one. Thus its Sha kernel is zero. "
       "For the remaining isogeny pairing choose a global cubic norm preimage for each row. Writing it as x+y∛D+z∛D², evaluate x³+Dy³+D²z³−3Dxyz and recover the indicated class. Apply the three-isogeny local Hilbert-symbol formula to this representative and each later basis element. At a split prime the cubic symbol is found by raising the unit residue ratio to (p−1)/3 and reading the resulting cube root of unity. At an inert prime use (p²−1)/3 in the quadratic residue extension and normalize by the local degree. At three use the alternating Hilbert pairing on the four coordinates of the local cube class. Summing the exponents modulo three gives an upper-triangular list. Its negative transpose supplies the remaining entries. "
       "The Cassels–Tate radical equals the image of Sha(A_D)[3], and its kernel there is the zero opposite isogeny kernel. If V=Sha(C_D)[ψ] has dimension d and matrix rank k, then Sha(A_D)[3] has dimension d−k. Also Sha(C_D)[3]=V. The intersection of V with 3Sha(C_D) has dimension d−k and equals 3Sha(C_D)[9]. The group killed by nine is therefore (ℤ/9)^(d−k) ⊕ (ℤ/3)^k. When k=d, any point of order greater than three would give an element of order nine, so the primary groups are completely determined. When k=0,d=2 this argument determines precisely the stated two torsion layers. "
       +edition_check)
    if position==1:
        statement+=" Both isogenous curves have known rank and complete rational Mordell–Weil bases. The two exceptional coefficients arise at −101/6 and −136/41, respectively, and all eleven integral-parameter models in the stated earlier finite subfamily occur in the 485 coefficients. The eleven integral parameters are 30, 51, 60, 69, 85, 102, 106, 116, 132, 142 and 150."
        proof+=" For the paired full bases this uses the separate Mordell–Weil saturation in the primary census, in addition to the finite isogeny pairing calculation."
    unit=inputs[position-1]
    assert unit["id"]=="E:GHOSTS_AND_BSD_runB:prop:"+label
    return dict(id=unit["id"],action="keep",title=unit["title"],statement=statement,proof=proof,
        stacks=dict(relation="new",tags=[],beside="0A2M"),
        literature=[dict(ref="VanBeekFisher2018",locator="Definition 1.2, Lemma 1.3, Theorem 2.11 and equation (9), local three-isogeny pairing",relation="uses")],
        origin="ours",searched="Compared the November primary finite coefficient table with the individually indexed December height-200 Selmer, point and pairing records, and the general cubic norm formula of van Beek and Fisher. The theorem here gives the specific finite model set and its groups.",
        source=[dict(ref="GhostsBSDRunBSelmer2026",locator=unit["statement_at"]+"; "+unit["proof_at"]),dict(ref="SelmerOggDec2026",locator="Independent height-200 point, space and multiplicative-pairing files, indexed by D, Selmer and Ogg checkpoint 08.")],
        uses=["E:SER_SELMER_OGG:prop-selmer-next-primary-layer","E:SER_SELMER_OGG:prop-selmer-height200-first-pairings"],
        check=["computation or formal certificate","Compared every coefficient and independently recomputed its rational curve point equations, exact norm identities, quotient basis ranks and all matrix entries from the archived local residues. Replayed the actual finite Hensel witnesses and recomputed all "+str(terms)+" local symbol entries in this cohort. "+edition_check],
        human_review="none recorded")

result=[make(i+1,s,k) for i,(s,k) in enumerate(zip(cohorts,data_keys))]
assert len(result)==13
print("\n".join(json.dumps(r,ensure_ascii=False) for r in result))
