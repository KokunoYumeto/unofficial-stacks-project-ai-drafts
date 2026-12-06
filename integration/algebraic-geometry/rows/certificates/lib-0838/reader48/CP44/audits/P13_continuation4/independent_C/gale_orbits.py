"""Exact signed-configuration equivalence in rank three, independent code."""
import itertools as it
import json
import math
from collections import Counter,defaultdict
from pathlib import Path
from gale_enumeration import det,canon,ROOT

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def dot(a,b): return sum(x*y for x,y in zip(a,b))

def signature(B):
    sig=[]
    for i,v in enumerate(B):
        sig.append((math.gcd(*v),tuple(sorted(Counter(abs(det(v,B[j],B[k])) for j in range(len(B)) for k in range(j+1,len(B)) if i not in (j,k)).items()))))
    return sig

def global_signature(B):
    return tuple(sorted(signature(B)))

def parity(p):
    return -1 if sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2 else 1

def isomorphisms(B,C,stop_odd=False,first=False):
    B=list(map(tuple,B));C=list(map(tuple,C));n=len(B)
    bs=signature(B);cs=signature(C)
    if sorted(bs)!=sorted(cs): return []
    cb=defaultdict(list)
    for j,s in enumerate(cs): cb[s].append(j)
    basis=min((I for I in it.combinations(range(n),3) if det(*(B[i] for i in I))),key=lambda I:math.prod(len(cb[bs[i]]) for i in I))
    f0,f1,f2=(B[i] for i in basis);d=det(f0,f1,f2)
    adj=[cross(f1,f2),cross(f2,f0),cross(f0,f1)]
    coords=[tuple(dot(row,v) for row in adj) for v in B]
    lookup={canon(v):i for i,v in enumerate(C)}
    result=[]
    for inds in it.product(*(cb[bs[i]] for i in basis)):
        if len(set(inds))<3 or abs(det(*(C[i] for i in inds)))!=abs(d): continue
        for sg in it.product((-1,1),repeat=3):
            images=[tuple(s*x for x in C[i]) for i,s in zip(inds,sg)]
            M=[[sum(images[k][i]*adj[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
            if any(x%d for row in M for x in row): continue
            M=[[x//d for x in row] for row in M]
            perm=[];signs=[]
            for v in B:
                w=tuple(dot(row,v) for row in M);cw=canon(w)
                if cw not in lookup: break
                perm.append(lookup[cw]);signs.append(1 if w==cw else -1)
            else:
                assert len(set(perm))==n
                item={'matrix':M,'permutation':perm,'signs':signs,'orientation':parity(perm)}
                result.append(item)
                if first or (stop_odd and item['orientation']==-1): return result
    return result

def main():
    raw=json.loads((ROOT/'gale_enumeration_raw.json').read_text())
    unique={tuple(sorted(tuple(canon(v)) for v in B)) for r in raw for B in r['sets']}
    classes=[];filtered=0;classifications=[]
    for B in sorted(unique):
        g=math.gcd(*(abs(det(*T)) for T in it.combinations(B,3)))
        if g!=1: filtered+=1;continue
        sig=global_signature(B)
        for ci,cl in enumerate(classes):
            iso=isomorphisms(B,cl['B'],first=True) if sig==cl['_sig'] else []
            if iso:
                cl['multiplicity']+=1
                classifications.append({'B':B,'class_number':ci+1,'isomorphism':iso[0]})
                break
        else:
            aut=isomorphisms(B,B)
            cl={'B':B,'multiplicity':1,'automorphisms':aut,'orientation_reversing':any(a['orientation']<0 for a in aut),'_sig':sig}
            classes.append(cl)
            classifications.append({'B':B,'class_number':len(classes),'isomorphism':isomorphisms(B,B,first=True)[0]})
            print('class',len(classes),'aut',len(aut),'odd',cl['orientation_reversing'],flush=True)
    for cl in classes: del cl['_sig']
    result={'unique_coordinate_sets':len(unique),'nonsaturated_discarded':filtered,'classes':classes,'classifications':classifications}
    (ROOT/'gale_orbits_output.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('counts',len(unique),filtered,len(classes),sum(not c['orientation_reversing'] for c in classes),flush=True)

if __name__=='__main__': main()
