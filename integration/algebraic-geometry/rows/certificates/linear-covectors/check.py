from itertools import product
import json

def compositions(total, n):
    if n==1:
        yield (total,)
        return
    for a in range(total+1):
        for tail in compositions(total-a,n-1):
            yield (a,)+tail

def replay():
    checked=0
    for b in range(2,6):
        for e in range(1,5):
            q=2**e
            for alpha in compositions(q,b):
                if max(alpha)==q:
                    continue
                for i in range(b):
                    output=list(alpha)
                    output[i]+=q
                    assert [j for j,t in enumerate(output) if t>=q]==[i]
                    checked+=1
    return {'dimensions':[2,3,4,5],'Frobenius_exponents':[1,2,3,4],'nonpure_coefficient_uniqueness_tests':checked}
if __name__=='__main__':print(json.dumps(replay(),sort_keys=True))
