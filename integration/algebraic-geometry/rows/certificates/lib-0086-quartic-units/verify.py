"""Recheck the copied December primary's rational units and all 16 local Kummer ranks with PARI."""
import json
from pathlib import Path
from cypari import pari

base = Path(__file__).resolve().parent
quartics = {"a":(4,2),"b":(1076,144722),"c":(-269,6725),"d":(-1076,4842),"e":(-1076,284602),"f":(269,6725),"g":(538,26900),"h":(-538,26900),"i1":(5,5),"i2":(1345,361805),"i3":(-55,605),"i4":(10,20),"i5":(-110,2420),"i6":(-14795,43778405),"i7":(2690,1447220),"i8":(-29590,175113620)}
p = 269
pari.allocatemem(600000000,silent=True)
pari("default(realprecision,100);setrand(269)")
output = {}
for label,(a,b) in quartics.items():
    path = base/"primary-inputs"/f"field_{label}.txt"
    rows = [pari(line) for line in path.read_text().splitlines() if line.strip()]
    pari("Xpoly="+str(rows[0].Polrev()))
    pari("Qpoly=x^4+"+str(a)+"*x^2+"+str(b))
    assert pari("C=polcompositum(x^3-269,Qpoly,1)[1];C[1]==Xpoly && C[2]^3==269 && subst(Qpoly,x,C[3])==0 && C[3]+C[4]*C[2]==Mod(x,Xpoly)")==1
    pari("nfmodel=nfinit(Xpoly)")
    signature = list(map(int,pari("nfmodel.sign")))
    discr = abs(int(pari("nfmodel.disc")))
    assert signature == list(map(int,rows[1][:2])) and discr == int(rows[1][2])
    assert int(pari("nfrootsof1(nfmodel)[1]"))==int(rows[1][3])
    r = sum(signature)-1
    assert len(rows)-2==r
    # In each completion kill the residue unit by a prime-to-269 power. The truncated
    # logarithm lives in J / 269 J, where J is the radical of 269 in the integer ring.
    # Its kernel contains all 269th powers. This supplies an independent additive test.
    pari("zzpr=idealprimedec(nfmodel,269);zzrad=matid(poldegree(Xpoly));zzexpo=1;zzemax=1;for(j=1,#zzpr,zzrad=idealmul(nfmodel,zzrad,zzpr[j]);zzexpo=lcm(zzexpo,269^zzpr[j].f-1);zzemax=max(zzemax,zzpr[j].e));zzmod=269*zzrad")
    def red(x):
        return pari.nfeltreduce(pari("nfmodel"),x,pari("zzmod"))
    def mult(x,y):
        return red(pari.nfeltmul(pari("nfmodel"),x,y))
    one = pari.nfalgtobasis(pari("nfmodel"),1)
    logs=[]
    for vec in rows[2:]:
        pari("unitelt=Mod("+str(vec.Polrev())+",Xpoly)")
        assert pari("denominator(nfalgtobasis(nfmodel,unitelt))==1 && abs(nfeltnorm(nfmodel,unitelt))==1")==1
        e = int(pari("zzexpo"))
        baseunit = red(pari("nfalgtobasis(nfmodel,unitelt)"))
        acc = one
        while e:
            if e%2: acc=mult(acc,baseunit)
            e//=2
            if e: baseunit=mult(baseunit,baseunit)
        y=red(acc-one)
        power=y
        lg=one-one
        for k in range(1,int(pari("zzemax"))+1):
            lg=red(lg+((-1)**(k-1)*pow(k,-1,p))*power)
            power=mult(power,y)
        assert all(int(v)==0 for v in power)
        coord=pari.matsolve(pari("zzrad"),lg)
        assert all(v.denominator()==1 for v in coord)
        logs.append([int(v)%p for v in coord])
    size=len(logs[0])
    mat=pari.matrix(size,r,[logs[col][row] for row in range(size) for col in range(r)])
    rank=int(pari.matrank(mat.Mod(p))); assert rank==r
    damaged=pari.matrix(size,r,[0 if col==0 else logs[col][row] for row in range(size) for col in range(r)])
    assert int(pari.matrank(damaged.Mod(p)))==r-1
    output[label]=dict(quartic_coefficients=[a,b],signature=signature,discriminant=discr,unit_rank=r,rank_mod_269=rank,negative_control_rank=r-1,max_local_ramification=int(pari("zzemax")),log_columns_mod_269=logs)
    (base/'results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(label,rank,flush=True)
