"use strict";

/* Recompute the class-number-one and -two CM orders and the bound on the
   intrinsic centre discriminant of a rational principally polarized CM
   abelian surface. Run with node verify.mjs. No numerical libraries required.
   The complete list of imaginary quadratic *fields* of these two class
   numbers is the external input (Watkins, Mathematics of Computation 73
   (2004), 907–938). The ring class formula then bounds every conductor. */

const degreeOne = [-3,-4,-7,-8,-11,-19,-43,-67,-163];
const degreeTwo = [-15,-20,-24,-35,-40,-51,-52,-88,-91,-115,-123,-148,-187,-232,-235,-267,-403,-427];

function gcd(a,b) {
  while (b !== 0) [a,b] = [b,a%b];
  return Math.abs(a);
}

function primes(n) {
  const out = [];
  for (let p=2; p*p<=n; p++) {
    if (n%p !== 0) continue;
    out.push(p);
    while (n%p === 0) n /= p;
  }
  if (n>1) out.push(n);
  return out;
}

function kroneckerAtPrime(d,p) {
  if (d%p === 0) return 0;
  if (p === 2) {
    const residue = ((d%8)+8)%8;
    return residue===1 || residue===7 ? 1 : -1;
  }
  const residue = ((d%p)+p)%p;
  for (let i=1; i<p; i++) if ((i*i)%p === residue) return 1;
  return -1;
}

function ringClassNumber(d,h,f) {
  if (f===1) return h;
  let numerator=h*f, denominator=d===-3?3 : d===-4?2 : 1;
  for (const p of primes(f)) {
    numerator *= p-kroneckerAtPrime(d,p);
    denominator *= p;
  }
  if (numerator%denominator) throw Error("nonintegral class number");
  return numerator/denominator;
}

function reducedPrimitiveForms(d) {
  const out=[];
  for (let a=1; 3*a*a<=-d; a++) {
    for (let b=-a; b<=a; b++) {
      const numerator=b*b-d;
      if (numerator%(4*a)!==0) continue;
      const c=numerator/(4*a);
      if (a>c || ((Math.abs(b)===a || a===c) && b<0)) continue;
      if (gcd(a,gcd(b,c))!==1) continue;
      out.push([a,b,c]);
    }
  }
  return out;
}

function orders() {
  const out={one:[],two:[]};
  // Since h(d f²) >= h(d) phi(f)/3, every order sought has phi(f)<=6.
  // Each prime-power factor of phi(f)^2/f is >=1, except for 2^1,
  // where it is 1/2. Hence f <= 2*6^2.
  for (const d of [...degreeOne,...degreeTwo]) {
    const h=degreeOne.includes(d)?1:2;
    for (let f=1; f<=72; f++) {
      const value=ringClassNumber(d,h,f);
      if (value>2) continue;
      const D=d*f*f, forms=reducedPrimitiveForms(D);
      if (forms.length!==value) throw Error("inconsistent form count for "+D);
      out[value===1?'one':'two'].push({D,f,d,forms});
    }
  }
  for (const array of Object.values(out)) array.sort((a,b)=>b.D-a.D);
  if (out.one.length!==13 || out.two.length!==29) throw Error("count mismatch");
  return out;
}

function gcdBig(a,b) {
  while (b!==0n) [a,b]=[b,a%b];
  return a<0n?-a:a;
}

class Rational {
  constructor(n,d=1n) {
    n=BigInt(n); d=BigInt(d);
    if (d<=0n) throw Error("nonpositive denominator");
    const g=gcdBig(n,d); this.n=n/g; this.d=d/g;
  }
  plus(x){return new Rational(this.n*x.d+x.n*this.d,this.d*x.d);}
  times(x){return new Rational(this.n*x.n,this.d*x.d);}
  over(x){return new Rational(this.n*x.d,this.d*x.n);}
  less(x){return this.n*x.d<x.n*this.d;}
  ceil(){return (this.n+this.d-1n)/this.d;}
}

function expBounds(x,N) {
  let term=new Rational(1), lower=term;
  for (let k=1;k<=N;k++) {
    term=term.times(x).over(new Rational(k));
    lower=lower.plus(term);
  }
  // Terms from index N+1 on are bounded by a geometric sequence.
  const first=term.times(x).over(new Rational(N+1));
  const ratio=x.over(new Rational(N+2));
  if (!ratio.less(new Rational(1))) throw Error("invalid geometric bound");
  const tail=first.over(new Rational(ratio.d-ratio.n,ratio.d));
  return [lower,lower.plus(tail)];
}

function discriminant() {
  const e4Upper=expBounds(new Rational(4),48)[1];
  const log10Upper=new Rational(230259,100000);
  const logTwoPiUpper=new Rational(1839,1000);
  const logMarkingUpper=new Rational(11);
  if (!new Rational(10).less(expBounds(log10Upper,24)[0])) throw Error("log 10 upper");
  if (!new Rational(44,7).less(expBounds(logTwoPiUpper,24)[0])) throw Error("log(2 pi) upper");
  if (!new Rational(51840).less(expBounds(logMarkingUpper,35)[0])) throw Error("log marking upper");
  if (!expBounds(new Rational(2),24)[1].less(new Rational(10))) throw Error("log 10 lower");
  const logDUpper=log10Upper.times(new Rational(56));
  const maxAtThreshold=logDUpper.times(new Rational(3,2)).plus(new Rational(6)).plus(logTwoPiUpper);
  if (!logMarkingUpper.less(maxAtThreshold)) throw Error("upper envelope");
  const rightAtThreshold=new Rational(51840*241*512).times(e4Upper).times(maxAtThreshold);
  const upperCeil=rightAtThreshold.ceil();
  const gap=10n**14n-upperCeil;
  if (gap<=29700000000000n) throw Error("insufficient discriminant margin");
  // For t=log D >= 56 log 10, the logarithmic expression dominates 1
  // and log(51840). Its value > 6 makes exp(t/4)/(1.5t+6+log(2pi))
  // strictly increasing. Thus every D >= 10^56 is excluded.
  return {D_threshold:"1e56",left_at_threshold:"100000000000000",
          rhs_at_threshold_at_most:upperCeil.toString(),certified_margin_at_least:gap.toString(),
          log_10_upper:"230259/100000",log_2pi_upper:"1839/1000",exp4_terms:49};
}

const classified=orders();
const result={field_inputs:{class_number_one:degreeOne,class_number_two:degreeTwo},
       order_discriminants_and_forms:classified,rational_singular_moduli:classified.one.length,
       quadratic_conjugate_pairs:classified.two.length,
       rational_product_polarized_points:classified.one.length*(classified.one.length+1)/2+classified.two.length,
       rational_surface_discriminant:discriminant()};
console.log(JSON.stringify(result,null,2));
