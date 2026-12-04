"""Toy numeric vectors and exact fixture facts; no embedding model, reranker or language model called."""
import json,math
from pathlib import Path
D=Path(__file__).resolve().parent
rows=json.loads((D/'documents.json').read_text());q=[1,0]
def similarity(v):return sum(a*b for a,b in zip(q,v))/(math.sqrt(sum(a*a for a in q))*math.sqrt(sum(x*x for x in v)))
def rank(items):return sorted([dict(id=r['id'],score=similarity(r['vector'])) for r in items],key=lambda r:(-r['score'],r['id']))
allowed=[r for r in rows if r['allowed'] and r['project']=='alpha']
current=[r for r in allowed if r['status']=='current']
top2=rank(allowed)[:2];filtered=rank(current)[:2];gold={'guide-A-v2','policy-P-v1'}
assert [r['id'] for r in top2]==['guide-A-v1','guide-A-v2']
assert {r['id'] for r in filtered}==gold

def verify_fixture_citation(answer,source):
    doc=next(r for r in rows if r['id']==source)
    if not(doc['allowed'] and doc['project']=='alpha' and doc['status']=='current'):return False
    return answer=='7 jours' and source=='guide-A-v2' # exact known fixture rule, not semantic entailment
results=dict(kind='vecteurs inventés ; cosinus et contrôles de fixtures exécutés',query_vector=q,raw_ranking=rank(rows),authorized_ranking=rank(allowed),top2_without_version_filter=top2,recall_gold_in_top2=len({r['id'] for r in top2}&gold)/len(gold),top2_with_current_filter=filtered,recall_filtered=1.0,correct_value_wrong_source=verify_fixture_citation('7 jours','guide-A-v1'),correct_value_current_source=verify_fixture_citation('7 jours','guide-A-v2'),restricted_returned=any(r['id']=='restricted-D-v1' for r in filtered),warning='Le cosinus ne vérifie ni la vérité ni la fraîcheur ; le validateur de citation est limité aux faits exacts de cette fixture.')
assert results['recall_gold_in_top2']==.5 and not results['correct_value_wrong_source'] and results['correct_value_current_source'] and not results['restricted_returned']
if __name__=='__main__':print(json.dumps(results,ensure_ascii=False,indent=2))
