"""Check both historical domains against the explicit exceptional set in lib-0312."""
import json
out={}
for p in (5,7,11,13,17):
    stop=(p*p-1)//2
    excluded={p*p-b for b in range(1,p-1)}|{p*p-(p+1)*b for b in range(1,(p-2)//3+1)}|{k for k in range(stop+1,p*p) if k%p==(p+1)//2}
    shared=extra=0
    for r in range(5):
        for k in range(2,p*p+1):
            if k<=stop:
                assert k not in excluded
                old=r+2+(k%p==0 and k!=p)
                exponent,unit=r,k
                while unit%p==0:unit//=p;exponent+=1
                new=exponent+1+(unit!=1)
                assert new==old
                shared+=1
            elif k%p and k not in excluded:extra+=1
    out[p]={'shared':shared,'new_units':extra,'exceptional':sorted(excluded)}
assert sum(r['shared'] for r in out.values())==1595
assert sum(r['new_units'] for r in out.values())==1100
print(json.dumps(out,indent=2))
