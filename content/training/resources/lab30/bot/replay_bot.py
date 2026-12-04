"""Deterministic teaching replay. No Kiro bot, worker session, schedule or external notification is created."""
import json,tempfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

def replay(events):
 state='idle';attempt=0;log=[];drafts=[];seen=set();paused=False
 for event in events:
  kind=event['event'];key=event.get('key','report:2026-12-03')
  if kind=='pause':paused=True;log.append(dict(event=kind,state=state));continue
  if kind=='wake':
   if paused:decision='paused'
   elif key in seen:decision='already_drafted'
   elif state=='running':decision='coalesced'
   else:attempt+=1;state='running';decision='start_attempt'
   log.append(dict(event=kind,key=key,decision=decision,attempt=attempt,state=state));continue
  if kind=='failed' and event['attempt']==attempt and state=='running':state='failed'
  elif kind=='stop':state='interrupted'
  elif kind=='complete':
   if event['attempt']!=attempt or state!='running':log.append(dict(event=kind,decision='late_or_stale_result_held',attempt=event['attempt'],state=state));continue
   state='draft_ready';seen.add(key);drafts.append(dict(key=key,status='draft',input_version='fixture-v1',attempt=attempt))
  log.append(dict(event=kind,attempt=attempt,state=state))
 return dict(state=state,attempts=attempt,drafts=drafts,external_messages_sent=0,log=log)
normal=replay([dict(event='wake'),dict(event='wake'),dict(event='complete',attempt=1),dict(event='wake')]);assert len(normal['drafts'])==1 and normal['attempts']==1
retry=replay([dict(event='wake'),dict(event='failed',attempt=1),dict(event='wake'),dict(event='complete',attempt=1),dict(event='complete',attempt=2)]);assert retry['attempts']==2 and retry['drafts'][0]['attempt']==2
stopped=replay([dict(event='wake'),dict(event='pause'),dict(event='stop'),dict(event='complete',attempt=1),dict(event='wake')]);assert not stopped['drafts'] and stopped['state']=='interrupted'
paris=ZoneInfo('Europe/Paris');instants=[datetime.fromisoformat('2026-10-25T00:30:00+00:00'),datetime.fromisoformat('2026-10-25T01:30:00+00:00')];local=[x.astimezone(paris).isoformat() for x in instants];assert all('T02:30:00' in x for x in local) and local[0]!=local[1]
with tempfile.TemporaryDirectory() as d:
 f=Path(d)/'state.json';f.write_text(json.dumps(normal));assert json.loads(f.read_text())==normal
results=dict(kind='rejeu local déterministe ; aucun agent ou schedule activé',normal=normal,retry=retry,stopped=stopped,autumn_clock=dict(UTC=[x.isoformat() for x in instants],Europe_Paris=local,note='Deux instants distincts ont la même heure affichée ; offsets différents.'),temporary_state_roundtrip=True)
if __name__=='__main__':print(json.dumps(results,ensure_ascii=False,indent=2))
