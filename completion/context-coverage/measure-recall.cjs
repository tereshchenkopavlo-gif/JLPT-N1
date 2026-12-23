// Usage: node measure-recall.cjs index.json morphology-index.json links.json
const fs = require('node:fs');
const assert = require('node:assert/strict');
const [base, morphology, links] = process.argv.slice(2).map(path => JSON.parse(fs.readFileSync(path)));
assert.equal(base.sourceSha256, morphology.sourceSha256);
const seen = new Set();
const rows = links.map(([text, card, quote]) => {
  const key = JSON.stringify([text, card]);
  assert(!seen.has(key), key);
  seen.add(key);
  assert(base.byText[text] && base.byCard[card], key);
  const surface = Object.hasOwn(base.byText[text].candidates, card);
  const hit = morphology.byText[text].candidates[card];
  assert(!surface || hit, key);
  return {text, card, quote, surface, morphology: hit?.basis ?? null};
});
console.log(JSON.stringify({sourceSha256: base.sourceSha256, count: rows.length,
  surfaceFound: rows.filter(row => row.surface).length,
  morphologyFound: rows.filter(row => row.morphology).length,
  misses: rows.filter(row => !row.morphology),
  rows}, null, 2));
