#!/usr/bin/env python3
"""Run the supplied 30x fixtures. No models, bots, schedules or paid resources."""
import json,subprocess,sys,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def run():
 steps=[('release-digest',['-m','unittest','-v','test_release_digest.py'],'tests-resultat.txt'),('release-digest',['compare_variants.py'],'variantes-execution.txt'),('evidence',['check_evidence.py'],'execution.txt'),('bot',['replay_bot.py'],'execution.txt'),('release-app',['-m','unittest','-v','check_app.py'],'tests-resultat.txt'),('service',['pilot.py'],'execution.txt'),('cache',['cache_lab.py'],'execution.txt'),('repli',['recovery.py'],'execution.txt')]
 checks=[]
 for folder,args,log in steps:
  r=subprocess.run([sys.executable,*args],cwd=ROOT/folder,text=True,capture_output=True)
  text=r.stdout+r.stderr;(ROOT/folder/log).write_text(text)
  if r.returncode:raise RuntimeError(folder+' : '+text)
  checks.append({'folder':folder,'arguments':args,'exit_code':r.returncode,'log':folder+'/'+log,'optional_adapter_test_skipped':'skipped=' in text})
 result={'date':'2026-12-03','scope':'Calculs, contrats et simulations déterministes ; pas de benchmark de modèle ou GPU. Serveur HTTP de test local éphémère. Aucun bot ni schedule créé.','checks':checks,'fixture_results':{k:json.loads((ROOT/path).read_text()) for k,path in [('variants','release-digest/variantes-resultats.json'),('evidence','evidence/resultats.json'),('bot','bot/resultats.json'),('service','service/resultats.json'),('cache','cache/resultats.json'),('recovery','repli/resultats.json')]},'external_model_calls':0,'rented_resources':0,'ready':True}
 (ROOT/'resultats.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));return result
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
