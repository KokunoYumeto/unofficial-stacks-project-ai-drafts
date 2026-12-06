const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {markedIndices} = require('./marked_indices');
const {checkWithDivisionPolynomials} = require('./division_polynomials');
const {markedDivisibilitySieve, verifyTripleExclusions} = require('./global_three_division');
const read = name => fs.readFileSync(path.join(__dirname, name), 'utf8');
const reference = JSON.parse(read('marked_indices.json'));
const jacobian = markedIndices(200, true);
const division = checkWithDivisionPolynomials(200);
assert.equal(jacobian.parameterCount, reference.parameterCount);
assert.equal(jacobian.models, reference.models);
assert.deepEqual(jacobian.total, reference.total);
assert.deepEqual(division.counts, reference.total);
assert.deepEqual(jacobian.modelTypes, reference.modelTypes);
assert.deepEqual(jacobian.byModel, reference.perModel);
const byClass = new Map(division.grouped);
let classes = 0;
for (const [d, row] of jacobian.byModel) {
  for (const cell of row.split(',')) {
    const [k, n] = cell.split('=');
    assert.equal(byClass.get(d+'|'+k), Number(n));
    classes++;
  }
}
assert.equal(classes, byClass.size);
const marks = jacobian.largeOrTorsion.map(([d,a,b,k]) => [a,b,d,k]);
assert.deepEqual(marks, [[-1,1,2,'T'], [2,1,2,'T'], [1,2,2,'T']]);
const witnesses = read('three_division_witnesses.tsv').trim().split('\n').slice(1)
  .map(line => line.split('\t').map(Number));
const ordered = rows => rows.map(row => row.join(',')).sort();
assert.deepEqual(ordered(witnesses.map(([a,b,d,k]) => [d,a,b,k])), ordered(jacobian.positive));
const regenerated = markedDivisibilitySieve(jacobian.positive, 73);
assert.equal(regenerated.remaining.length, 0);
assert.deepEqual(ordered(regenerated.certificates.map(row => row.slice(0,5))), ordered(witnesses));
const finite = verifyTripleExclusions(witnesses);
assert.deepEqual(finite, JSON.parse(read('finite_reduction_result.json')));
console.log(JSON.stringify({parameters:jacobian.parameterCount,models:jacobian.models,
  localExponents:jacobian.total,modelExponentPairs:classes,finite,threePrimitive:jacobian.parameterCount-marks.length}, null, 2));
