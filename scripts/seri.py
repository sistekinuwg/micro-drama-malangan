import sys,json,re
from pathlib import Path
from datetime import datetime,timezone,timedelta
cmd,folder,*args=sys.argv[1:]
d=Path(folder); m=d/'manifest.json'
if cmd=='init':
 title,n=args;n=int(n);assert 1<=n<=180
 stamp=datetime.now(timezone(timedelta(hours=7))).strftime('%d%m%Y_%H%M')
 d.mkdir(parents=True,exist_ok=False)
 nodes={}
 def add(name,deps,job):
  i=str(len(nodes)+1).zfill(3)
  nodes[i]=dict(name=name,file=f'{i}_{name}_{stamp}.md',deps=deps.split(),job=job)
  return i
 add('konsep','', 'Tentukan tujuan cerita dan batas pekerjaan.')
 add('brief','001','Catat sasaran, pesan, batas durasi, keluaran dan bahasa.')
 add('lima_ide','002','Bandingkan lima premis, konflik dan akhir.')
 add('pilihan','003','Catat ide terpilih dan alasan yang diketahui.')
 add('alur_global','004','Rangkai pembuka, masalah, perubahan dan akhir.')
 add('visual','005','Tentukan gaya, warna, format dan kesinambungan.')
 add('tokoh','006','Tentukan daftar tokoh dan hubungan.')
 add('latar','006','Kunci lokasi, properti dan arah cahaya.')
 add('audio','005','Tetapkan penutur, aksen dan dinamika suara.')
 add('naskah_vo','009','Susun teks utuh sesuai urutan adegan.')
 add('elevenlabs','010','Tambahkan tag ekspresi untuk ElevenLabs.')
 add('gemini','010','Pisahkan gaya dan tag vokal Gemini.')
 add('rekaman','010','Periksa audio nyata, ukur durasi dan batas kalimat.')
 add('storyboard','007 008 010','Petakan dialog ke nomor adegan dan waktu.')
 add('master_video','014','Rumuskan aturan gambar, gerak dan larangan visual.')
 add('referensi_tokoh','007','Buat dan cek lembar referensi setiap tokoh.')
 add('referensi_latar','008','Buat dan cek referensi lokasi.')
 checks=[];motions=[]
 for j in range(1,n+1):
  a=f'adegan_{j:02}'
  b=add(a,'014','Tentukan waktu, emosi dan kalimat VO.')
  c=add(a+'_visual',b,'Tentukan pose, lokasi dan komposisi bingkai.')
  e=add(a+'_gerak',c+' 015','Tulis prompt gerak dan sambungan gambar.');motions.append(e)
  f=add(a+'_klip',e+' 016 017','Hasilkan video, catat berkas dan durasi aktual.')
  checks.append(add(a+'_uji',f+' 013','Periksa sinkronisasi VO, identitas dan transisi.'))
 g=add('pascaproduksi',' '.join(checks),'Rakit klip sesuai rekaman.')
 h=add('musik_efek',g,'Atur musik dan efek agar dialog jelas.')
 k=add('subtitel',g,'Susun SRT sesuai audio dan cek ejaan.')
 r=add('render',h+' '+k,'Ekspor video dan periksa gambar serta audio.')
 add('uji_final',r,'Tinjau video utuh, hak aset dan fakta sebelum rilis.')
 a=add('dokumentasi',' '.join(motions),'Kumpulkan panduan dan storyboard.')
 add('html',a,'Cek tombol salin dan gambar pada HTML.')
 add('pdf',a,'Cek jumlah halaman dan keterbacaan PDF.')
 data=dict(title=title,stamp=stamp,timezone='WIB',nodes=nodes)
 for i,t in nodes.items():
  (d/t['file']).write_text(f"""---
id: "{i}"
depends_on: {json.dumps(t['deps'])}
status: pending
---
# {title} · {t['name'].replace('_',' ')}

{t['job']}

## Catatan

## Hasil

""",encoding='utf8')
else:
 data=json.loads(m.read_text(encoding='utf8'));nodes=data['nodes']
def read(t):return (d/t['file']).read_text(encoding='utf8')
def refresh():
 for i,t in nodes.items():
  s=read(t);ready=all(nodes[j]['status']=='done' for j in t['deps'])
  done='\nstatus: done\n' in s and s.partition('## Hasil')[2].strip()
  t['status']=('done' if done else 'ready') if ready else 'waiting'
  (d/t['file']).write_text(re.sub('(?m)^status: .*','status: '+t['status'],s,count=1),encoding='utf8')
refresh()
if cmd=='done':
 i=args[0].zfill(3);t=nodes[i];body=Path(args[1]).read_text(encoding='utf8').strip()
 if not body or t['status']!='ready':sys.exit('Isi kosong atau tugas tidak siap')
 (d/t['file']).write_text(read(t).replace('status: ready','status: done',1)+body+'\n',encoding='utf8');refresh()
m.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
idx=['# '+data['title'],'WIB · done = selesai · ready = siap dikerjakan · waiting = menunggu masukan. Buka nomor dependensi melalui indeks.','| ID | Tahap | Status | Masukan |','|---|---|---|---|']
for i,t in nodes.items():idx.append(f"| {i} | [{t['name']}]({t['file']}) | {t['status']} | {', '.join(t['deps'])} |")
(d/('000_indeks_'+data['stamp']+'.md')).write_text('\n'.join(idx[:2]+['']+idx[2:]),encoding='utf8')
print([i for i,t in nodes.items() if t['status']=='ready'])
