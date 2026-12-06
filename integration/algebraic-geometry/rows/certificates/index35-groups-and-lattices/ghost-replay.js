function replayHarmonic(input) {
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){const t=a%b;a=b;b=t}return a}
  function Q(a,b=1){a=BigInt(a);b=BigInt(b);const g=gcd(a,b)*(b<0n?-1n:1n);return [a/g,b/g]}
  const zero=Q(0),one=Q(1),neg=Q(-1),plus=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),times=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  function put(m,ix,x){if(!x[0])return;const v=plus(m.get(ix)||zero,x);if(v[0])m.set(ix,v);else m.delete(ix)}
  const atom=(i,n)=>new Map([[64**i*n,one]]),unit=()=>new Map([[0,one]]),blank=()=>new Map();
  function sum(a,b,c=one){const t=new Map(a);for(const [ix,v]of b)put(t,ix,times(c,v));return t}
  const degCache=new Map();
  function deg(k){if(degCache.has(k))return degCache.get(k);let n=k,s=0;while(n){s+=n%64;n=Math.floor(n/64)}degCache.set(k,s);return s}
  function product(a,b,n){const out=blank();for(const[i,x]of a)for(const[j,y]of b)if(deg(i)+deg(j)<=n)put(out,i+j,times(x,y));return out}
  function pow(a,n,limit){let out=unit();while(n){if(n%2)out=product(out,a,limit);n=Math.floor(n/2);if(n)a=product(a,a,limit)}return out}
  function sub(a,v,limit){const out=blank(),cache=new Map();for(const [m,c]of a){let t=new Map([[0,c]]),j=m;for(let i=0;j;j=Math.floor(j/64),i++){const e=j%64;if(e){const tag=64*i+e;if(!cache.has(tag))cache.set(tag,pow(v[i],e,limit));t=product(t,cache.get(tag),limit);if(!t.size)break}}for(const [e,x]of t)put(out,e,x)}return out}
  function exponent(a,n){const ps=Array.from({length:n+1},blank),es=Array.from({length:n+1},blank);for(const[k,v]of a)put(ps[deg(k)],k,v);es[0]=unit();let total=unit();for(let d=1;d<=n;d++){for(let j=1;j<=d;j++)if(ps[j].size&&es[d-j].size)es[d]=sum(es[d],product(ps[j],es[d-j],n),Q(j,d));total=sum(total,es[d])}return total}
  function same(a,b){return a.size===b.size&&Array.from(a).every(([i,q])=>eq(q,b.get(i)||zero))}
  function fracstr(a){return a[1]===1n?String(a[0]):String(a[0])+'/'+String(a[1])}
  function valuation(a,p){p=BigInt(p);let x=abs(a[0]),y=a[1],v=0;if(!x)return Infinity;while(x%p===0n){x/=p;v++}while(y%p===0n){y/=p;v--}return v}
  const fac=[1n];function factorial(k){while(fac.length<=k)fac.push(fac.at(-1)*BigInt(fac.length));return fac[k]}
  const at=(f,a,b)=>f.get(a+64*b)||zero;function digit(x,p){let n=0;for(;x;x=Math.floor(x/p))n+=x%p;return n}
  const output=[];
  for(const spec of input.cases){
    const {p,h,j,degree_limit:n,integer_witt_arrows:u,lambda}=spec;const v=()=>Array.from({length:h},blank);
    function shift(x,dual){const t=v();for(let i=0;i<h;i++)t[(i+1)%h]=sum(blank(),x[i],dual?Q(1,u[i]*(i?p:1)):Q(u[i],i?1:p));return t}
    let tail=v(),tailD=v(),b=blank();const depths=[];for(let g=1;g<=n;g*=p)depths.push(g);
    for(let a=depths.length-1;a>=0;a--){const g=depths[a],t=shift(tail,false),td=shift(tailD,true),x=v(),y=v();x[0]=atom(0,g);for(let i=1;i<h;i++)y[i]=atom(i,g);for(let i=1;i<h;i++)b=sum(b,product(t[i],y[i],n),Q(1,g));
      if(a){tail=t.map((r,i)=>sum(r,x[i],neg));tailD=td.map((r,i)=>sum(r,y[i],neg));continue}
      const logs=[sum(x[0],t[0],neg),...y.slice(1).map((q,i)=>sum(q,td[i+1],neg))];b=sum(b,product(logs[0],td[0],n),neg);
      const target=v();target[0]=atom(0,1);target[j]=atom(1,1);const minus=logs.map((f,i)=>sum(f,atom(i,1),neg));let axes=target;
      for(let it=0;it<=n;it++){const next=target.map((q,i)=>sum(q,sub(minus[i],axes,n),neg));if(next.every((x,i)=>same(x,axes[i])))break;if(it===n)throw Error('inverse');axes=next}
      if(logs.some((x,i)=>!same(sub(x,axes,n),target[i])))throw Error('composition');
      const beta=sub(b,axes,n),f=exponent(sum(blank(),beta,Q(lambda)),n),N=p**(h-j);
      function harmonic(f,g,a,b){let t=zero;for(let i=0;i<=Math.min(a,b);i++)t=plus(t,times(Q(i%2?-1:1),times(at(f,a-i,b-i),at(g,i,i))));return times(Q(factorial(a)*factorial(b)),t)}
      const diag=blank();for(const [m,c]of f){let x=m%64,y=Math.floor(m/64);if(x===y)put(diag,m,times(c,Q(x%2?-1:1)))}
      const prod=product(f,diag,n), fq=product(f,exponent(new Map([[65,Q(1,p)]]),n),n);let all=0,nonzero=0,gauges=0;
      for(let d=0;d<=n;d++)for(let x=0;x<=d;x++){let y=d-x;const val=harmonic(f,f,x,y);if(!eq(val,times(Q(factorial(x)*factorial(y)),at(prod,x,y))))throw Error('contraction');if(val[0]){nonzero++;if(valuation(val,p)*(p-1)*(N+1)<d-(N+1)*(digit(x,p)+digit(y,p)))throw Error('growth')}if(d<=14){gauges++;if(!eq(val,harmonic(fq,fq,x,y)))throw Error('gauge')}all++}
      if(eq(harmonic(f,f,1,1),harmonic(fq,f,1,1)))throw Error('unbalanced gauge negative control');
      for(const witness of spec.exact_witnesses){const [x,y]=witness.harmonic_order;let ord=zero;for(const [m,c]of f)if(deg(m)===x+y)ord=plus(ord,c);const hv=harmonic(f,f,x,y);if(fracstr(ord)!==witness.ordinary_coefficient||fracstr(hv)!==witness.harmonic_value||valuation(hv,p)!==witness.derivative_valuation)throw Error('exact witness '+JSON.stringify(witness));}
      if(all!==spec.all_order_checks||nonzero!==spec.nonzero_values||gauges!==spec.balanced_quadratic_checks||f.size!==spec.full_exponential_terms||beta.size!==spec.full_beta_terms)throw Error('counts');
      output.push({p,h,j,lambda,all,nonzero,gauges,witnesses:spec.exact_witnesses.length});
    }
  }
  return output;
}
const fs = require("fs");
const path = require("path");
const input = JSON.parse(fs.readFileSync(path.join(__dirname,"original/PAPERS/F1_formal_groups/checks/VOL_III_B2_GROUPS_AND_LATTICES_papers_harmonic_results.json"),"utf8"));
console.log(JSON.stringify(replayHarmonic(input),null,2));
