
const mod = value => ((value % 5) + 5) % 5;

function scalarField() {
  return {
    degree: 1,
    zero: [0],
    one: [1],
    add: (a, b) => [mod(a[0] + b[0])],
    mul: (a, b) => [mod(a[0] * b[0])],
  };
}

function extend(base, radicand) {
  const n = base.degree;
  const embed = value => value.concat(base.zero);
  return {
    degree: 2 * n,
    zero: embed(base.zero),
    one: embed(base.one),
    embed,
    generator: base.zero.concat(base.one),
    add: (a, b) => a.map((value, i) => mod(value + b[i])),
    mul(a, b) {
      const a0 = a.slice(0, n);
      const a1 = a.slice(n);
      const b0 = b.slice(0, n);
      const b1 = b.slice(n);
      const low = base.add(base.mul(a0, b0), base.mul(radicand, base.mul(a1, b1)));
      const high = base.add(base.mul(a0, b1), base.mul(a1, b0));
      return low.concat(high);
    },
  };
}

function power(field, element, exponent) {
  let result = field.one;
  while (exponent > 0n) {
    if (exponent & 1n) result = field.mul(result, element);
    exponent >>= 1n;
    if (exponent) element = field.mul(element, element);
  }
  return result;
}

function equal(a, b) {
  return a.every((value, i) => value === b[i]);
}

let field = extend(scalarField(), [3]); // B_0^2 = 1/2 = 3 modulo 5.
let a = field.one;
let b = field.generator;
let realA = 1;
let realB = 1 / Math.sqrt(2);
let maxError = 0;
const checks = [];

for (let k = 1; k <= 7; k++) {
  const nextA = field.add(a, b);
  const radicand = field.mul(a, b).map(value => mod(4 * value));
  const order = 5n ** BigInt(field.degree);
  const minusOne = field.one.map(value => mod(-value));
  if (!equal(power(field, radicand, (order - 1n) / 2n), minusOne)) {
    throw Error("The quadratic radicand must be nonsquare at k=" + k);
  }
  if (equal(power(field, nextA, 5n ** BigInt(field.degree / 2)), nextA)) {
    throw Error("A_k lies in the unique proper maximal subfield at k=" + k);
  }
  const expectedSquare = k !== 1;
  const isSquare = equal(power(field, nextA, (order - 1n) / 2n), field.one);
  if (isSquare !== expectedSquare) throw Error("Wrong square class modulo 5");
  [realA, realB] = [realA + realB, 2 * Math.sqrt(realA * realB)];
  const theta = tau => 1 + 2 * Array.from({length: 10}, (_, i) => Math.exp(-Math.PI * tau * (i + 1) ** 2)).reduce((x,y) => x+y,0);
  const error = Math.abs(Math.sqrt(realA / 2 ** k) - theta(2 ** k) / theta(1));
  maxError = Math.max(maxError, error);
  checks.push({k, level: 2 ** k, finiteFieldDegreeOfSquare: field.degree, expectedRationalDegree: 2 ** (k + k % 2), error});
  if (k < 7) {
    field = extend(field, radicand);
    a = field.embed(nextA);
    b = field.generator;
  }
}
console.log(JSON.stringify({checks,maxError},null,2));
