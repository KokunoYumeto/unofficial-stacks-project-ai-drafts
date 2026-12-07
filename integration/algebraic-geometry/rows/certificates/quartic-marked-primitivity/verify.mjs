function evaluateMarks() {
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};
 const norm=(n,d)=>{if(!d)return null;let g=gcd(n,d);if(d<0n)g=-g;return [n/g,d/g]};
 const bits=z=>(z<0n?-z:z).toString(2).length;
 const minmax=(x,z)=>Math.max(bits(x),bits(z));
 const primes=[];for(let p=2;p<=400;p++){if(primes.every(q=>p%q))primes.push(p)}
 const factors=x=>{let z=Math.abs(x),v={};for(let p of primes){if(p*p>z)break;while(z%p===0){v[p]=(v[p]||0)+1;z/=p}}if(z>1)v[z]=(v[z]||0)+1;return v};
 const fs={};for(let i=1;i<=400;i++)fs[i]=factors(i);
 const row={};
 for(let b=1;b<=200;b++)for(let a=-200;a<=200;a++){
   if(a===0||a===b||gcd(BigInt(a),BigInt(b))!==1n)continue;
   let raw=a*b*b*(a-b),factor={};for(let [x,w] of [[a,1],[b,2],[a-b,1]])for(let [p,e] of Object.entries(fs[Math.abs(x)])){factor[p]=(factor[p]||0)+w*e}
   let h=1;for(let [p,e] of Object.entries(factor))h*=Number(p)**Math.floor(e/4);
   let d=raw/h**4;let [x,z]=norm(BigInt(a*b),BigInt(h*h));let point=true;
   for(let i=0;i<2;i++){let xx=x*x,dd=BigInt(d)*z*z,xy=norm((xx+dd)**2n,4n*x*z*(xx-dd));if(!xy){point=false;break;}[x,z]=xy;}
   let B=bits(BigInt(d));let A=point?minmax(x,z):0;
   if(!point){(row[d]||=[]).push({a,b,torsion:true});continue;}
   let aa=-d,positive=aa>0,r16=(aa%16+16)%16,r64=(aa%64+64)%64;
   let c8=[1,5,7,9,13,15].includes(r16)?(positive?8:9):[4,52].includes(r64)?(positive?-2:-1):(positive?4:5);
   if(B-1+c8<=0)throw Error('height lower bound '+d);
   let [u,v]=norm(BigInt(2*A+B+4),BigInt(4*(B-1+c8)));let L=[];for(let p of primes){if(BigInt(p*p)*v>=u)break;L.push(p)}
   (row[d]||=[]).push({a,b,x:String(BigInt(a*b))+'/'+String(BigInt(h*h)),y:String(BigInt(a*b*b))+'/'+String(BigInt(h**3)),divisibilityPrimes:L,bound:[Number(u),Number(v)]});
 }
 return row;
}

function certifyHalves(row){
 const D=BigInt(row.d),abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function rat(n,d=1n){let g=gcd(n,d);if(d<0n)g=-g;return [n/g,d/g]}
 const fmt=q=>q[1]===1n?String(q[0]):q.join('/');
 const parse=x=>rat(...x.split('/').map(BigInt));
 const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
 const sub=(a,b)=>rat(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
 const div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
 const same=(a,b)=>a[0]*b[1]===a[1]*b[0];
 function divisors(n){let out=[1n];n=abs(n);for(let p=2n;p*p<=n;p=(p===2n?3n:p+2n)){let fac=[];while(n%p===0n){n/=p;fac.push(fac.length?fac[fac.length-1]*p:p)}out=out.concat(fac.flatMap(f=>out.map(t=>t*f)))}if(n>1n)out=out.concat(out.map(t=>t*n));return out;}
 function isqrt(n){if(n<0n)return -1n;if(n<2n)return n;let m=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let z=(m+n/m)>>1n;if(z>=m)return m;m=z;}}
 const square=n=>n>=0n&&isqrt(n)**2n===n;
 // On these candidates the only rational torsion is O and (0,0).
 if(square(D)||square(-D))throw Error('requires the larger torsion calculation');
 let x=parse(row.x),y=parse(row.y);
 let tests=[];
 for(let i of [0,1]){
   const S=i?div(rat(-D),x):x, Y=i?div(mul(rat(D),y),mul(x,x)):y;
   const [n,e]=S;let tried=0,roots=[];
   for(let w of divisors(e))for(let k of divisors(e*D*D))for(let sign of [-1n,1n]){
      let v=sign*k;if(gcd(v,w)!==1n)continue;tried++;
      if(e*(v*v+D*w*w)**2n!==4n*n*v*w*(v*v-D*w*w))continue;
      let X=rat(v,w),rhs=sub(mul(mul(X,X),X),mul(rat(D),X));
      if(!square(rhs[0])||!square(rhs[1]))continue;
      let p=rat(isqrt(rhs[0]),isqrt(rhs[1]));
      for(let s of [1n,-1n]){
        let yy=mul(rat(s),p);if(!yy[0])continue;
        let slope=div(sub(mul(rat(3n),mul(X,X)),rat(D)),mul(rat(2n),yy));
        let X2=sub(mul(slope,slope),mul(rat(2n),X)),Y2=sub(mul(slope,sub(X,X2)),yy);
        if(same(X2,S)&&same(Y2,Y))roots.push([fmt(X),fmt(yy)]);
      }
   }
   tests.push({torsion_shift:i,candidatesTested:tried,halves:roots});
 }
 return {D:Number(D),parameter:row.a+'/'+row.b,eligible:tests.some(t=>t.halves.length),tests};
}

function squareCriterion(a,b) {
 // Here s stands for a/b or 1-a/b. The numerator and denominator
 // are coprime. All products below have magnitude less than 2^53.
 function integerSquare(z) {
   return z>=0 && Number.isSafeInteger(z) && Math.floor(Math.sqrt(z))**2===z;
 }
 function at(n,d) {
   if(n<=0 || !integerSquare(n) || !integerSquare(d)) return false;
   const u=Math.sqrt(n), v=Math.sqrt(d);
   return [1,-1].some(sign => integerSquare(2*u*(u+sign*v)));
 }
 return [at(a,b),at(b-a,b)];
}

function run() {
 const groups=evaluateMarks();
 const rows=Object.entries(groups).flatMap(([d,v])=>v.map(r=>({...r,d})));
 const non=rows.filter(r=>!r.torsion), candidates=non.filter(r=>r.divisibilityPrimes.length);
 const witness=candidates.map(certifyHalves), hits=witness.filter(c=>c.eligible);
 const max=non.reduce((p,r)=>r.bound[0]*p.bound[1]>p.bound[0]*r.bound[1]?r:p);
 function check(ok,m){if(!ok)throw Error(m)}
 check(rows.length===48925 && Object.keys(groups).length===29789,'census');
 check(rows.filter(r=>r.torsion).every(r=>r.a===1 && r.b===2 && r.d==='-4') && non.length===48924,'torsion');
 check(max.bound.join('/')==='119/16' && candidates.length===32 && hits.length===14,'heights/halves');
 const indexed=new Map(witness.map(w=>[w.parameter,w]));
 for(const r of non) {
   const raw=squareCriterion(r.a,r.b), name=r.a+'/'+r.b;
   const tests=indexed.get(name)?.tests || [];
   check(raw.every((v,i)=>v===Boolean(tests[i]?.halves.length)), 'disagree at '+name);
 }
 return {parameters:rows.length,models:Object.keys(groups).length,nontorsion:non.length,
   torsion:rows.filter(r=>r.torsion), primitive:non.length-hits.length,
   maximumBound:max.bound, maximumAt:[max.a,max.b,max.d],
   heightCandidates:candidates.length, allCandidates:witness, imprimitive:hits.length};
}
console.log(JSON.stringify(run(),null,2));
