import json,re,os
from pathlib import Path

def words(s):
 return re.findall(r'[^\W_]+',s)
def names(s):
 return [w for w in words(s) if w[0].isupper() and w!='I']
def answer(d):
 m={w.lower() for w in words(d['message']) if len(w)>2}
 recalled=[]
 last=''
 for line in d['history']:
  if line.startswith('user: '):
   if m.intersection(w.lower() for w in words(line[6:])):
    recalled+=names(line[6:])
  else:
   last=line[11:]
 mood=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug rest breathe vent woohoo together puzzle'.split()))[d['mood']]
 reply=d['name']+', '+mood+'! '+ ' '.join(dict.fromkeys(recalled))
 if words(reply.lower())==words(last.lower()):
  reply+=' here'
 memory=[]
 for n in dict.fromkeys(names(d['message'])):
  if memory and len(memory[-1])+len(n)<100:
   memory[-1]+=' '+n
  else:
   memory.append(n)
 return {'reply':reply.strip(),'remember':memory}
for p in Path(os.getenv('MAKEFUN_INPUT_DIR','/input')).glob('*.in'):
 Path(os.getenv('MAKEFUN_OUTPUT_DIR','/output'),p.stem+'.out').write_text(json.dumps(answer(json.loads(p.read_text())),ensure_ascii=False)+'\n')
