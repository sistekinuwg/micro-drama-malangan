#!/usr/bin/env python3
"""Compile dashboard and dialogue exports from canonical screenplay/bibles, standard library only."""
from pathlib import Path
import json, re, csv, io, hashlib
P=Path(__file__).resolve().parents[1]
SERIALS=['RUPA','KLONO','SEK','BAP','PER']
NAMES={'RUPA':'Rupa Tanpa Nama','KLONO':'Klono','SEK':'Sekartaji','BAP':'Bapang','PER':'Peralihan'}
VOICE={'Arga':('CHAR-003','Indonesia natural; bariton muda, intensitas terkendali'),'Nara':('CHAR-006','Indonesia natural; remaja ringan'),'Ibu':('CHAR-007','Indonesia natural; matang, lembut'),'Mentor':('CHAR-008','Indonesia natural; bariton berat, tenang'),'Sekutu':('CHAR-009','Indonesia natural; bass lembut'),'Pelaku':('CHAR-014','Indonesia natural; remaja, gugup'),'Raka':('CHAR-001','Indonesia natural; tenor hangat, tulus'),'Sekartaji':('CHAR-002','Indonesia natural; alto lembut'),'Jaya':('CHAR-004','Arekan Malangan medhok; tenor, jahil'),'Sistem':('VOICE-SYSTEM','Indonesia natural; netral, tidak emosional'),'Pengawas':('VOICE-EXTRA-PENGAWAS','Indonesia natural; jelas, resmi')}
def read(p):return p.read_text(encoding='utf-8')
def rel(p):return str(p.relative_to(P))
def rows(t):return [list(map(str.strip,l.strip().strip('|').split('|'))) for l in t.splitlines() if l.startswith('|') and not re.match(r'^\|[- :]+\|',l)]
def line(ep,scene,n,speaker,text,cue=''):
    vid,direction=VOICE.get(speaker,('VOICE-EXTRA-'+re.sub(r'[^A-Z0-9]+','-',speaker.upper()),'Indonesia natural; sesuaikan konteks naskah'))
    return {'id':f"{ep}-S{scene:02d}-L{n:02d}",'speaker':speaker,'voice_id':vid,'text':text,'direction':direction,'cue':cue,'recorded_duration':None,'status':'belum direkam'}
def parse_klono(p,ep):
    blocks=re.split(r'^## (?:KLO-\d+-S|Scene )([0-9]+)[^\n]*?(\d{2,3})[–-](\d{2,3}) detik[^\n]*\n',read(p),flags=re.M)
    result=[]
    for k in range(1,len(blocks),4):
        s,a,b,body=blocks[k:k+4];s,a,b=map(int,(s,a,b))
        d=re.search(r'^- Dialog: (.+)$',body,re.M); assert d,(p,s)
        cue=re.search(r'^- Emosi: (.+)$',body,re.M)
        cue=cue[1] if cue else 'Natural sesuai aksi; pertahankan intensitas adegan.'
        # Semicolon between speakers only, not normal punctuation.
        split=re.split(r';\s*(?=[\w ]+: )',d[1])
        ls=[line(ep,s,i,*x.split(': ',1),cue) for i,x in enumerate(split,1)]
        act=re.search(r'^- (?:Kamera/aksi|Aksi dan blocking): (.+)$',body,re.M)
        result.append({'scene':s,'start':a,'end':b,'action':act[1] if act else '', 'lines':ls})
    assert len(result)==(12 if ep=='KLONO-01' else 6),(p,len(result))
    return result
def parse_rupa(p):
    blocks=re.split(r'^## Klip (\d+) \((\d+)–(\d+) detik\)[^\n]*\n',read(p),flags=re.M)
    result=[]; host={2:'Jaya',3:'Arga',4:'Raka',6:'Sekartaji'}
    for k in range(1,len(blocks),4):
        s,a,b,body=blocks[k:k+4];s,a,b=map(int,(s,a,b))
        ls=[]
        if s in host:
            if s==2:
                t=re.search(r'\*Naskah Input TTS:\* `(.+?)`',body)[1]
                t=re.sub(r'\[[^\]]+\]\s*','',t)
                cue='Tertawa kecil, mengejek; jeda pendek sebelum Umak.'
            else:
                t=re.search(r'\*Baris:\* "(.+?)"',body)[1]
                cue={3:'Bariton rendah, bisik tajam, tenang.',4:'Tenor tulus, tegas.',6:'Lembut dan kaget.'}[s]
            ls=[line('RUPA-01',s,1,host[s],t,cue)]
        act=re.search(r'^- \*\*Aksi Fisik:\*\* (.+)$',body,re.M)
        action=act[1].replace('dua titik mata','tanpa fitur wajah') if act else ''
        result.append({'scene':s,'start':a,'end':b,'action':action,'lines':ls})
    assert len(result)==6
    return result
episodes=[]
for code in SERIALS:
    bible=next((P/'serials'/code).glob('*SeriesBible*')); rr=rows(read(bible))
    for row in rr[1:]:
        if len(row)!=5 or not row[0].isdigit():continue
        no,title,event,plot,hook=row; ep=code+'-'+no
        source=None;scenes=[]
        if code=='KLONO':
            source=next((P/'serials'/code).glob(f'*EP{no}_Screenplay_*')); scenes=parse_klono(source,ep)
        elif ep=='RUPA-01':
            source=P/'archive/rupa-tanpa-nama-topeng-malang-repo/006_RUPA_TANPA_NAMA_EP01_Screenplay_26122026.md';scenes=parse_rupa(source)
        episodes.append({'id':ep,'serial':code,'title':title,'event':event,'plot':plot,'hook':hook,'duration_seconds':120 if ep=='KLONO-01' else 60,'status':'dialog tersedia' if scenes else 'rencana','source':rel(source) if source else rel(bible),'continuity': 'serials/RUPA/022_RUPA_EP01_ScreenplayContinuity_26122026.md' if ep=='RUPA-01' else None,'scenes':scenes})
assert len(episodes)==34
assert sum(bool(e['scenes']) for e in episodes)==11
timeline=[dict(zip(['id','time','event','reveal','depends'],r)) for r in rows(read(next((P/'docs').glob('004*'))))[1:] if len(r)==5 and r[0].startswith('EVT-')]
m=json.loads(read(P/'production/KLONO_EP01/manifest.json'))
tasks=[{'id':k,**v} for k,v in m['nodes'].items()]
data={'version':'1.1','snapshot':'26 Desember 2026 · WIB','serials':NAMES,'episodes':episodes,'tasks':tasks,'timeline':timeline,'masks':json.loads(read(P/'db/masks.json')),'canon':json.loads(read(P/'db/canon_registry.json'))}
D=P/'dialogs'; D.mkdir(exist_ok=True)
all_lines=[]
for e in episodes:
    if not e['scenes']:continue
    for s in e['scenes']:
        for l in s['lines']:all_lines.append({'episode':e['id'],'scene':s['scene'],'start':s['start'],'end':s['end'],**l})
(D/'dialogue.json').write_text(json.dumps({'episodes':[e for e in episodes if e['scenes']], 'lines':all_lines},ensure_ascii=False,indent=2)+'\n')
with (D/'dialogue.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(all_lines[0]));w.writeheader();w.writerows(all_lines)
stamp='26122026_2334'
for i,e in enumerate([x for x in episodes if x['scenes']],24):
    code,no=e['id'].split('-'); path=D/f'{i:03d}_{code}_EP{no}_DialogVO_{stamp}.md'
    out=[f"# {code} EP{no} — {e['title']}",f"**Sumber:** `{e['source']}`",f"**Event:** {e['event']} · **Durasi rencana:** {e['duration_seconds']} detik · **Status:** teks siap direview; audio belum direkam.",'','Dialog master tidak diubah. Arahan performa di luar teks; gunakan tag hanya bila model yang dipilih mendukung. Slot adegan bukan timestamp audio aktual.']
    if e['continuity']:out.append(f"**Koreksi aktif:** `{e['continuity']}`; alarm #22/#33 bukan transformasi Raka.")
    for s in e['scenes']:
        out.extend(['',f"## S{s['scene']:02} · {s['start']:03}–{s['end']:03} detik",f"**Aksi:** {s['action']}"])
        if not s['lines']:out.append('**Tanpa dialog.** Sisakan ambience dan aksi.')
        for l in s['lines']:
            out.extend([f"**{l['id']} · {l['speaker']} ({l['voice_id']})**",f"> {l['text']}",f"Arahan: {l['direction']}; {l['cue']}",'Durasi rekaman aktual: belum tersedia.'])
    out.extend(['','## QC','- [ ] Karakter / register sesuai canon.','- [ ] Rekam dan ukur tiap baris; konfirmasi jeda, trim jika diperlukan tanpa mengubah dialog master.','- [ ] Sinkronkan klip dan SFX; tidak ada hard text baked-in.'])
    path.write_text('\n'.join(out)+'\n',encoding='utf-8')
html=read(P/'dashboard/template.html').replace('__DASHBOARD_DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
(P/'dashboard/index.html').write_text(html,encoding='utf-8')
print(f"Dashboard: {len(episodes)} episodes, {sum(bool(e['scenes']) for e in episodes)} scripts, {len(all_lines)} lines, {len(tasks)} tasks, {len(timeline)} events.")
