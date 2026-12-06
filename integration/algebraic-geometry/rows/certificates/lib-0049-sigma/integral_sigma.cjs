"use strict";
// Exact Hurwitz determinant for the integral parameter t=-x^3/y.
//
// Each array entry is a derivative at zero, i.e. the coefficient of u^n/n!.
// In the Sato frame, [T^r] A^{-a}=a(-1)^{r-1} binom(7r-a-1,r-1)/r.
function binomial(n,k){
    let result=1n;
    for(let j=1;j<=k;j++)result=result*BigInt(n+1-j)/BigInt(j);
    return result;
}
function determinantJets(d,N,L){
    const comb=Array.from({length:N+1},(_,n)=>Array.from({length:n+1},(_,k)=>binomial(n,k)));
    const singleton=(n,v)=>new Map(v===0n?[]:[[n,v]]);
    const put=(f,n,x)=>{if(x===0n)f.delete(n);else f.set(n,x);};
    function add(f,g,sign=1n){
        const h=new Map(f);
        for(const [n,c] of g)put(h,n,(h.get(n)||0n)+sign*c);
        return h;
    }
    function product(f,g){
        const h=new Map();
        for(const [i,a] of f)for(const [j,b] of g){
            const n=i+j;if(n<=N)put(h,n,(h.get(n)||0n)+comb[n][i]*a*b);
        }
        return h;
    }
    function inverse(f){
        const c=f.get(0);if(c!==1n && c!==-1n)throw Error("nonintegral pivot");
        const h=singleton(0,c);
        for(let n=1;n<=N;n++){
            let v=0n;
            for(const [i,a] of f)if(i>0 && i<=n)v+=comb[n][i]*a*(h.get(n-i)||0n);
            put(h,n,-v*c);
        }
        return h;
    }
    const A=Array.from({length:L},()=>Array.from({length:L},()=>new Map()));
    for(let j=0;j<L;j++){
        const nj=j===0?0:j===1?2:j===2?4:j+3, a=Math.floor(nj/2);
        for(let r=0;r<=Math.floor((d*N-6)/14);r++){
            const numerator=r===0?1n:BigInt(a)*(r%2===0?-1n:1n)*binomial(7*r-a-1,r-1);
            const den=r===0?1n:BigInt(r);
            if(numerator%den!==0n)throw Error("nonintegral frame");
            for(let k=1;k<=L;k++){
                const m=2-nj+14*r+k;
                if(m>=0 && m<=d*N && m%d===0)put(A[k-1][j],m/d,numerator/den);
            }
        }
    }
    let acc=singleton(0,1n),sign=1n;
    for(let j=0;j<L-2;j++){
        let col=-1,row=-1;
        scan:for(let r=j;r<L;r++)for(let c=j;c<L;c++){
            const v=A[r][c].get(0);if(v===1n || v===-1n){row=r;col=c;break scan;}
        }
        if(row<0)throw Error("missing unit pivot");
        if(row!==j){[A[j],A[row]]=[A[row],A[j]];sign=-sign;}
        if(col!==j){for(const r of A)[r[j],r[col]]=[r[col],r[j]];sign=-sign;}
        const pivot=A[j][j],inv=inverse(pivot);acc=product(acc,pivot);
        for(let r=j+1;r<L;r++){
            if(!A[r][j].size)continue;
            const factor=product(A[r][j],inv);
            for(let c=j+1;c<L;c++)if(A[j][c].size)A[r][c]=add(A[r][c],product(factor,A[j][c]),-1n);
        }
    }
    const j=L-2;
    const reduced=add(product(A[j][j],A[j+1][j+1]),product(A[j+1][j],A[j][j+1]),-1n);
    const jets=[...product(acc,reduced)].sort((a,b)=>a[0]-b[0]);
    // Normalization sigma_q(u)=4 sigma_B(u/2).
    return jets.map(([n,x])=>{
        const numerator=4n*x*sign,den=2n**BigInt(n);
        if(numerator%den!==0n)throw Error("nonintegral normalized jet");
        return [n,(numerator/den).toString()];
    });
}
function main(){
    const result=[];
    for(const [d,N] of [[5,18],[3,30]])for(const L of [90,104])result.push({d,N,L,jets:determinantJets(d,N,L)});
    return result;
}

const entries=main();
const expected=[[4,"2"],[18,"-19250"]],second=[[2,"-2"],[16,"-10206"],[30,"61091268714"]];
for(const row of entries){
    if(JSON.stringify(row.jets)!==JSON.stringify(row.d===5?expected:second))throw Error("different exact jet list");
}
console.log(JSON.stringify(entries,null,2));
