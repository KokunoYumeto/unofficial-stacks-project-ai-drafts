function markedDivisibilitySieve(candidates,limit=499){
 const rem=(n,p)=>((n%p)+p)%p;
 function makePrime(p){const inv=Array(p).fill(0);inv[1]=1;for(let i=2;i<p;i++)inv[i]=p-Math.floor(p/i)*inv[p%i]%p;
  const sq=Array.from({length:p},()=>[]);for(let i=0;i<p;i++)sq[i*i%p].push(i);
  const iso=Array(p),bases=[];for(let b=1;b<p;b++)if(!iso[b]){bases.push(b);for(let r=1;r<p;r++){const d=b*((r*r%p)*r%p)%p;if(!iso[d])iso[d]=[b,r]}}
  function add(P,Q){if(P<0)return Q;if(Q<0)return P;const x=Math.floor(P/p),y=P%p,X=Math.floor(Q/p),Y=Q%p;
    let m;if(x===X){if((y+Y)%p===0)return -1;m=(3*x*x%p)*inv[2*y%p]%p}else m=rem(Y-y,p)*inv[rem(X-x,p)]%p;
    const nx=rem(m*m-x-X,p),ny=rem(m*(x-nx)-y,p);return nx*p+ny}
  const groups=new Map();
  for(const b of bases){const T=4*b%p,tors=[-1,T,(p-T)%p],ok=new Set(tors),Bs=16*b*b%p;let order=1;
    for(let x=0;x<p;x++)for(const y of sq[(x*(x*x%p)+Bs)%p]){
      order++;const P=x*p+y,S=add(add(P,P),P);for(const t of tors)ok.add(add(S,t));
    }
    if(order%ok.size||!ok.has(-1))throw Error("finite subgroup index");
    groups.set(b,{ok,quotient:order/ok.size});
  }
  return {p,inv,iso,groups}
 }
 const all=candidates.map(r=>{const [d,a,b,k]=r,q=Math.round(Math.cbrt(a*b*(a-b)/d));if(d*q**3!==a*b*(a-b))throw Error("not a cube");return {d,a,b,k,q}});
 let open=all;const resolved=[],counts=[];
 for(let prime=5;prime<=limit&&open.length;prime++){
  let composite=false;for(let v=2;v*v<=prime;v++)if(prime%v===0){composite=true;break}if(composite)continue;
  const {p,inv,iso,groups}=makePrime(prime);if([...groups.values()].every(g=>g.quotient===1))continue;
  const rest=[];let newAtPrime=0;
  for(const item of open){const {a,b,d,k,q}=item;
   if(d%p===0||b%p===0){rest.push(item);continue}
   const [base,r]=iso[d%p],subgroup=groups.get(base);
   const scale=inv[r],x=rem((4*(d%p)*rem(q,p)%p)*inv[b%p]%p*(scale*scale%p),p),
    y=rem((4*(d%p)*rem(2*a-b,p)%p)*inv[b%p]%p*((scale*scale%p)*scale%p),p);
   if(rem(y*y-x*(x*x%p)-16*base*base,p)!==0)throw Error("specialization");
   if(subgroup.ok.has(x*p+y))rest.push(item);else{resolved.push([a,b,d,k,p,base,r,x,y,subgroup.quotient]);newAtPrime++}
  }
  if(newAtPrime)counts.push([prime,newAtPrime]);open=rest;
 }
 return {candidates:all.length,cleared:resolved.length,remaining:open,counts,certificates:resolved}
}
function verifyTripleExclusions(rows) {
 const cache=new Map(), histogram={};
 function mod(n,p){return ((n%p)+p)%p}
 function pow(a,n,p){let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r}
 function imageAbscissas(p,d){const key=p+":"+d;if(cache.has(key))return cache.get(key);const B=16*d*d%p,set=new Set();
  for(let x=0;x<p;x++){
   const X3=pow(x,3,p),Y2=(X3+B)%p;
   if(Y2&&pow(Y2,(p-1)/2,p)!==1)continue;
   const psi=mod(3*x*X3+12*B*x,p);if(!psi)continue;
   const v=psi*psi%p,adj=mod(X3*X3+20*B*X3-8*B*B,p);
   set.add(mod(x*v-8*Y2*adj,p)*pow(v,p-2,p)%p);
  }
  cache.set(key,set);return set;
 }
 const seen=new Set();
 for(const [a,b,D,k,p] of rows){
  if(k<1||D%p===0||b%p===0||p<5)throw Error("bad witness");
  for(let t=2;t*t<=p;t++)if(p%t===0)throw Error("composite witness");
  const mark=a+"/"+b;if(seen.has(mark))throw Error("duplicate parameter");seen.add(mark);
  const d=D%p,q=Math.round(Math.cbrt(a*b*(a-b)/D));if(D*q**3!==a*b*(a-b))throw Error("incorrect cube representative");
  const ratio=pow(b,p-2,p),x=mod(4*d*q,p)*ratio%p,y=mod(4*d*(2*a-b),p)*ratio%p;
  if(mod(y*y-x*x*x-16*d*d,p)!==0||x===0)throw Error("bad affine mark");
  const all=imageAbscissas(p,d),ix=pow(x,p-2,p);
  const first=mod(y-4*d,p)*ix%p,second=mod(y+4*d,p)*ix%p;
  if([x,mod(first*first-x,p),mod(second*second-x,p)].some(X=>all.has(X)))throw Error("a triple survives");
  histogram[p]=(histogram[p]??0)+1;
 }
 return {parameters:seen.size,finiteCurves:cache.size,histogram};
}
if (typeof module !== 'undefined') module.exports = {markedDivisibilitySieve, verifyTripleExclusions};
