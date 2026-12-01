const fs = require('node:fs');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const html = fs.readFileSync(process.argv[2], 'utf8');
const read = name => JSON.parse(html.match(new RegExp('const ' + name + '\\s*=\\s*([\\s\\S]*?);\\s*\\n'))[1]);
const vocab = read('DEFAULT_VOCAB');
const grammar = read('GRAMMAR');
const bank = read('readingBank');
assert.equal(vocab.length, 3914);
assert.equal(grammar.length, 130);
assert.equal(bank.medium.length, 120);
assert.equal(bank.long.length, 80);

const segmenter = new Intl.Segmenter('ja', {granularity: 'word'});
const byCard = {};
const byText = {};
const grammarEnding = word => word.replace(/[①-⑳]/gu, '').split(/[〜～]/u).pop().trim();
for (const [kind, cards] of [['v', vocab], ['g', grammar]]) {
  for (const card of cards) {
    byCard[kind + ':' + card.id] = {word: card.w, confirmed: [], candidates: []};
  }
}

for (const [level, rows] of Object.entries(bank)) {
  for (const row of rows) {
    const text = row.id || 'legacy:' + crypto.createHash('sha256').update(row.ja).digest('hex').slice(0, 20);
    assert(!byText[text], text);
    const entry = byText[text] = {level, title: row.title, confirmed: {}, candidates: {}};
    const tokens = [...segmenter.segment(row.ja)];
    const boundaries = new Set(tokens.flatMap(t => [t.index, t.index + t.segment.length]));
    const add = (tier, key, evidence) => {
      if (entry[tier][key]) return;
      entry[tier][key] = evidence;
      byCard[key][tier].push(text);
    };
    for (const note of row.contextNotes || []) {
      const key = note.kind + ':' + note.id;
      if (byCard[key] && note.meaning?.trim() && note.quote && row.ja.includes(note.quote)) {
        add('confirmed', key, {quote: note.quote, meaning: note.meaning, basis: 'existing context note'});
      }
    }
    for (const [kind, cards] of [['v', vocab], ['g', grammar]]) {
      for (const card of cards) {
        const key = kind + ':' + card.id;
        if (entry.confirmed[key]) continue;
        if (key === 'g:122') {
          const occurrences = [...row.ja.matchAll(/[てで]いただ(?:く|き|い[たて]|け|か)/gu)]
            .map(match => {
              const prefix = row.ja.slice(Math.max(0, match.index - 2), match.index);
              return {quote: match[0], index: match.index,
                contextCheck: /(?:させ|[かがさたなばまらわ]せ)$/u.test(prefix)
                  ? 'possible causative; compare g:121' : 'check recipient and actor'};
            });
          if (occurrences.length) {
            add('candidates', key, {...occurrences[0], basis: 'grammar inflection', occurrences});
          }
          continue;
        }
        const form = kind === 'g' ? grammarEnding(card.w) : card.w;
        if (!form) continue;
        for (let i = row.ja.indexOf(form); i >= 0; i = row.ja.indexOf(form, i + 1)) {
          if (kind === 'v' && !(boundaries.has(i) && boundaries.has(i + form.length))) continue;
          add('candidates', key, {quote: form, index: i, basis: kind === 'v' ? 'token-aligned surface' : 'grammar fragment'});
          break;
        }
      }
    }
  }
}
const summary = {};
for (const kind of ['v', 'g']) {
  const entries = Object.entries(byCard).filter(([key]) => key.startsWith(kind + ':'));
  summary[kind] = {
    total: entries.length,
    confirmed: entries.filter(([, x]) => x.confirmed.length).length,
    confirmedByLength: Object.fromEntries(['medium', 'long'].map(level =>
      [level, entries.filter(([, x]) => x.confirmed.some(id => byText[id].level === level)).length])),
    oneConfirmedText: entries.filter(([, x]) => x.confirmed.length === 1).map(([id]) => id),
    candidateOnly: entries.filter(([, x]) => !x.confirmed.length && x.candidates.length).map(([id]) => id),
    noObservedMatch: entries.filter(([, x]) => !x.confirmed.length && !x.candidates.length).map(([id]) => id),
  };
}
process.stdout.write(JSON.stringify({sourceSha256: crypto.createHash('sha256').update(html).digest('hex'), summary, byCard, byText}));
