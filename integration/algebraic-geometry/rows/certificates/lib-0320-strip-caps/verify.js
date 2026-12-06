function testStripCaps() {
  const counts={first_balancing_choice:0,shifted_second_strip:0,higher:0,inverse_branch_required:0,parity_delayed:0};
  const branches=new Set();
  for(const p of [5n,7n,11n]) for(let alpha=0n;alpha<=3n;alpha++) for(let sigma=0n;sigma<=4n;sigma++) {
    const ell=sigma/2n, u=2n*alpha+sigma;
    const w=1000n*p**(3n+alpha), base=p**u*w;
    for(const denominator of [11n,19n,53n]) for(const frac of [1n,5n,9n]) {
      const E=base + ((p-1n)*base*frac)/denominator + 1n;
      for(const part of [1n,4n,8n,10n]) {
        const b=E + ((p-1n)*E*part)/11n + 1n, theta=(p+1n)*E-b;
        let tau=1n;while(p**tau*w<=b)tau++;
        if (b===p**(tau-1n)*w || tau<2n)continue;
        const q=35n, h=q+2n, c=3n+alpha, m=p*p-1n, T=m*p**q*w;
        const Hx=(p-1n)*p**(2n*h)*theta, Hy=(p-1n)*p**(2n*h+2n*alpha+1n)*w;
        const H=Hx<Hy?Hx:Hy,V=m*p**(2n*h+c)*E;
        const aStar=q-tau+1n;let rho=0n;while(p**(2n*rho+2n)*w<=theta)rho++;
        let delta=rho>ell+1n?rho:ell+1n;
        const eta=delta-rho, epsilon=theta>p*p*w?1n:0n;
        if(tau===2n){if(alpha!==0n||sigma>1n)throw Error("strip 2 depths");if(epsilon)counts.shifted_second_strip++;else counts.first_balancing_choice++;
          if(sigma===1n)counts.inverse_branch_required++;
        } else {counts.higher++;if(eta)counts.parity_delayed++;
          if((rho!==alpha+sigma/2n&&rho!==alpha+(sigma+1n)/2n)||eta<0n||eta>1n||2n*rho>tau)throw Error("balancing");
          if(ell>=alpha+sigma)throw Error("path");
          branches.add([Number(sigma%2n),Number(eta),Number(rho-alpha-ell)].join(","));
        }
        let prev=null,last=0n;
        for(let a=1n;a<=aStar;a++) {
          const k=tau===2n?h-a+1n:h-delta-a+1n;
          const kx=tau===2n?k-epsilon:k,ky=tau===2n?k:k+rho;
          if(kx<1n||ky>h||(tau>=3n&&kx>h-ell-1n))throw Error("point index");
          const A=p**(2n*kx-1n)*theta-b,B=(p**(2n*ky)-1n)*w,lo=A<B?A:B,hi=A>B?A:B;
          const cap=(p-1n)*p**(a-1n)*lo-1n;
          if(lo<=0n||hi>=(p+1n)*lo||T+cap>=H||H>=V)throw Error("upper precision");
          if(prev!==null&&(prev<=T+cap||prev-(p**(a-1n)-1n)*hi<=cap))throw Error("old support");
          if(T-m*p**(a-1n)*b<=0n)throw Error("seed");
          prev=last=cap;
        }
        if(last<=(p+1n)*p**q*(p**tau-1n)*w)throw Error("terminal cutoff");
      }
    }
  }
  return {...counts,higher_parity_tuples:[...branches].sort()};
}
console.log(JSON.stringify(testStripCaps()));
