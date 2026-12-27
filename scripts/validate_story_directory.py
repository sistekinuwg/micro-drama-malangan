#!/usr/bin/env python3
"""Validate the story-first registry and local navigation, without modifying assets."""
from pathlib import Path
import json
import re

P=Path(__file__).resolve().parents[1]
def validate():
    d=json.loads((P/'db/story_directory.json').read_text(encoding='utf-8'))
    serials=d['serials']
    expected={'RUPA':6,'KLONO':10,'SEK':6,'BAP':6,'PER':6}
    assert {s['id']:len(s['episodes']) for s in serials}==expected
    assert len(serials)==5
    ids=set()
    indexes=[P/'serials/README.md']
    counted={'screenplay':0,'dialog':0}
    def exists(path):
        t=P/path
        assert t.resolve().is_relative_to(P.resolve()) and t.exists(),path
        return t
    def check_resources(resources):
        for r in resources:
            exists(r['path'])
            assert r['label'] and r['status']
    for s in serials:
        code=s['id']
        bible=exists(s['bible'])
        assert s['index']==f'serials/{code}/README.md'
        indexes.append(exists(s['index']))
        check_resources(s['story_resources'])
        table=dict((m[1],m[2].strip()) for m in re.finditer(r'^\|\s*(\d{2})\s*\|\s*([^|]+)\|',bible.read_text(encoding='utf-8'),re.M))
        assert len(table)==expected[code]
        for i,e in enumerate(s['episodes'],1):
            no=f'{i:02d}'; eid=f'{code}-EP{no}'
            assert e['id']==eid and eid not in ids
            ids.add(eid)
            assert e['index']==f'serials/{code}/episodes/EP{no}/README.md'
            indexes.append(exists(e['index']))
            assert e.get('baseline_title',e['title'])==table[no]
            for kind,resources in e['resources'].items():
                check_resources(resources)
                if kind in counted:counted[kind]+=1
            if code=='KLONO' and no=='02':
                assert e['title']=='Topeng yang Tak Bisa Dilepas' and 'ditunda' in e['status']
            if code=='KLONO' and no=='01':
                assert 'V05' in e['status'] and 'belum' in e['status']
                assert any('Cliffhanger_Rejection_V05' in r['path'] for r in e['resources']['screenplay'])
    assert len(ids)==34 and counted=={'screenplay':11,'dialog':11}
    for f in indexes:
        assert f.is_file(),f
        for target in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
            assert (f.parent/target).exists(),(f,target)
    print(f'PASS: 5 serials, 34 episodes, {len(indexes)} navigation indexes, 11 screenplay/dialog pairs; all route targets exist.')
if __name__=='__main__':
    validate()
