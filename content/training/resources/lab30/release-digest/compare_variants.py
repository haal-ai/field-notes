"""Prepared variants, not agent outputs. Compare observable records with explicit expected values."""
import json
from release_digest import select_releases,wrong_filter_first
from test_release_digest import row

def first(records):
    select_releases(records) # validation retained so the mutation isolates occurrence handling
    found={}
    for r in records:found.setdefault(r['id'],r)
    return [found[k] for k in sorted(found) if found[k]['state']=='published']
def filter_first(records):
    select_releases(records)
    return wrong_filter_first(records)
def descending(records):return list(reversed(select_releases(records)))
CASES=[('published',[row()],[row()]),('draft',[row(state='draft')],[]),('replace',[row(),row(version='1.1',source='doc-A-v2')],[row(version='1.1',source='doc-A-v2')]),('withdraw',[row(),row(state='draft')],[]),('publish_after_draft',[row(state='draft'),row()],[row()]),('sort',[row('R3'),row('R1')],[row('R1'),row('R3')])]
results={}
for name,fn in [('correct',select_releases),('keep_first',first),('filter_first',filter_first),('descending',descending)]:
    outcomes=[dict(case=id,expected=expected,observed=fn(records),passed=fn(records)==expected) for id,records,expected in CASES]
    results[name]=dict(weak_pass=sum(x['passed'] for x in outcomes[:2]),weak_total=2,strong_pass=sum(x['passed'] for x in outcomes),strong_total=6,cases=outcomes)
assert [results[n]['strong_pass'] for n in results]==[6,3,5,5]
if __name__=='__main__':print(json.dumps(results,ensure_ascii=False,indent=2))
