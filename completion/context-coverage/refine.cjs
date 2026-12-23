// Usage: node refine.cjs morphology-index.json [verified-fallback.json|-] prior-pilot.json
const fs = require('node:fs');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const sha = s => crypto.createHash('sha256').update(s).digest('hex');
const index = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const cards = Object.keys(index.byCard);
const texts = Object.entries(index.byText);
const previous = new Set(Object.values(JSON.parse(fs.readFileSync(process.argv[4], 'utf8')).benchmark).flatMap(g => g.sample.map(x => x.textId + ':' + x.id)));
const norm = x => x.normalize('NFKC');
const hist = (rows, value) => {
  const counts = {};
  for (const row of rows) {
    const key = value(row);
    counts[key] = (counts[key] || 0) + 1;
  }
  return counts;
};
const strata = {};
for (const [textId, text] of texts) {
  for (const [id, hit] of Object.entries(text.candidates)) {
    assert(index.byCard[id].candidates.includes(textId));
    const word = norm(index.byCard[id].word);
    const kanaOnly = /^[\p{Script=Hiragana}\p{Script=Katakana}ー]+$/u;
    const sameLemma = hit.lemma && norm(hit.lemma) === word;
    const rule = id.startsWith('g:') ? 'grammar-review' :
      /[〜～]/u.test(word) ? 'affix-review' :
      /^(助詞|助動詞|記号),/u.test(hit.pos || '') && !sameLemma ? 'nonlexical-token' :
      hit.basis === 'reading or spelling variant' && !sameLemma &&
        /\p{Script=Han}/u.test(word) && /\p{Script=Han}/u.test(hit.lemma || '') ?
        'different-kanji-review' :
      sameLemma && !kanaOnly.test(word) ? 'lemma-review' : 'context-review';
    const key = textId + ':' + id;
    const group = strata[rule + ':' + text.level] ??= [];
    group.push({key, id, textId, word, ...hit});
  }
}
const validation = Object.fromEntries(Object.entries(strata).map(([group, rows]) => [
  group, {count: rows.length, sample: rows.filter(x => !previous.has(x.key))
    .sort((a,b) => sha('holdout-v2:' + a.key).localeCompare(sha('holdout-v2:' + b.key))).slice(0, 3)}
]));
const density = Object.fromEntries(['medium','long'].map(level => {
  const rows = texts.filter(([,t]) => t.level === level);
  const count = (t,k) => Object.keys(t.confirmed).filter(id=>id.startsWith(k+':')).length;
  const breadth = k => new Set(rows.flatMap(([,t])=>Object.keys(t.confirmed)).filter(id=>id.startsWith(k+':'))).size;
  return [level,{vocabulary:hist(rows, ([,t])=>count(t,'v')), grammar:hist(rows, ([,t])=>count(t,'g')),
    total:hist(rows, ([,t])=>Object.keys(t.confirmed).length),
    breadth:{vocabulary:breadth('v'),grammar:breadth('g')}}];
}));
const fallback = process.argv[3] !== '-' ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : null;
if (fallback) assert.equal(fallback.sourceSha256,index.sourceSha256);
const sessions = Array.from({length:120},(_,i)=>{
  const ranked = k => cards.filter(id=>id.startsWith(k+':')).map(id=>[id,sha(i+':'+id)]).sort((a,b)=>a[1].localeCompare(b[1])).map(([id])=>id);
  const [v,g] = [ranked('v'),ranked('g')];
  const required = [...v.slice(0,6),...g.slice(0,2)];
  const fixed = [...required,...v.slice(6,8)];
  const score = (ids,t) => ids.filter(id=>Object.hasOwn(t.confirmed,id)).length;
  let fixedScore = 0;
  let best;
  for (const [id,t] of texts) {
    fixedScore = Math.max(fixedScore,score(fixed,t));
    const options = v.slice(6,30);
    const optional = [...options.filter(x=>Object.hasOwn(t.confirmed,x)),...options.filter(x=>!Object.hasOwn(t.confirmed,x))].slice(0,2);
    const adapted = [...required,...optional];
    const n = score(adapted,t);
    if (!best || n > best.n || (n===best.n && id < best.id)) best={id,t,n,adapted};
  }
  const missing = best.adapted.filter(id=>!Object.hasOwn(best.t.confirmed,id));
  const micros = missing.filter(id=>fallback?.micro?.[id]);
  const exercises = missing.filter(id=>!micros.includes(id)&&fallback?.exercise?.[id]);
  const examples = missing.filter(id=>!micros.includes(id)&&!exercises.includes(id)&&fallback?.example?.[id]);
  return {fixed:fixedScore,adapted:best.n,micro:micros.length,exercise:exercises.length,
    example:examples.length,unaccounted:missing.length-micros.length-exercises.length-examples.length};
});
console.log(JSON.stringify({sourceSha256:index.sourceSha256,validation,density,
  fixed:hist(sessions,s=>s.fixed),adapted:hist(sessions,s=>s.adapted),
  fallbackProvided:Boolean(fallback),totals:Object.fromEntries(Object.keys(sessions[0]).map(k=>[k,sessions.reduce((n,s)=>n+s[k],0)]))},null,2));
