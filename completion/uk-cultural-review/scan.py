import json,re
from pathlib import Path
s=Path('base.html').read_text()
def get(n): return json.JSONDecoder().raw_decode(s,re.search(r'const '+n+r'\s*=\s*',s).end())[0]
p=re.compile('神社|お寺|寺院|仏壇|祭り|縁日|町内会|自治会|公民館|役所|市役所|区役所|交番|旅館|銭湯|温泉|畳|床の間|玄関|のれん|お盆|初詣|参拝')
for n in ('VOCAB_DETAILS_BY_ID','GRAMMAR_DETAILS_BY_ID'):
 for id,d in get(n).items():
  if p.search(d.get('w','')): print(n[:1],id,'head',d.get('w'),d.get('t'))
  for i,(j,u) in enumerate(zip(d.get('examples',[]),d.get('exampleTranslations',[]))):
   if p.search(j) or re.search('святилищ',u): print(n[:1],id,i,j,u,sep=' | ')
for level,rows in get('readingBank').items():
 for i,d in enumerate(rows):
  if p.search(d['ja']) or 'святилищ' in d.get('uk',''):
   print(level,d.get('id',i),d['title'], [(m.group(),d['ja'][max(m.start()-10,0):m.end()+10]) for m in p.finditer(d['ja'])][:10], [x[:350] for x in re.split(r'\n+',d.get('uk','')) if re.search('храм|святилищ|лазн|рада|муніцип|управ|канцел|фестив|свят|купал|пункт|татамі|готел',x,re.I)][:2])
