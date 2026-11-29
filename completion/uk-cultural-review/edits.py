import hashlib,json,re,subprocess,sys
from pathlib import Path
source,output=map(Path,sys.argv[1:])
raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest() in {
 "06a7d463257c83816b28532a261d0be42728386655722c8c58a2231b28f174c7",
 "4a5d45d3c6e989feda2eb59127ac7eb8b22e47d63e68ffa514e4597b8c13ac10",
}
html=raw.decode()
start=re.search(r'const VOCAB_DETAILS_BY_ID\s*=\s*',html).end()
cards,end=json.JSONDecoder().raw_decode(html,start)
block=html[start:end]
changes=[
 ("407","exampleTranslations",0,"У декоративній ніші кімнати стояла композиція із сезонних квітів.","床の間: незнайоме «токонома» без пояснення не дає образу ніші."),
 ("1026","exampleTranslations",0,"Багато родичів тих, хто складає іспити, відвідують синтоїстський храм, щоб помолитися за їхній успіх.","神社: «святилище» не називає конкретного типу храму."),
 ("1074","exampleTranslations",0,"Вони оголосили, що планують провести весільну церемонію наступної весни в синтоїстському храмі на батьківщині.","神社・郷里: погоджене користувачем уточнення місця церемонії."),
 ("1088","t",None,"територія синтоїстського або буддійського храму","神社や寺: конкретизує обидва типи споруд."),
 ("1088","usage",None,cards["1088"]["usage"].replace("Територія храму чи святилища","Територія синтоїстського або буддійського храму"),"境内: узгоджує пояснення зі значенням і зберігає розрізнення."),
 ("1088","exampleTranslations",0,"На Новий рік територію синтоїстського храму вщерть заповнюють відвідувачі.","神社の境内: тип храму прямо названо в оригіналі."),
 ("1088","exampleTranslations",1,"Стара велика криптомерія на території храму має статус природної пам’ятки міста.","境内: тут тип храму не уточнено; конкретизація була б припущенням."),
 ("1889","exampleTranslations",1,"Багато людей відвідали синтоїстський храм, щоб помолитися за успіх у торгівлі.","神社・参拝: конкретний храм і звична мета відвідин."),
 ("2119","exampleTranslations",0,"Цей синтоїстський храм відомий своєю понад тисячолітньою історією.","神社・古社: передано тип споруди та давність."),
 ("3670","exampleTranslations",0,"Цей традиційний японський готель має чудове розташування з краєвидом на море.","旅館: пояснює тип закладу без незнайомої транслітерації."),
]
def enc(v):return json.dumps(v,ensure_ascii=False)
report=[]
rollback=[]
for id,field,i,new,reason in changes:
 row=cards[id]
 v=row[field]
 old=v if i is None else v[i]
 assert old!=new and block.count(enc(old))==1 and enc(new) not in block
 block=block.replace(enc(old),enc(new),1)
 rollback.append((enc(new),enc(old)))
 if i is None:row[field]=new
 else:v[i]=new
 report.append(dict(id=int(id),field=field,index=i,japanese=row['m'] if i is None else row['examples'][i],before=old,after=new,reason=reason,confidence="high"))
assert json.loads(block)==cards
candidate=html[:start]+block+html[end:]
for new,old in reversed(rollback):block=block.replace(new,old,1)
assert (html[:start]+block+html[end:]).encode()==raw
for script in re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',candidate,re.S):
 subprocess.run(['node','--check'],input=script,text=True,check=True)
output.write_bytes(candidate.encode())
print(json.dumps(dict(fields=report,sha256=hashlib.sha256(output.read_bytes()).hexdigest()),ensure_ascii=False,indent=2))
