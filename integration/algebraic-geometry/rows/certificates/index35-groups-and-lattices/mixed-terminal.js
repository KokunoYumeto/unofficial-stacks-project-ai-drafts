function mixedCertificate() {
  const out = [];
  for (const p of [2, 3, 5, 7]) for (let h=2; h<=8; h++) {
    const Q=p**h-1, S=Q/(p-1);
    let types=0, directions=0;
    for (let mask=1; mask<(1<<h)-1; mask++) {
      const A=Array.from({length:h},(_,i)=>i).filter(i=>mask&(1<<i));
      const r=i=>A.reduce((v,j)=>v+p**((i-j+h)%h),0);
      let totalLoss=0;
      for(const [z,i] of A.entries()){
        const j=A[(z+1)%A.length], g=(j-i+h)%h||h, N=p**g;
        if(N*r(i)-r(j)!==Q)throw Error('transfer');
        let factorial=0;
        for(let q=p;q<=N-1;q*=p)factorial+=Math.floor((N-1)/q);
        const loss=(S-r(i))*(N-1)-Q*factorial;
        if(loss!==Q*g-(N-1)*r(i))throw Error('terminal');
        if(!(r(i)*p**(g-1)<S && r(i)*p**g>S))throw Error('digit sign');
        totalLoss+=loss;directions++;
      }
      if(totalLoss!==Q*(h-A.length))throw Error('codimension');
      types++;
    }
    out.push({p,h,types,directions});
  }
  return out;
}
console.log(JSON.stringify(mixedCertificate(),null,2));
