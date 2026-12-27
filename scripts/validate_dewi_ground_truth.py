#!/usr/bin/env python3
import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def validate():
    j=json.loads((P/'db/dewi_kili_suci_ground_truth.json').read_text())
    assert j['mask_id']=='MASK-019' and j['host_assignment']=='creator_approved' and j['host_id']=='CHAR-007' and (P/j['assignment_source']).is_file()
    assert (P/j['source']).is_file()
    m=next(x for x in json.loads((P/'db/masks.json').read_text()) if x['id']=='MASK-019')
    assert m['name']=='Dewi Kili Suci' and m['fictional_host_ids']==['CHAR-007']
    for x in j['assets']:
        f=P/x['path']
        assert f.stat().st_size==x['bytes'] and hashlib.sha256(f.read_bytes()).hexdigest()==x['sha256']
    print('PASS: MASK-019 ground truth, original/illustration hashes, creator-approved host assignment.')
if __name__=='__main__':
    validate()
