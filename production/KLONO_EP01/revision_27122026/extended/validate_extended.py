'''Verify extended checkpoint integrity without external libraries.'''
from pathlib import Path
import json, hashlib, itertools

p = Path(__file__).resolve().parent
c = json.loads((p / '048_KLONO_EP01_ExtendedCheckpoint_27122026.json').read_text())
v = json.loads((p / c['current_shot_manifest']).read_text())
o = json.loads((p / 'KLONO_EP01_AudioSync_ShotManifest.json').read_text())
s = v['shots']
for f in c['files']:
    path = p / f['path']
    assert path.is_file() and path.stat().st_size == f['size_bytes'], f['path']
    assert hashlib.sha256(path.read_bytes()).hexdigest() == f['sha256'], f['path']
assert len(s) == 144 == len(o['shots'])
assert len({x['panel_id'] for x in s}) == 72
assert len({x['render_group'] for x in s}) == 83
assert sum(x['group_segment'] > 1 for x in s) == 61
assert all((x['start_seconds'], x['end_seconds']) == (y['start_seconds'], y['end_seconds']) for x, y in zip(s, o['shots']))
assert all((p / x['reference_asset']).is_file() for x in s)
assert all(x['frame_out_exclusive_25fps'] == y['frame_in_25fps'] for x,y in zip(s,s[1:]))
assert s[-1]['end_seconds'] == round(c['audio_seconds'], 3)
assert hashlib.sha256((p / c['audio_master']).read_bytes()).hexdigest() == c['audio_sha256']
assert next(x['shot_id'] for x in s if x['panel_id'] == 'F06') == 'SYNC-111'
assert next(x['shot_id'] for x in s if x['panel_id'] == 'D12') == 'SYNC-070'
print('PASS: 144 slots, 72 panels, 83 groups, 61 continuations, unchanged timeline and audio SHA-256; review gates remain pending.')
