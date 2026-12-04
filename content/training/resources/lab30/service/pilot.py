#!/usr/bin/env python3
"""Deterministic contracts, no model, credentials, rented GPU or benchmark."""
import json,copy
from pathlib import Path
CASES=[{'id':i,'project':'alpha','prompt':'Cas fictif '+str(i),'expected':'attendu-'+str(i)} for i in range(1,11)]
class Refused(ValueError):pass
class Service:
 def __init__(self,ready=True):
  self.ready=ready;self.used={};self.events=[]
 def run(self,body,key,primary='A',fallback=None,fail_primary=False):
  policies={'demo-alpha':{'project':'alpha','providers':{'A','B'},'limit':20},'demo-private':{'project':'private','providers':{'A'},'limit':2}}
  policy=policies.get(key)
  if not policy:raise Refused('unknown_key')
  if not isinstance(body,dict) or body.get('project')!=policy['project']:raise Refused('project_refused')
  if primary not in policy['providers'] or (fallback is not None and fallback not in policy['providers']):raise Refused('provider_refused')
  if self.used.get(key,0)>=policy['limit']:raise Refused('budget_refused')
  if not self.ready:raise Refused('not_ready')
  self.used[key]=self.used.get(key,0)+1
  provider=primary
  if fail_primary:
   if fallback is None:raise Refused('provider_unavailable')
   provider=fallback
  case=int(body.get('id',0));answer='attendu-'+str(case)
  if provider=='B' and case in (3,8):answer='incomplet-'+str(case)
  self.events.append({'id':case,'provider':provider,'project':body['project']})
  return {'status':'completed','provider':provider,'result':answer,'model_revision':'fixture-'+provider+'-r1'}

def exercise():
 results={'notice':'Simulation déterministe de contrat ; aucun modèle ni test de charge GPU.'}
 for provider in ['A','B']:
  s=Service();out=[s.run(copy.deepcopy(c),'demo-alpha',provider) for c in CASES]
  passed=[r['result']==c['expected'] for r,c in zip(out,CASES)]
  results[provider]={'http_success_equivalent':10,'accepted':sum(passed),'total':10,'cases':[{'id':c['id'],'expected':c['expected'],'observed':r['result'],'accepted':ok} for c,r,ok in zip(CASES,out,passed)]}
 s=Service();private={'id':1,'project':'private'}
 checks={}
 for name,fn in [('unknown_key',lambda:s.run(private,'absent')),('wrong_project',lambda:s.run(private,'demo-alpha')),('unapproved_fallback',lambda:s.run(private,'demo-private',fallback='B'))]:
  try:fn();checks[name]=False
  except Refused:checks[name]=True
 checks['refusals_before_execution']=len(s.events)==0
 r=s.run(CASES[0],'demo-alpha',fallback='B',fail_primary=True)
 checks['approved_fallback_B']=r['provider']=='B'
 privateService=Service();privateService.run(private,'demo-private');privateService.run(private,'demo-private')
 try:privateService.run(private,'demo-private');checks['budget_limit']=False
 except Refused:checks['budget_limit']=True
 stopped=Service(False)
 try:stopped.run(CASES[0],'demo-alpha');checks['not_ready_refused']=False
 except Refused:checks['not_ready_refused']=True
 assert all(checks.values());assert results['A']['accepted']==10 and results['B']['accepted']==8
 results['checks']=checks;results['external_calls']=0
 results['decision']={'required':9,'A':'admis sur les cas fictifs','B':'non admis sur le périmètre complet ; corriger ou réduire explicitement le périmètre'}
 return results
if __name__=='__main__':
 out=exercise();Path(__file__).with_name('resultats.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
