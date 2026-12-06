#!/usr/bin/env python3
"""Print all numerical inputs of the 26 Voronoi fillings in a TeX appendix.

Run beside the two delivered JSON input files:
python make_numerical_appendix.py OUTPUT_TEX
The appendix includes the full old and new Gram matrices, the ambient basis,
all minimum vectors by an explicit basis formula, and every reflection.
"""
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
old = json.loads((HERE / 'k12_ternary_glue_form_data.json').read_text())
new = json.loads((HERE / 'k12_ternary_coface_data.json').read_text())
assert len(old) == len(new) == 26

def matrix(a):
    return r'\begin{pmatrix}' + '\n' + r' \\'.join('&'.join(map(str, row)) for row in a) + '\n' + r'\end{pmatrix}'

def vector(a):
    return '(' + ','.join(map(str, a)) + ')'

def rank(a):
    a = [[F(x) for x in row] for row in a]
    r = 0
    for j in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        x = a[r][j]
        a[r] = [v / x for v in a[r]]
        for i in range(r + 1, len(a)):
            x = a[i][j]
            if x:
                a[i] = [u - x*v for u, v in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r

def enumerate_minima(h, denominator):
    n = len(h)
    q = [[F(x, denominator) for x in row] for row in h]
    ell = [[F(i == j) for j in range(n)] for i in range(n)]
    delta = []
    for i in range(n):
        d = q[i][i] - sum(ell[i][k]**2 * delta[k] for k in range(i))
        assert d > 0
        delta.append(d)
        for j in range(i + 1, n):
            ell[j][i] = (q[j][i] - sum(ell[j][k]*ell[i][k]*delta[k] for k in range(i))) / d
    assert all(q[i][j] == sum(ell[i][k]*delta[k]*ell[j][k] for k in range(n))
               for i in range(n) for j in range(n))
    z = [0] * n
    found = []
    nodes = 0
    def descend(i, used):
        nonlocal nodes
        nodes += 1
        if i < 0:
            if any(z):
                found.append(tuple(z))
            return
        remaining = 1 - used
        shift = sum(ell[j][i]*z[j] for j in range(i + 1, n))
        a, b = shift.numerator, shift.denominator
        radius2 = remaining*b*b/delta[i]
        radius = isqrt(radius2.numerator // radius2.denominator)
        lower = -((radius + a)//b)
        upper = (radius - a)//b
        for k in range(lower, upper + 1):
            z[i] = k
            term = delta[i]*(F(k) + shift)**2
            assert term <= remaining
            descend(i - 1, used + term)
    descend(n - 1, F(0))
    return set(found), nodes, min(delta)

head = r'''\section{Complete numerical data for the twenty-six fillings}
\label{sec-voronoi-numerical-data}

This appendix specifies every integer entering the twenty-six rank-ten boundary constructions.
Indices in the tables start at one.
For each template, the minimum-generated lattice has basis \(f_1,\ldots,f_{10}\); its thirteen minimum representatives are the ten basis vectors followed by the three columns of the displayed matrix \(A\).
The ambient lattice has basis matrix \(D/3\) in those coordinates, where \(D\) is \(3I_{10}\) with its first column replaced by the displayed column \(u\).
Thus the ambient coordinates of all thirteen representatives are
\[
V=3D^{-1}[I_{10}\ A].
\]
Every entry of \(V\) is integral and \(\det(D/3)=1/3\).
The displayed \(3\)-by-\(13\) matrix \(B\) has \(BV^t=0\), where the representatives are read as columns in \(V\); equivalently \(VB^t=0\).
The row \(c\) specifies the glue by \(\sum_j c_jv_j^{L_0}/3\) modulo \(L_0\).
The formula for \(D\) and this glue description give the same ambient lattice.

The form \(H_0/d_0\) has precisely the thirteen pairs in \(V\).
The form \(H_1/d_1\) has those pairs and the extra pair \(w\).
All Gram matrices below are in the ambient basis.
In each reflection row \((j,a,b,\epsilon;\nu)\), the functional in the body is \(\varphi=\nu/3\), and
\[
g_j=I+(\epsilon v_b-v_a)\nu/3.
\]
Direct multiplication gives integral entries, \(g_j^2=I\), \(g_jv_a=\epsilon v_b\), \(g_jv_b=\epsilon v_a\), and fixes every other retained old vector and \(w\).
The set \(J\) lists the deleted indices for which the remaining old vectors together with \(w\) have vector rank nine.

\subsection{The exact finite procedure}

For a displayed Gram matrix \(Q\), define a lower unitriangular matrix \(\ell\) and positive pivots by
\[
\delta_i=Q_{ii}-\sum_{k<i}\ell_{ik}^2\delta_k,
\qquad
\ell_{ji}=\frac{Q_{ji}-\sum_{k<i}\ell_{jk}\ell_{ik}\delta_k}{\delta_i}
\quad(j>i).
\]
These rational operations give \(Q=\ell\operatorname{diag}(\delta_i)\ell^t\).
All pivots in the fifty-two forms printed below exceed \(2^{-20}\).
Their complete vectors of norm at most one are determined by the following bounded recursion.
At step \(i\), fix \(z_{i+1},\ldots,z_{10}\), let \(E\) be one minus their accumulated square terms, and write
\(\sum_{j>i}\ell_{ji}z_j=a/b\), with \(b>0\).
Set
\[
R_i=\left\lfloor\sqrt{\left\lfloor E b^2/\delta_i\right\rfloor}\right\rfloor,
\qquad
\left\lceil\frac{-R_i-a}{b}\right\rceil
\leq z_i\leq
\left\lfloor\frac{R_i-a}{b}\right\rfloor.
\]
Start at \(i=10,E=1\), visit each integer in this interval, subtract \(\delta_i(z_i+a/b)^2\), and descend to \(i-1\).
At \(i=0\), record the vector unless it is zero.
The identity
\(Q[z]=\sum_i\delta_i(z_i+\sum_{j>i}\ell_{ji}z_j)^2\)
proves that the recursion visits every vector of norm at most one and no others.
The integer square-root endpoints are exact because \(bz_i+a\) is integral.
This proves completeness without a finite-box or rounding assumption.
The numbers of recursion nodes, including the initial and terminal calls, are printed for each form.

Ordinary rational row reduction of the upper-triangular entries of \(v_jv_j^t\) gives ranks thirteen and fourteen respectively.
The relations \(VB^t=0\), the glue identity, the facet ranks and every reflection identity are equalities of the printed integers after multiplication by the displayed denominators.
Together with the finite color enumeration in the body, these calculations give all minimum, lattice and orientation assertions used for the fillings.
'''
pieces = [head]
reports = []
for x, y in zip(old, new):
    ident = (x['record'], x['orbit'])
    assert ident == (y['record'], y['orbit'])
    d = x['ambient_basis_numerator']
    u = [d[i][0] for i in range(10)]
    assert u[0] == 1
    assert all(d[i][j] == 3*int(i == j) for i in range(10) for j in range(1,10))
    vm = x['Lmin_vectors']
    vv = x['minimum_vectors']
    assert vm[:10] == [[int(i == j) for i in range(10)] for j in range(10)]
    assert y['minimum_vectors'][:13] == vv
    assert y['minimum_vectors'][13] == y['new_vector']
    assert all(sum(d[i][k]*vv[j][k] for k in range(10)) == 3*vm[j][i]
               for i in range(10) for j in range(13))
    b = x['gale_columns']
    assert all(sum(b[j][i]*vm[j][k] for j in range(13)) == 0
               for i in range(3) for k in range(10))
    glue = [sum(x['colors'][j]*vm[j][i] for j in range(13)) for i in range(10)]
    assert all((glue[i] - u[i]) % 3 == 0 for i in range(10))
    finds0, nodes0, pivot0 = enumerate_minima(x['integer_gram'], x['gram_denominator'])
    finds1, nodes1, pivot1 = enumerate_minima(y['integer_gram'], y['gram_denominator'])
    assert pivot0 > F(1,2**20) and pivot1 > F(1,2**20)
    for finds, vectors, expected_rank in [(finds0, vv, 13), (finds1, y['minimum_vectors'], 14)]:
        assert finds == {tuple(s*t for t in v) for v in vectors for s in [-1,1]}
        assert rank([[v[i]*v[j] for i in range(10) for j in range(i,10)] for v in vectors]) == expected_rank
    rows = []
    seen = set()
    for z in y['facet_reflections']:
        j,a,b_,eps,nu = z['deleted'],z['a'],z['b'],z['sign'],z['phi_ambient_numerator']
        assert j not in seen
        seen.add(j)
        change = [eps*vv[b_][i]-vv[a][i] for i in range(10)]
        g = [[F(int(i==k)) + F(change[i]*nu[k],3) for k in range(10)] for i in range(10)]
        assert all(t.denominator == 1 for row in g for t in row)
        assert all(sum(g[i][k]*g[k][l] for k in range(10)) == int(i==l) for i in range(10) for l in range(10))
        for k,v in enumerate(y['minimum_vectors']):
            if k == j:
                continue
            target = [eps*t for t in vv[b_]] if k==a else [eps*t for t in vv[a]] if k==b_ else v
            assert [sum(g[i][l]*v[l] for l in range(10)) for i in range(10)] == target
        rows.append(f'{j+1}&{a+1}&{b_+1}&{eps}&$'+vector(nu)+r'$\\')
    for j in y['relative_facets']:
        assert j not in seen
        seen.add(j)
        assert rank([v for k,v in enumerate(y['minimum_vectors']) if k!=j]) == 9
    assert seen == set(range(13))
    a = [[vm[10+j][i] for j in range(3)] for i in range(10)]
    identstr = f'{ident[0]}.{ident[1]}'
    pieces += [r'\clearpage'+'\n'+r'\subsection{Template '+identstr+'}\n',
               r'\label{data-voronoi-'+identstr+'}\n',
               r'\[u^t='+vector(u)+r',\qquad w^t='+vector(y['new_vector'])+r'.\]'+'\n',
               r'\[A='+matrix(a)+r',\qquad c='+vector(x['colors'])+r'.\]'+'\n',
               r'{\scriptsize\setlength{\arraycolsep}{2.3pt}'+'\n',
               r'\[B='+matrix(list(map(list,zip(*x['gale_columns']))))+r'.\]'+'\n',
               r'\[d_0='+str(x['gram_denominator'])+r',\qquad H_0='+matrix(x['integer_gram'])+r'.\]'+'\n',
               r'\[d_1='+str(y['gram_denominator'])+r',\qquad H_1='+matrix(y['integer_gram'])+r'.\]'+'\n}\n',
               'The two exact searches visit '+str(nodes0)+' and '+str(nodes1)+' nodes; their nonzero outputs consist of '+str(len(finds0))+' and '+str(len(finds1))+' signed vectors.\n',
               r'\clearpage'+'\n'+r'\paragraph{Facet maps for Template '+identstr+'.}\n',
               r'The relative indices are $J=\{'+','.join(str(j+1) for j in y['relative_facets'])+r'\}$. Every other old-ray deletion has the following integral reflection.'+'\n',
               r'\begin{center}\scriptsize\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.3}'+'\n',
               r'\begin{tabular}{rrrrl}\toprule $j$&$a$&$b$&$\epsilon$&$\nu$\\\midrule'+'\n',
               '\n'.join(rows), '\n'+r'\bottomrule\end{tabular}\end{center}'+'\n',
               r'These maps exchange the indicated pair and fix the new vector. The facet obtained by deleting $w$ is the unique full-rank facet with nonzero orientation coinvariant; its boundary coefficient is one after orientation.'+'\n']
    reports.append({'record':ident[0],'orbit':ident[1],'old_nodes':nodes0,'coface_nodes':nodes1,
                    'old_signed_minima':len(finds0),'coface_signed_minima':len(finds1),
                    'smallest_pivot_old':str(pivot0),'smallest_pivot_coface':str(pivot1),
                    'reflection_count':len(rows),'relative_count':len(y['relative_facets'])})

target = Path(sys.argv[1]).resolve()
target.write_text('\n'.join(pieces))
receipt = {'output':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
           'templates':len(reports),'verification':'PASS exact matrices, glue, minima, quadratic ranks, reflections and relative ranks',
           'reports':reports}
target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='reports'},indent=2))
