// Compare two version strings the way the rest of the collection does.
// Uses semver so the comparison rules match what npm itself applies.
const semver = require('semver');

function newer(a, b) {
  const va = semver.coerce(a);
  const vb = semver.coerce(b);
  if (!va || !vb) return null;
  return semver.gt(va, vb) ? a : b;
}

function selfTest() {
  const cases = [
    ['1.2.3', '1.10.0', '1.10.0'],
    ['v2.0', '1.99.99', 'v2.0'],
    ['nope', '1.0.0', null],
  ];
  let bad = 0;
  for (const [a, b, want] of cases) {
    const got = newer(a, b);
    if (got !== want) {
      console.log(`fail: newer(${a}, ${b}) = ${got}, want ${want}`);
      bad++;
    }
  }
  console.log(bad ? `${bad} failing case(s)` : 'ok');
  return bad ? 1 : 0;
}

if (require.main === module) {
  if (process.argv[2] === '--self-test') process.exit(selfTest());
  const [a, b] = process.argv.slice(2);
  if (!a || !b) {
    console.log('usage: node slugcheck.js VERSION VERSION');
    process.exit(2);
  }
  console.log(newer(a, b));
}

module.exports = { newer };
