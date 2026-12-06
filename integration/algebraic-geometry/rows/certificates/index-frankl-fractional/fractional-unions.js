/* Exact verification of the compound-Poisson criterion and uniform abundance
   for every labelled union-closed family on at most four coordinates.
   Run: node fractional-unions.js
   Cumulative probabilities are rational. All logarithmic rate tests reduce
   to integer comparisons, without evaluating logarithms. */
function classify(n) {
  const universe = (1 << n) - 1;
  const total = 1 << (universe + 1);
  const counts = {n, families:0, no_least_member:0, not_infinitely_divisible:0,
    infinitely_divisible:0, nonconstant_divisible:0, positive_minimal_jumps_checked:0};
  const pop = z => z === 0 ? 0 : 1 + pop(z & (z - 1));
  for (let encoding=1; encoding<total; encoding++) {
    const F = [];
    for (let a=0; a<=universe; a++) if ((encoding & (1 << a)) !== 0) F.push(a);
    if (!F.every(a => F.every(b => (encoding & (1 << (a|b))) !== 0))) continue;
    counts.families++;
    const bottom=F.reduce((a,b)=>a&b,universe);
    if ((encoding & (1 << bottom))===0) {
      counts.no_least_member++;
      continue;
    }
    const support=F.map(a=>a & ~bottom);
    const k=Array.from({length:universe+1},(_,a)=>
      BigInt(support.filter(b=>(b & ~a)===0).length));
    const rates=[];
    for (let d=1; d<=universe; d++) {
      let num=1n,den=1n;
      for (let a=d;;a=(a-1)&d) {
        if (pop(d^a) % 2===0) num*=k[a];
        else den*=k[a];
        if (a===0) break;
      }
      rates[d]=[num,den];
    }
    if (rates.some(([num,den])=>num<den)) {
      counts.not_infinitely_divisible++;
      continue;
    }
    counts.infinitely_divisible++;
    if (support.length>1) counts.nonconstant_divisible++;
    for (let i=0; i<n; i++) {
      let num=1n,den=1n;
      for (let d=1; d<=universe; d++) if ((d & (1<<i))!==0) {
        num*=rates[d][1]; den*=rates[d][0];
      }
      const absent=BigInt(support.filter(a=>(a & (1<<i))===0).length);
      if (num*BigInt(support.length)!==den*absent) throw Error('marginal');
    }
    for (const d of support) {
      if (d===0 || support.some(a=>a!==0 && a!==d && (a & ~d)===0)) continue;
      if (rates[d][0]!==2n*rates[d][1]) throw Error('minimal Poisson rate');
      counts.positive_minimal_jumps_checked++;
      for (let i=0; i<n; i++) if ((d & (1<<i))!==0
        && 2*support.filter(a=>(a & (1<<i))!==0).length<support.length)
        throw Error('abundance');
    }
  }
  if (counts.families!==counts.no_least_member+counts.infinitely_divisible
    +counts.not_infinitely_divisible) throw Error('coverage');
  return counts;
}
console.log(JSON.stringify([0,1,2,3,4].map(classify),null,2));
