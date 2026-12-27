#!/usr/bin/env python3
import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def validate():
    r=json.loads((P/'db/character_visual_revisions.json').read_text())
    assert (P/r['source']).is_file() and (P/r['sheet_index']).is_file()
    assert len(r['assets'])==6
    for x in r['assets']:
        f=P/x['path']
        assert f.is_file() and f.stat().st_size==x['bytes'] and hashlib.sha256(f.read_bytes()).hexdigest()==x['sha256'],x['path']
    c=json.loads((P/'db/canon_registry.json').read_text())
    assert {x['id'] for x in c['rules']} >= {'CAN-007','CAN-008','CAN-009','CAN-010'}
    assert c['system_epithets']['aliases']==['Sing Kuwoso','Maha Kuasa']
    print('PASS: creator System canon, aliases, 6 new unchanged PNG assets.')
if __name__=='__main__':
    validate()
