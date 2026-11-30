// Usage: node pilot.cjs morphology-index.json
const fs = require('node:fs');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const index = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const cards = Object.entries(index.byCard);
const texts = Object.entries(index.byText);
const hash = value => crypto.createHash('sha256').update(value).digest('hex');
const normalize = value => value.normalize('NFKC').replace(/[ァ-ヶ]/gu, c =>
  String.fromCharCode(c.charCodeAt(0) - 96));
const headCounts = new Map();
for (const [id, card] of cards) {
  if (!id.startsWith('v:')) continue;
  const head = normalize(card.word);
  headCounts.set(head, (headCounts.get(head) || 0) + 1);
}
const strata = {};
for (const [textId, text] of texts) {
  for (const [id, match] of Object.entries(text.candidates)) {
    assert(index.byCard[id].candidates.includes(textId));
    const head = normalize(index.byCard[id].word);
    const tier = id.startsWith('g:') ? 'grammar-context' :
      match.basis === 'dictionary lemma' && /^名詞|^動詞|^形容詞/u.test(match.pos) &&
      normalize(match.lemma) === head && headCounts.get(head) === 1 ? 'lemma-form' :
      match.basis === 'reading or spelling variant' ? 'reading-context' : 'lexical-context';
    const group = strata[tier + ':' + text.level] ??= [];
    group.push({id, textId, ...match, key: hash(textId + ':' + id)});
  }
}
const benchmark = Object.fromEntries(Object.entries(strata).map(([stratum, rows]) =>
  [stratum, {count: rows.length, sample: rows.sort((a,b) => a.key.localeCompare(b.key)).slice(0, 8)}]));

// Deterministic synthetic sessions. Confirmed edges are the only scoring input.
const sessions = Array.from({length: 120}, (_, i) => {
  const ranked = kind => cards.filter(([id]) => id.startsWith(kind + ':'))
    .map(([id]) => [id, hash(i + ':' + id)]).sort((a,b) => a[1].localeCompare(b[1]));
  const due = [...ranked('v').slice(0, 8), ...ranked('g').slice(0, 2)].map(([id]) => id);
  const scores = texts.map(([id,t]) => [id, due.filter(card => card in t.confirmed).length]);
  return {covered: Math.max(...scores.map(([,n]) => n)), total: due.length};
});
const textFirst = texts.map(([,text]) => {
  const ids = Object.keys(text.confirmed);
  return {level: text.level, availableAnchors: ids.length, previewCap: Math.min(ids.length, 10)};
});
console.log(JSON.stringify({sourceSha256: index.sourceSha256, benchmark, sessions, textFirst}, null, 2));
