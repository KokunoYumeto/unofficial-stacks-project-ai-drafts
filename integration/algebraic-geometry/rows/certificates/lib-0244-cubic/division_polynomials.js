function checkWithDivisionPolynomials(height=200){
 function gcd(a,b){while(b!==0){const t=a%b;a=b;b=t}return Math.abs(a)}
 const pivot=3n;
 function v3(a){if(a===0n)throw Error("zero valuation");let v=0;while(a%pivot===0n){a/=pivot;v++}return v}
 function kValue(a,b,D,q){
  const d=BigInt(D),s=BigInt(b),x=4n*d*BigInt(q)*s,y=4n*d*BigInt(2*a-b)*s*s,B=16n*d*d*s**6n;
  const n=(D%3===0)?9:([2,7].includes(D%9)?6:3);
  if(y===0n){if(n%2)throw Error("nonidentity 2-torsion");return "T"}
  if(y*y!==x**3n+B)throw Error("bad integral point");
  const f=[0n,1n,2n*y,3n*x**4n+12n*B*x,4n*y*(x**6n+20n*B*x**3n-8n*B*B)];
  for(let j=5;j<=n+2;j++){const m=Math.floor(j/2);if(j%2)f[j]=f[m+2]*f[m]**3n-f[m-1]*f[m+1]**3n;else{const num=f[m]*(f[m+2]*f[m-1]**2n-f[m-2]*f[m+1]**2n);if(num%(2n*y))throw Error("nonintegral division polynomial");f[j]=num/(2n*y)}}
  if(f[n]===0n)return "T";
  const phi=x*f[n]**2n-f[n-1]*f[n+1],num=f[n+2]*f[n-1]**2n-f[n-2]*f[n+1]**2n;
  if(num%(4n*y))throw Error("nonintegral ordinate numerator");const omega=num/(4n*y);
  return v3(s)+v3(phi)+v3(f[n])-v3(omega)-2;
 }
 const grouped=new Map(),counts={},parameters=[];
 for(let a=-height;a<=height;a++){
  if(a===0)continue;
  for(let b=1;b<=height;b++){if(a===b||gcd(Math.abs(a),b)!==1)continue;
   let mass=a*b*(a-b),d=Math.abs(mass),q=Math.sign(mass);
   for(let h=2;h*h*h<=d;h++){const cube=h*h*h;while(d%cube===0){d/=cube;q*=h}}
   if(d*q**3!==mass)throw Error("normalization");
   const k=kValue(a,b,d,q);if(typeof k==="number"&&k<0)throw Error("negative exponent");
   counts[k]=(counts[k]??0)+1;
   const key=d+"|"+k;grouped.set(key,(grouped.get(key)??0)+1);
   if(k===3)parameters.push([a,b,d]);
  }
 }
 return {counts,grouped:[...grouped].sort((a,b)=>a[0].localeCompare(b[0])),maxExamples:parameters.slice(0,8)};
}
if (require.main === module) console.log(JSON.stringify(checkWithDivisionPolynomials(200)));
module.exports={checkWithDivisionPolynomials};
