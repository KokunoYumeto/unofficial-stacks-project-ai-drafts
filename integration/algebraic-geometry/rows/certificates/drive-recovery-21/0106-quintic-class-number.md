Chapter 0106, mixed_towers.tex lines 137–246. The class-number bound for the quintic residual field.
A nonzero 3-class gives an unramified cyclic cubic extension of the 80-dimensional residual number field K. The unique prime above 3 has norm 81 and its ideal class has order dividing 20, hence splits completely in the putative degree-240 extension. Retaining its three prime terms in the Odlyzko explicit formula gives the lower bound evaluated here. The independently implemented fixed-point interval proof uses 1,048,576 monotone upper and lower sums, the cusp-endpoint bound x, and the exact hyperbolic tail. It does not import the paper’s numerical intervals. Its lower bound exceeds 18.82831, while the common root discriminant is less than 18.81720. This proves the contradiction. The calculation assumes the ramification, degree and signature from the preceding algebraic proposition. The reported inequality uses strict comparisons of integers, without a rounding assumption on the displayed decimal endpoints.
Exact output
{
  "mesh": 1048576,
  "integral": [
    "0.754639851628791870079201265495696125",
    "0.754661223759432849853792067123366546"
  ],
  "B": [
    "21.046323066002836263649340401877971613",
    "21.046772875575592496970276280043684025"
  ],
  "prime_contribution": [
    "0.472578201938497506073980240370459774",
    "0.472578201938497506073980240370460413"
  ],
  "hypothetical_lower": [
    "18.828310431854797777865550347151440072",
    "18.828712837265211484766511571429010908"
  ],
  "actual_root_discriminant": [
    "18.817197669526110538057546134914090258",
    "18.817197669526110538057546134914110656"
  ],
  "separation": [
    "0.011112762328687239808004212237329416",
    "0.011515167739100946708965436514920650"
  ],
  "fixed_point_scale": "1000000000000000000000000000000000000"
}
Standalone JavaScript, copy from this line through the end and run with Node.js
// Standalone interval proof for the quintic discriminant contradiction (mixed_towers.tex, lines 137–246).
// Node.js: node quintic.mjs. Fixed-point interval endpoints are scaled by 10^36.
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
function gamma(){const n=256n;let h=zero;for(let j=1n;j<=n;j++)h=plus(h,iv(1n,j));let a=minus(minus(h,logarithm(iv(n))),iv(1n,2n*n));a=plus(a,iv(1n,12n*n**2n));a=minus(a,iv(1n,120n*n**4n));a=plus(a,iv(1n,252n*n**6n));/* Euler–Maclaurin error has first omitted sign and magnitude */return [minus(a,iv(1n,240n*n**8n))[0],a[1]]}
function H(t,sn,cs){return plus(rat(times(minus(iv(2n),t),plus(one,rat(cs,1n,2n))),1n,3n),divide(sn,rat(pi,2n)))}
function show(a){return a.map(v=>{const w=v<0n?-v:v;return (v<0n?'-':'')+(w/S).toString()+'.'+(w%S).toString().padStart(36,'0')})}
function rdsum(){
 const b=iv(51n,5n),N=1048576,step=rat(b,2n,BigInt(N)),theta=rat(pi,2n,BigInt(N));
 const [sn0,cs0]=sincos(theta),e=exp(rat(step,1n,2n));let sn=zero,cs=one,eplus=one,nprev=zero,dprev=zero,sum=zero;
 for(let j=1;j<=N;j++){
  const cc=minus(times(cs,cs0),times(sn,sn0));sn=plus(times(sn,cs0),times(cs,sn0));cs=cc;eplus=times(eplus,e);
  const emin=inv(eplus),sh=minus(eplus,emin),ch=rat(plus(eplus,emin),1n,2n);
  const n=minus(one,divide(H(iv(BigInt(2*j),BigInt(N)),sn,cs),ch));
  // H decreases on [0,2] as the autocorrelation of even nonnegative decreasing g.
  // Hence 1-F and 2 sinh(x/2) both increase. Enclose their ratio on each bin.
  if(j>1){const lower=divide(nprev,sh)[0],upper=divide(n,dprev)[1];sum=plus(sum,times(step,[lower,upper]))}
  nprev=n;dprev=sh;
 }
 sum=plus(sum,[0n,rat(times(step,step),1n,2n)[1]]);
 // Integral from 2b to infinity is −log(tanh(b/2)).
 const eb=exp(b),tail=minus(zero,logarithm(divide(minus(eb,one),plus(eb,one))));
 const I=plus(sum,tail),lnB=minus(plus(logarithm(rat(pi,8n)),gamma()),I);
 const l=logarithm(iv(81n)),u=divide(l,b),[sn81,cs81]=sincos(times(pi,u));
 const h81=H(u,sn81,cs81);
 // cosh(log 81/2)=(9+1/9)/2=41/9.
 const f81=rat(times(l,h81),6n,41n);
 const lower=exp(plus(lnB,rat(minus(f81,iv(136n,5n)),1n,240n)));
 const actual=exp(plus(rat(logarithm(iv(3n)),76n,80n),rat(logarithm(iv(5n)),94n,80n)));
 if(exp(lnB)[0]<=iv(21046n,1000n)[1]||f81[0]<=iv(472n,1000n)[1]||lower[0]<=iv(18828n,1000n)[1]||actual[1]>=iv(18818n,1000n)[0])throw Error('printed strict bounds failed');
 return {mesh:N,integral:show(I),B:show(exp(lnB)),prime_contribution:show(f81),hypothetical_lower:show(lower),actual_root_discriminant:show(actual),separation:show(minus(lower,actual)),fixed_point_scale:S.toString()};
}
console.log(JSON.stringify(rdsum(),null,2));
