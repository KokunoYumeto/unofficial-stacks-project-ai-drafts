"""Compute normalized mod-two bar boundaries of six identity-adjoined rectangular bands."""
import itertools,json
from pathlib import Path
def run(rows,columns):
    band=list(range(rows*columns))
    def product(i,j):return i//columns*columns+j%columns
    def faces(word):
        return [word[1:]]+[word[:i]+(product(word[i],word[i+1]),)+word[i+2:] for i in range(len(word)-1)]+[word[:-1]]
    old={():0};old_diff=[0];ranks=[0];r2=[]
    for degree in range(1,5):
        pivots={};differentials=[];words={}
        for word in itertools.product(band,repeat=degree):
            face=0
            for f in faces(word):face^=1<<old[f]
            second=0;v=face
            while v:
                b=v&-v;second^=old_diff[b.bit_length()-1];v-=b
            assert not second
            words[word]=len(differentials);differentials.append(face)
            while face:
                i=face.bit_length()-1
                if i not in pivots:pivots[i]=face;break
                face^=pivots[i]
        ranks.append(len(pivots));old=words;old_diff=differentials
    betti=[len(band)**n-ranks[n]-ranks[n+1] for n in range(4)]
    assert betti==[1,0,(rows-1)*(columns-1),0]
    return dict(rows=rows,columns=columns,differential_ranks=ranks[1:],betti_through_3=betti)
out=[run(r,c) for r,c in [(1,1),(1,3),(2,2),(2,3),(3,2),(3,3)]]
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
print([(x['rows'],x['columns'],x['betti_through_3']) for x in out])
