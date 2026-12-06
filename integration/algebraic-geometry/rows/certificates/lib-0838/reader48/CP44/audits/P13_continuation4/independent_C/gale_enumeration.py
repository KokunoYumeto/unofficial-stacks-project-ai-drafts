"""Independent rank-three bounded-minor enumeration, written from definitions.
No project producing proof/checker has been read. GPT-6 Astra Pro, same model,
fresh statement-only reconstruction. Integer arithmetic throughout.
"""
import itertools as it
import json
import math
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])

def canon(v):
    v=tuple(v)
    return tuple(-x for x in v) if next((x for x in v if x),0)<0 else v

def hnfs(d):
    for a in range(1,d+1):
        if d%a: continue
        for b in range(1,d//a+1):
            if d%(a*b): continue
            c=d//a//b
            for x,y,z in it.product(range(b),range(c),range(c)):
                yield ((a,0,0),(x,b,0),(y,z,c))

def candidates(F,d):
    bounds=[sum(abs(v[i]) for v in F) for i in range(3)]
    return sorted({canon(v) for v in it.product(*(range(-q,q+1) for q in bounds))
       if any(v) and all(abs(det(*(list(F[:i])+[v]+list(F[i+1:]))))<=d for i in range(3))})

def enumerate_frame(F,d,target=12):
    base=set(map(canon,F))
    C=[v for v in candidates(F,d) if v not in base]
    compatible={i:{j for j in range(len(C)) if j!=i and all(abs(det(C[i],C[j],f))<=d for f in F)} for i in range(len(C))}
    # Every output includes the prescribed maximum-determinant frame.
    nodes=0; outputs=[]; maximum=3
    def walk(chosen,poss):
        nonlocal nodes,maximum
        nodes+=1
        maximum=max(maximum,len(chosen)+3)
        if len(chosen)+3>=target:
            outputs.append(sorted(list(F)+[C[i] for i in chosen]))
        if len(chosen)+3+len(poss)<target: return
        while poss:
            v=poss.pop()
            nxt=[w for w in poss if w in compatible[v] and all(abs(det(C[u],C[v],C[w]))<=d for u in chosen)]
            if len(chosen)+4+len(nxt)>=target:
                walk(chosen+[v],nxt)
    walk([],list(range(len(C))))
    return {'frame':F,'candidate_count':len(C)+3,'nodes':nodes,'maximum_reached':maximum,'sets':outputs}

def main():
    report=[]
    for d in (1,2,3):
        for F in hnfs(d):
            start=time.time();r=enumerate_frame(F,d)
            print(d,F,r['candidate_count'],r['nodes'],r['maximum_reached'],len(r['sets']),round(time.time()-start,3),flush=True)
            report.append({'d':d,**r})
    (ROOT/'gale_enumeration_raw.json').write_text(json.dumps(report,sort_keys=True)+'\n')

if __name__=='__main__': main()
