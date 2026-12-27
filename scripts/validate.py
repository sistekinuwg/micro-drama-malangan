#!/usr/bin/env python3
import json,hashlib,collections
from pathlib import Path
p=Path(__file__).resolve().parents[1]
d=json.loads((p/'db/masks.json').read_text())
assert [x['number'] for x in d]==list(range(1,77))
assert collections.Counter(x['category'] for x in d)=={'Protagonis':25,'Antagonis':20,'Baik':8,'Jahat':6,'Binatang':7,'Buto':10}
assert {x['number']:x['transition_to'] for x in d if x['transition_to']}=={21:'MASK-069',22:'MASK-033',43:'MASK-070'}
assert d[8]['traits'] is None and d[42]['alias']==['Patih Gurawangsa']
for a in json.loads((p/'db/source_manifest.json').read_text()):
 f=p/a['path']; assert f.is_file() and f.stat().st_size==a['bytes'] and hashlib.sha256(f.read_bytes()).hexdigest()==a['sha256'],a['path']
m=json.loads((p/'production/KLONO_EP01/manifest.json').read_text())
assert all((p/'production/KLONO_EP01'/v['file']).is_file() for v in m['nodes'].values())
assert all(not v['name'].endswith('_klip') or v['status']!='done' for v in m['nodes'].values()), 'No actual clips yet'
assert len(list((p/'serials/KLONO').glob('*Screenplay*')))==10
assert not list(p.rglob('*.mp4'))
print('PASS: 76 masks, 6 categories, 3 routes, 10 Klono scripts, all source hashes, production manifest and no MP4.')

from validate_story_directory import validate as validate_story_directory
validate_story_directory()

from validate_visual_revisions import validate as validate_visual_revisions
validate_visual_revisions()

from validate_dewi_ground_truth import validate as validate_dewi_ground_truth
validate_dewi_ground_truth()

from validate_adult_mask_usage import validate as validate_adult_mask_usage
validate_adult_mask_usage()
