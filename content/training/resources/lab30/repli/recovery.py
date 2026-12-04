#!/usr/bin/env python3
"""Synthetic recovery timeline. No service interruption performed."""
from datetime import datetime
import json
from pathlib import Path

def exercise():
 incident=datetime.fromisoformat('2026-12-03T09:00:00+01:00')
 restored=datetime.fromisoformat('2026-12-03T09:18:00+01:00')
 backup=datetime.fromisoformat('2026-12-03T08:55:00+01:00')
 duration=(restored-incident).total_seconds()/60;loss=(incident-backup).total_seconds()/60
 result={'notice':'Horaires fictifs ; aucun incident de production déclenché.','rto_objective_minutes':30,'rpo_objective_minutes':0,'simulated_recovery_minutes':duration,'simulated_potential_loss_minutes':loss,'rto_met_in_scenario':duration<=30,'rpo_met_in_scenario':loss<=0,'complete_acceptance':False,'quality_gate':{'required':9,'total':10,'candidate_B_accepted':8,'admitted_for_full_scope':False},'external_calls':0}
 assert result['rto_met_in_scenario'] and not result['rpo_met_in_scenario']
 return result
if __name__=='__main__':
 out=exercise();Path(__file__).with_name('resultats.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
