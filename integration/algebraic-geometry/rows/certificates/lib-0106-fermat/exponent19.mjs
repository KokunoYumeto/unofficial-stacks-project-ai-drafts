// Run with node exponent19.mjs; no dependencies. Verified on 2026-12-06.
// Reconstruct the 19th Fermat CM factor coefficients and certify its central derivative.
const arithmetic=(()=>{
// Independently reconstruct generators of all contributing prime norms in K0=Q(zeta19)^<7>.
// The six periods e_i=sum_{h=1,7,11} zeta19^(2^i h) form the integral basis.
// Approximate complex norms are used only to pick candidates; every output norm is checked exactly.
const prime=19,H=[1,7,11],rep=[1,2,4,8,16,13],order=6;
const orb=rep.map(i=>H.map(h=>i*h%prime));
const struct=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>{
  const count=Array(19).fill(0);
  for(const a of orb[i])for(const b of orb[j])count[(a+b)%19]++;
  return rep.map(t=>BigInt(count[t]-count[0]));
}));
function times(a,b){const c=Array(6).fill(0n);for(let i=0;i<6;i++)for(let j=0;j<6;j++)if(a[i]&&b[j]){
 const x=a[i]*b[j];for(let k=0;k<6;k++)c[k]+=x*struct[i][j][k];}return c}
function sigma(a,k){return a.map((_,j)=>a[(j-k+6)%6])}
function norm(a){const alpha=a.map(BigInt);let p=Array(6).fill(-1n);for(let i=0;i<6;i++)p=times(p,sigma(alpha,i));if(!p.every(x=>x===p[0]))throw Error('nonrational norm');return -p[0]}
function determinant(A){const a=A.map(r=>r.map(BigInt));let last=1n,sign=1n;
 for(let j=0;j<a.length-1;j++){let i=j;while(i<a.length&&a[i][j]===0n)i++;if(i===a.length)return 0n;if(i!==j){[a[j],a[i]]=[a[i],a[j]];sign=-sign}
   const t=a[j][j];for(let k=j+1;k<a.length;k++)for(let l=j+1;l<a.length;l++)a[k][l]=(a[k][l]*t-a[k][j]*a[j][l])/last;last=t}
 return sign*a.at(-1).at(-1)}
function generate(){
 const d=determinant(struct.map(row=>row.map(v=>-v.reduce((t,n)=>t+n,0n))));
 if(d!==-(19n**5n))throw Error('period discriminant '+d);
 const limit=16384,isPrime=Array(limit+1).fill(true);isPrime[0]=isPrime[1]=false;
 for(let i=2;i*i<=limit;i++)if(isPrime[i])for(let j=i*i;j<=limit;j+=i)isPrime[j]=false;
 const targets=new Set();for(let p=2;p<=limit;p++)if(isPrime[p]&&p!==19){let f=1,q=p%19;while(!H.includes(q)){f++;q=q*p%19}if(p**f<=limit)targets.add(p**f)}
 
 const em=orb.map(o=>[o.reduce((s,t)=>s+Math.cos(2*Math.PI*t/19),0),o.reduce((s,t)=>s+Math.sin(2*Math.PI*t/19),0)]),out=new Map();
 function visit(c,b,m){
  if(c.length<6){for(let i=-b;i<=b;i++){if(!c.length&&i<0)continue;visit([...c,i],b,Math.max(m,Math.abs(i)))}return}
  if(m!==b)return;let mc=1;
  for(let k=0;k<3;k++){let x=0,y=0;for(let j=0;j<6;j++){const [xx,yy]=em[(j+k)%6];x+=c[j]*xx;y+=c[j]*yy}mc*=x*x+y*y}
  const p=Math.round(mc);if(!targets.has(p)||out.has(p))return;
  if(norm(c)===BigInt(p))out.set(p,c);
 }
 let b=0;while(out.size<targets.size&&b<7){visit([],++b,0)}
 if(out.size!==targets.size)throw Error('incomplete norm search');
 return {field:"K0=Q(zeta19)^<7>, Gaussian-period basis ordered by 1,2,4,8,16,13",basis_discriminant:d.toString(),limit,expected_prime_orbits:targets.size,certified:out.size,final_box:b,missing:[...targets].filter(p=>!out.has(p)),rows:[...out].sort((a,b)=>a[0]-b[0]).map(([p,coefficients])=>({p,coefficients,norm:p}))};
}
function prep(gens){
 const asNumber=v=>{if(!v.every(x=>x===v[0]))throw Error('not a rational coefficient');return -Number(v[0])};
 function powmod(a,e,p){let out=1;while(e){if(e%2)out=out*a%p;a=a*a%p;e=Math.floor(e/2)}return out}
 const limit=gens.limit, tables={}, ar={1:1};
 for(const row of gens.rows){
  const {p:n,coefficients}=row;let p=2;while(n%p!==0)p++;let f=0;for(let a=n;a>1;a/=p)f++;const g=6/f;
  const a=coefficients.map(BigInt),prod=times(a,times(sigma(a,1),sigma(a,2)));
  const residue=((3*coefficients.reduce((x,y)=>x+y,0))%19+19)%19;
  const sign=powmod(residue,9,19)===1?1n:-1n; const pi=prod.map(x=>sign*x);
  if(!times(pi,sigma(pi,3)).every(x=>x===-BigInt(n)))throw Error('Weil norm');
  const zp=Number((3n*pi.reduce((a,b)=>a+b,0n))%19n);if((zp+19)%19!==powmod(n%19,2,19))throw Error('residue sign');
  let poly=[Array(6).fill(-1n)];
  for(let j=0;j<g;j++){const t=sigma(pi,j);let tmp=[...poly.map(v=>v.slice()),Array(6).fill(0n)];for(let k=0;k<poly.length;k++){const u=times(poly[k],t);tmp[k+1]=tmp[k+1].map((x,i)=>x-u[i]);}poly=tmp}
  const coeff=poly.map(asNumber);tables[p]={residue_degree:f,generator:coefficients,prime_norm:n,weil_integer:pi.map(Number),euler_polynomial_in_Xf:coeff}; const se=[1];for(let k=1;n**k<=limit;k++){let a=0;for(let j=1;j<=k&&j<coeff.length;j++)a-=coeff[j]*se[k-j];se.push(a)} const old=Object.entries(ar);for(let k=1;k<se.length;k++)if(se[k]){const pow=n**k;for(let [idx,v] of old)if(Number(idx)*pow<=limit)ar[idx*pow]=v*se[k]}
 }
 for(const entry of [...Object.values(ar),...Object.values(tables).flatMap(a=>a.euler_polynomial_in_Xf)])if(!Number.isSafeInteger(entry))throw Error('nonintegral or oversized coefficient');
 const vals=Object.entries(ar).map(([a,b])=>[Number(a),b]).filter(([a,b])=>b).sort((a,b)=>a[0]-b[0]);
 return {residue_degrees:Object.fromEntries([...new Set(Object.values(tables).map(t=>t.residue_degree))].map(d=>[d,Object.values(tables).filter(t=>t.residue_degree===d).length])),terms:vals.length,indices_mod19:[...new Set(vals.map(([a,b])=>a%19))],first:vals.slice(0,25),measure:vals.reduce((a,[n,v])=>a+Math.abs(v)/(n**3),0),all:vals,prime_records:tables}
}

const generators=generate();return {generator_search:{expected:generators.expected_prime_orbits,certified:generators.certified,box:generators.final_box,field:generators.field,discriminant:generators.basis_discriminant},...prep(generators)};
})();
const analytic=(()=>{
// Rigorous complex Mellin quadrature using fixed-point endpoints scaled by 10^36.
const S=10n**36n;
const iv=(n,d=1n)=>[floor(n*S,d),-floor(-n*S,d)];
function floor(a,b){if(b<0n) return floor(-a,-b); const q=a/b;return a<0n&&a%b!==0n?q-1n:q}
function plus(a,b){return[a[0]+b[0],a[1]+b[1]]}
function minus(a,b){return[a[0]-b[1],a[1]-b[0]]}
function times(a,b){const q=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[floor(q.reduce((c,t)=>c<t?c:t),S),-floor(-q.reduce((c,t)=>c>t?c:t),S)]}
function inv(a){if(a[0]<=0n)throw Error('nonpositive reciprocal');return[floor(S*S,a[1]),-floor(-S*S,a[0])]}
const divide=(a,b)=>times(a,inv(b)),rat=(a,n,d=1n)=>times(a,iv(n,d)),one=iv(1n),zero=iv(0n);
function widen(a,eps){return[a[0]-eps,a[1]+eps]}
function atanunit(k){let x=iv(1n,k),xx=times(x,x),t=x,ans=zero;for(let j=0;j<61;j++){ans=plus(ans,rat(t,j%2?-1n:1n,BigInt(2*j+1)));t=times(t,xx)}return widen(ans,t[1])}
const pi=minus(rat(atanunit(5n),16n),rat(atanunit(239n),4n));
function loglow(y){const z=divide(minus(y,one),plus(y,one)),z2=times(z,z);let t=z,a=zero;for(let i=0;i<64;i++){a=plus(a,rat(t,1n,BigInt(2*i+1)));t=times(t,z2)}return widen(rat(a,2n),4n*(t[1]>-t[0]?t[1]:-t[0]))}
const log2=loglow(iv(2n));
function logarithm(x){let k=0;while(x[0]>=2n*S){x=rat(x,1n,2n);k++}while(x[1]<S){x=rat(x,2n);k--}return plus(loglow(x),rat(log2,BigInt(k)))}
function exp(x){let k=0;while(x[1]>S/2n||x[0]<-S/2n){x=rat(x,1n,2n);k++}let t=one,r=one;for(let j=1;j<=45;j++){t=rat(times(t,x),1n,BigInt(j));r=plus(r,t)}r=widen(r,3n);while(k-->0)r=times(r,r);return r}
function sincos(x){let sn=zero,cs=zero,t=one;for(let j=0;j<=70;j++){if(j%4===0)cs=plus(cs,t);if(j%4===1)sn=plus(sn,t);if(j%4===2)cs=minus(cs,t);if(j%4===3)sn=minus(sn,t);t=rat(times(t,x),1n,BigInt(j+1))}const eps=(t[1]>-t[0]?t[1]:-t[0])+1n;return[widen(sn,eps),widen(cs,eps)]}
function show(a){return a.map(v=>{const w=v<0n?-v:v;return (v<0n?'-':'')+(w/S).toString()+'.'+(w%S).toString().padStart(36,'0')})}

function neg(x){return[-x[1],-x[0]]}
const c1=[one,zero],cz=[zero,zero];
function cadd(a,b){return[plus(a[0],b[0]),plus(a[1],b[1])]}
function cminus(a,b){return[minus(a[0],b[0]),minus(a[1],b[1])]}
function cm(a,b){return[minus(times(a[0],b[0]),times(a[1],b[1])),plus(times(a[0],b[1]),times(a[1],b[0]))]}
function cr(a,r){return[times(a[0],r),times(a[1],r)]}
function ci(a){const sc=inv(plus(times(a[0],a[0]),times(a[1],a[1])));return cr([a[0],neg(a[1])],sc)}
function atan(x){if(x[1]<0n)return neg(atan(neg(x)));if(x[0]>S/2n)return plus(rat(pi,1n,4n),atan(divide(minus(x,one),plus(x,one))));let t=x,a=zero;const x2=times(x,x);for(let j=0;j<63;j++){a=plus(a,rat(t,j%2?-1n:1n,BigInt(2*j+1)));t=times(t,x2)}return widen(a,(t[1]>-t[0]?t[1]:-t[0])+1n)}
function cis(x){const n=Math.round(Number(x[0]+x[1])/(4*Number(pi[0])));const [si,co]=sincos(minus(x,rat(pi,BigInt(2*n))));return[co,si]}
const hp=rat(logarithm(rat(pi,2n)),1n,2n);
function gamma3(t){
 const z=[iv(21n),t];const l=[rat(logarithm(plus(iv(441n),times(t,t))),1n,2n),atan(rat(t,1n,21n))];
 let lng=cadd(cminus(cm([iv(41n,2n),t],l),z),[hp,zero]);const iz=ci(z),i2=cm(iz,iz);let pow=iz;
 for(let [n,d] of [[1n,12n],[-1n,360n],[1n,1260n],[-1n,1680n],[1n,1188n]]){lng=cadd(lng,cr(pow,iv(n,d)));pow=cm(pow,i2)}
 // Euler–Maclaurin with periodic Bernoulli remainder:
 // Bound the first omitted B12 term and then the periodic B14 remainder. Their sum is at most |B12|/(12·11·21^11) + 2|B14|/(14·13·21^13) < 10^-17.
 const eps=S/(10n**17n);
 let g=cr(cis(widen(lng[1],eps)),exp(widen(lng[0],eps)));
 for(let k=3;k<21;k++)g=cm(g,ci([iv(BigInt(k)),t]));
 return g;
}
function values(coeff,p,q){
 const B=times(iv(BigInt(p),BigInt(q)), exp(minus(rat(logarithm(iv(19n)),3n),rat(logarithm(rat(pi,2n)),3n))));
 const B2=times(B,B),freq=coeff.map(([n,a])=>({n,a:iv(BigInt(a),BigInt(n)**3n),w:logarithm(divide(B,iv(BigInt(n))))}));
 const h=iv(1n,24n);
 const delta=freq.map(x=>cis(times(x.w,h)));
 let F=[zero,zero,zero],D=zero;const residue={1:0,7:1,11:2};
 let ph=[];
 for(let k=0;k<=576;k++){
  const t=iv(BigInt(k),24n),g=gamma3(t),cub=cm(cm(g,g),g),iz=ci([iv(2n),t]);
  const H=cr(cm(cub,iz),B2),Hd=cm(H,iz),sums=[cz,cz,cz];
  for(let j=0;j<freq.length;j++){const q=freq[j];ph[j]=k%18===0?cis(times(t,q.w)):cm(ph[j],delta[j]);
   const cat=residue[q.n%19];sums[cat]=cadd(sums[cat],cr(ph[j],q.a));}
  const mass=k===0?rat(h,1n,2n):h;
  for(let j=0;j<3;j++)F[j]=plus(F[j],times(mass,cm(H,sums[j])[0]));
  D=plus(D,times(mass,cm(Hd,cadd(cadd(sums[0],sums[1]),sums[2]))[0]));
 }
 F=F.map(x=>divide(x,pi)); D=rat(divide(D,pi),2n);
 // Full-line trapezoid error with analytic strip |Im t|≤1/2. At |Re t|≤1,
 // |Gamma(1+z)|≤4; at |Re t|≥1 shift twice to give ≤60/|Re t|².
 // B^Re(z)<12000, weighted Dirichlet sum <150, |z|^-j≤1.
 // Each boundary integral <1e12; (exp(24pi)−1)^−1 < 2e−33.
 // Trapezoid truncation beyond |t|=24 is bounded by the decreasing tail
 // majorant via 16 Gamma shifts, S_N<1.033, B<42: <4e−18 per residue.
 const eps=S/(10n**17n);F=F.map(x=>widen(x,eps));D=widen(D,eps);
 // chi(7)=ζ3² and chi(11)=ζ3. sqrt3 is enclosed using half its rigorously computed logarithm, followed by the exponential.
 const root=exp(rat(logarithm(iv(3n)),1n,2n));
 const re=minus(F[0],rat(plus(F[1],F[2]),1n,2n));const im=times(rat(root,1n,2n),minus(F[2],F[1]));
 return {scale:show(B),F_residue_sums:F.map(show),D_finite:show(D),F_chi_real:show(re),F_chi_imag:show(im)};
}

function idealZeta(){
 const s=iv(11n,10n),M=24,bern=[[1n,6n],[-1n,30n],[1n,42n],[-1n,30n],[5n,66n],[-691n,2730n]],hs=[];
 // Euler–Maclaurin for each residue ray, scaled by 19^{-s}: M initial terms,
 // tail integral, endpoint half, and five derivative corrections. The periodic
 // B12 remainder is bounded by the absolute next correction for the decreasing powers.
 function xp(x,a){return exp(times(logarithm(x),a))}
 for(let r=1;r<19;r++){
  let sum=zero;
  for(let k=0;k<M;k++)sum=plus(sum,xp(iv(BigInt(19*k+r)),neg(s)));
  const n=iv(BigInt(19*M+r)),y=xp(n,neg(s));
  sum=plus(sum,divide(times(y,n),times(iv(19n),minus(s,one))));
  sum=plus(sum,rat(y,1n,2n));
  let rising=one,fact=1n,scale=y,ratio=divide(iv(19n),n);
  for(let j=1;j<=12;j++){
   fact*=BigInt(j);
   if(j>1){rising=times(rising,plus(s,iv(BigInt(j-2))));scale=times(scale,ratio)}
   if(j%2===0){const [bn,bd]=bern[j/2-1];const cor=rat(times(rising,scale),bn,bd*fact);
    if(j<12)sum=plus(sum,cor);
    else sum=widen(sum,2n*(cor[1]>-cor[0]?cor[1]:-cor[0])+1n)}
  }
  hs[r]=sum;
 }
 let zz=divide(hs.slice(1).reduce(plus,zero),minus(one,xp(iv(19n),neg(s))));
 let total=[zz,zero];
 for(let j=1;j<6;j++){let l=cz;for(let k=0,r=1;k<18;k++,r=r*2%19)l=cadd(l,cr(cis(rat(pi,BigInt(j*k),3n)),hs[r]));total=cm(total,l)}
 if(total[1][0]>0n||total[1][1]<0n)throw Error('zeta not real');
 return total[0];
}
function ip(a){return a.map(x=>BigInt(x.replace('.','')))}
function certify(plain,large,small){
 const z=idealZeta();const B=ip(plain.scale),N=iv(16384n),E=times(rat(times(times(B,B),times(B,B)),24n**3n),times(exp(rat(logarithm(N),-34n,10n)),z));
 if(z[1]>=iv(6621273n,1000000n)[0]||E[1]>=iv(250861n,1000000000n)[0])throw Error('Dirichlet tail');
 const withtail=(v,k)=>[widen(ip(v.F_chi_real),k),widen(ip(v.F_chi_imag),k)];
 // On Re z=7, Plancherel on log x gives integral |Gamma(8+it)|²dt/(2pi)=15!/2^16.
// The remaining |Gamma(8+it)| is at most 7!, and |7+it| is at least 7.
// This sharpens the moment bound for the 1/z Mellin kernel and all its twists.
 const k7=iv(5040n),C=iv(1307674368000n,7n*65536n*5040n**2n);
 let B7=one;for(let j=0;j<7;j++)B7=times(B7,B);
 const e7=times(times(C,times(times(k7,k7),k7)),times(B7,times(exp(rat(logarithm(N),-64n,10n)),z)));
 const ebig=rat(e7,2187n,128n),esmall=rat(e7,128n,2187n);
 const A=withtail(plain,e7[1]),Aplus=withtail(large,ebig[1]),Aminus=withtail(small,esmall[1]);
 const realhalf=(u,e)=>widen(u.F_residue_sums.map(ip).reduce(plus,zero),e[1]);
 const M=realhalf(plain,e7),Mplus=realhalf(large,ebig),Mminus=realhalf(small,esmall);
 const evenDefect=minus(plus(Mplus,Mminus),rat(M,2n));
 if(evenDefect[0]<=0n)throw Error('could not exclude the even sign');
 // For a real self-dual series the functional-equation sign is +1 or −1.
 // Its even sign would force M(3B/2)+M(2B/3)−2M(B)=0. Hence the sign is −1.
 const conj=x=>[x[0],neg(x[1])];
 const denom=conj(cminus(A,Aminus)),num=cminus(Aplus,A),w=cm(num,ci(denom));
 // The root number is solved from two central approximate functional equations,
 // with smoothing scales 1 and 3/2 versus their reciprocals. No phase imported.
 const L=cadd(A,cm(w,conj(A))),D=widen(ip(plain.D_finite),rat(e7,2n,7n)[1]);
 const square=plus(times(L[0],L[0]),times(L[1],L[1])),der=times(D,square);
 if(D[0]<=0n||L[1][0]<=0n||der[0]<=0n)throw Error('nonvanishing failed');
 return {dedekind_zeta_11_over_10:show(z),half_sum_tail:show(E),sharp_half_sum_tail:show(e7),large_scale_tail:show(ebig),small_scale_tail:show(esmall),even_sign_contradiction:show(evenDefect),real_root_number:-1,derivative:show(D),solved_root_number:w.map(show),adjusted_complex_L:L.map(show),absolute_square:show(square),full_derivative:show(der)};
}
const plain=values(arithmetic.all,1,1),large=values(arithmetic.all,3,2),small=values(arithmetic.all,2,3);
return {plain,large,small,certificate:certify(plain,large,small)};
})();
console.log(JSON.stringify({arithmetic,analytic}));

