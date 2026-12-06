import {readFileSync} from 'node:fs';
function checkSplitTraces(coefficients){
 function powers(a,n,p){let t=1;while(n){if(n%2)t=t*a%p;a=a*a%p;n=Math.floor(n/2)}return t}
 const values=[];
 for(const [key,entry] of Object.entries(coefficients.prime_records)){const p=Number(key);if(p%19!==1)continue;
  let points=3; const x19=new Set();for(let y=1;y<p;y++)x19.add(powers(y,19,p));
  for(let x=2;x<p;x++)if(x19.has(x*powers(p+1-x,7,p)%p))points+=19;
  const trace=p+1-points,expected=-3*entry.euler_polynomial_in_Xf[1];if(trace!==expected)throw Error('cyclic curve point count at '+p+': '+trace+' vs '+expected);
  values.push({p,points,trace});
 }return {curve:'smooth proper normalization of y^19=x(1-x)^7',scope:'all p ≡ 1 (mod 19) through 16384; one smooth point above each of 0,1,infinity',checked:values.length,values};
}
const {arithmetic} = JSON.parse(readFileSync(new URL('./exponent19.json', import.meta.url)));
console.log(JSON.stringify(checkSplitTraces(arithmetic), null, 2));
