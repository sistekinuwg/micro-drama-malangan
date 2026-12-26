#!/usr/bin/env python3
"""Structural/source tests; Node optional for JavaScript syntax/runtime smoke with DOM shim."""
from pathlib import Path
import csv,json,re,subprocess,sys,tempfile,shutil
P=Path(__file__).resolve().parents[1]
s=(P/'dashboard/index.html').read_text()
data=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',s,re.S)[1])
eps=data['episodes']; assert len(eps)==34 and sum(bool(e['scenes']) for e in eps)==11
assert len(data['masks'])==76 and len(data['timeline'])==15
assert len(data['tasks'])==85 and sum(t['status']=='ready' for t in data['tasks'])==5
scene_count=sum(len(e['scenes']) for e in eps); assert scene_count==72
lines=[l for e in eps for se in e['scenes'] for l in se['lines']]; assert len(lines)==71 and len({l['id'] for l in lines})==71
for ep in eps:
 if not ep['scenes']: continue
 assert ep['scenes'][0]['start']==0 and ep['scenes'][-1]['end']==ep['duration_seconds']
 assert all(b['start']==a['end'] for a,b in zip(ep['scenes'],ep['scenes'][1:]))
 for scene in ep['scenes']:
  assert scene['end']-scene['start']==10
  for l in scene['lines']:
   assert l['recorded_duration'] is None and l['status']=='belum direkam'
   assert l['text'] in (P/ep['source']).read_text() or ep['id']=='RUPA-01'
assert [e['id'] for e in eps if e['scenes'] and e['serial']=='RUPA']==['RUPA-01']
with (P/'dialogs/dialogue.csv').open(encoding='utf-8-sig') as f:assert len(list(csv.DictReader(f)))==71
assert len(json.loads((P/'dialogs/dialogue.json').read_text())['lines'])==71
assert '__DASHBOARD_DATA__' not in s
js=s.rsplit('<script>',1)[1].split('</script>',1)[0]
if shutil.which('node'):
 data_str=json.dumps(data,ensure_ascii=False)
 # DOM shim supplies form values and captures generated rendering strings, not layout.
 shim="""
const assert=require('node:assert/strict');
const elements=new Map();
function el(id){if(!elements.has(id))elements.set(id,{id,value:'',textContent:'',innerHTML:'',classList:{toggle(){},add(){},remove(){}},querySelectorAll(){return []},addEventListener(){},setAttribute(){}});return elements.get(id)}
global.document={getElementById:el,querySelectorAll(){return []}};
global.window={scrollTo(){}};
el('data').textContent=DATA_JSON;
"""
 checks="""
assert.equal(E.length,34);assert.equal(lines.length,71);assert.equal(done,51);assert.equal(ready,5);
assert.match(el('overview').innerHTML,/71/);assert.match(el('epRows').innerHTML,/RUPA-01/);
el('serialFilter').value='KLONO';filterEpisodes();assert.equal((el('epRows').innerHTML.match(/data-ep=/g)||[]).length,10);
renderDialogue();assert.equal((el('dialogRows').innerHTML.match(/class="scene"/g)||[]).length,12);
el('speakerFilter').value='Arga';renderDialogue();assert.equal(currentLines().length,5);
openEpisode('RUPA-01');assert.equal(currentLines().length,4);
el('taskStatus').value='ready';filterTasks();assert.match(el('taskCount').textContent,/5 tugas/);
el('maskSearch').value='MASK-069';filterMasks();assert.match(el('maskCount').textContent,/1 template/);
assert.match(el('timeline').innerHTML,/EVT-015/);
console.log('PASS JavaScript render/filter logic in DOM shim');
"""
 with tempfile.TemporaryDirectory() as d:
  f=Path(d)/'test.js';f.write_text('const DATA_JSON='+json.dumps(data_str,ensure_ascii=False)+';\n'+shim+js+checks);subprocess.run(['node','--check',str(f)],check=True);subprocess.run(['node',str(f)],check=True)
print('PASS: 34 episodes; 11 screenplay sources; 72 scenes; 71 unique lines; 76 masks; 15 events; 85 tasks; CSV/JSON and timing validated.')
