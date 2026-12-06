function checkEnvelope() {
  let original = 0, stronger = 0, evenEdge = 0;
  const examples = new Set();
  for (let q = 8; q <= 40; q++) for (let v = q; v <= 45; v++)
    for (let g = 3; g <= 15; g++) for (let c = 3; c <= 40; c++) {
      const L = 2*v + 2*g + c - 2 - q;
      const delta = 2*q - L;
      if (L < q + 7 || delta < 1) continue;
      const k = q + 1 - Math.ceil(L/2);
      const h = v + g - 1;
      for (let t = 1; t <= k; t++) {
        const K = 3*q - L + 4 - 2*t;
        const a = v - q, b = g - 3;
        const byIntegers = a + b <= delta + 1 - 2*t;
        if ((K > h) !== byIntegers || c !== q-delta-4-2*(a+b))
          throw Error("change of variables");
        if (!(K > h)) {
          if (delta % 2 === 0 && t === 1 + delta/2) evenEdge++;
          continue;
        }
        original++;
        if (t > Math.floor((delta+1)/2)) throw Error("strip bound");
        if (delta === 2) {
          if (t !== 1 || a + b > 1) throw Error("second boundary");
          const witness = [a,b,c-q,c+g-q].join(",");
          if (!["0,0,-6,-3","1,0,-8,-5","0,1,-8,-4"].includes(witness))
            throw Error("unlisted family");
          examples.add(witness); stronger++;
        }
      }
    }
  if (examples.size !== 3) throw Error("missing tested family");
  return {admitted_numerical_tuples:original,delta_two_tuples:stronger,
          excluded_even_edge_tuples:evenEdge,delta_two_offsets:[...examples].sort()};
}
console.log(JSON.stringify(checkEnvelope()));
