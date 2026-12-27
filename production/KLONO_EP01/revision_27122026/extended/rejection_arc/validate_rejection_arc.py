#!/usr/bin/env python3
"""Integrity checks for V03–V05 draft assets and V02 baseline."""
import hashlib, json, math
from pathlib import Path
d=Path(__file__).resolve().parent
ext=d.parent
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda name: json.loads((d/name).read_text())
v02=ext/'KLONO_EP01_DirectorLock_ShotManifest_v02.json'
m=json.loads(v02.read_text())
v03=load('KLONO_EP01_PortalFormation_Patch_v03.json')
v04=load('KLONO_EP01_ForcedMaskBinding_Patch_v04.json')
v05=load('KLONO_EP01_Cliffhanger_ShotPlan_v05.json')
assets={}
for p in (v03,v04,v05):
 assert p['base_commit']=='5cd1c5f32109c82d1bc783293e6d1373796f63ad'
 assert p['base_master_duration_seconds' if p is v05 else 'master_duration_seconds']==m['format_duration_seconds']
 if p is not v05: assert p['base_manifest_sha256']==sha(v02)
 for a in p['assets']:
  path=d/a['filename']
  assert path.is_file() and sha(path)==a['sha256'],path
  assert path.stat().st_size<16*1024*1024
  assert path.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n'
  assets[path.name]=a['sha256']
assert len(assets)==9 and set(assets)=={p.name for p in d.glob('*.png')}
assert len(v03['shot_replacements'])==7 and len(v04['shot_replacements'])==8
shots=v05['shots']
assert len(shots)==18 and shots[0]['relative_start_seconds']==0 and shots[-1]['relative_end_seconds']==63
assert all(math.isclose(s['duration_seconds'],3.5) for s in shots)
assert all(a['relative_end_seconds']==b['relative_start_seconds'] for a,b in zip(shots,shots[1:]))
assert all(a['asset'] in assets for s in shots for a in s['key_poses'])
assert m['shot_count']==144 and math.isclose(m['format_duration_seconds'],516.04898)
print('PASS: 9 unique source PNG hashes, V03 7 / V04 8 slots, V05 18 contiguous proposal shots / 63s; V02 144 slots retained.')
