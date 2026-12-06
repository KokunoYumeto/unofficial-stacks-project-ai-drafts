function compareCaps() {
 const seen=new Set(); let cases=0, switched=0;
 function inspect(p,E,b,w,q,h,c) {
  const M=p*p-1n,theta=(p+1n)*E-b,T=M*p**q*w;
  const Hx=(p-1n)*p**(2n*h)*theta, Hy=(p-1n)*p**(2n*h+1n)*w;
  const V=M*p**(2n*h+c)*E, H=Hx<Hy?Hx:Hy;
  let previous,previousSign=null,changed=false;
  for(let a=1n;a<=q;a++){
   const k=h-a+1n, A=p**(2n*k-1n)*theta-b, B=(p**(2n*k)-1n)*w;
   const lo=A<B?A:B, hi=A>B?A:B;
   const cap=(p-1n)*p**(a-1n)*lo-1n;
   const sign=A<B?"X":"Y"; seen.add(sign);
   if(previousSign!==null && sign!==previousSign)changed=true; previousSign=sign;
   if(lo<=0n||hi>=(p+1n)*lo||T+cap>=H||T+cap>=V||cap<=T)throw Error("absolute cap");
   if(previous!==undefined && (previous<=T+cap || previous-(p**(a-1n)-1n)*hi<=cap))
     throw Error("normalization margin");
   const seed=T-M*p**(a-1n)*b;
   if(seed<=0n||seed>=cap)throw Error("seed");
   previous=cap;
  }
  if(changed)switched++;cases++;
 }
 for(const p of [5n,7n,11n]) {
   const q=10n,c=3n;
   for(let E=8n;E<=21n;E++) for(let w=2n;w<E;w++) for(let b=E+1n;b<p*w&&b<p*E;b+=3n){
    if(b%p===0n)continue;
    inspect(p,E,b,w,q,q+2n,c);
   }
   // Special numerical weights give opposite minima at k=3 and k=4.
   const w=p**6n, step=(2n*p**5n+p)/(p+1n), E=w+step, b=(p+1n)*E-p*w-1n;
   inspect(p,E,b,w,q,q+2n,c);
 }
 if(!switched || seen.size!==2)throw Error("orientation branch untested");
 return {tuples:cases,switching_tuples:switched,dominant_coordinates:[...seen].sort()};
}
console.log(JSON.stringify(compareCaps()));
