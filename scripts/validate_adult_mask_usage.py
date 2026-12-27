#!/usr/bin/env python3
import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def validate():
    d=json.loads((P/'db/adult_mask_usage.json').read_text())
    assert (P/d['source']).is_file() and d['canon_id']=='CAN-011'
    assert d['scope']=='adult_host_with_template' and d['normal_mode']=='human_face'
    assert d['required_mode']=='mask' and d['trigger_logic']=='OR'
    t=d['triggers']
    assert t['travel_duration_hours']=={'operator':'>','threshold':8}
    assert t['wandering_or_long_journey'] and t['enter_new_area_or_other_city_or_territory'] and t['creator_defined_occasion_or_important_moment']
    def required(hours=0,wander=False,territory=False,event=False):
        return hours>8 or wander or territory or event
    assert not required(8) and required(8.01) and required(1,territory=True) and required(1,wander=True) and required(event=True)
    assert d['unknown_mode']=='hold' and 'forced adolescent binding' in d['does_not_modify']
    c=json.loads((P/'db/canon_registry.json').read_text());assert any(x['id']=='CAN-011' and x['source']==d['source'] for x in c['rules'])
    s=d['lightest_sanction'];assert s['canon_id']=='CAN-012' and (P/s['source']).is_file()
    assert s['type']=='tattoo_like_facial_mark' and s['motif']=='host_own_mask_template' and s['progression']=='more_violations_more_complete_facial_markings'
    assert all(s[x] is None for x in ('amount_or_stage','permanence','removal','higher_sanctions'))
    assert any(x['id']=='CAN-012' and x['source']==s['source'] for x in c['rules'])
    print('PASS: adult mask rules and lightest tattoo-like sanction; open details remain TBD.')
if __name__=='__main__':validate()
