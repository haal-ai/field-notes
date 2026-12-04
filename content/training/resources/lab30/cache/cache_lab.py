#!/usr/bin/env python3
"""Illustrative equations and exact-key simulation, not engine measurements."""
import json
from pathlib import Path
BYTES=2*1024**3

def estimate(bandwidth_gbs=5,hit=.6,reuses=10,recompute=1.2,lookup=.01,latency=.07):
 transfer=BYTES/(bandwidth_gbs*10**9);restore=transfer+latency;write=transfer/reuses
 total=lookup+hit*restore+(1-hit)*recompute+write
 return {'bytes':BYTES,'bandwidth_bytes_s':bandwidth_gbs*10**9,'hit_ratio':hit,'reuses':reuses,'recompute_s':recompute,'lookup_s':lookup,'fixed_restore_s':latency,'transfer_s':transfer,'restore_s':restore,'amortized_write_s':write,'expected_s':total,'gain_s':recompute-total,'break_even_hit':(lookup+write)/(recompute-restore) if restore<recompute else None}

def exercise():
 fast=estimate();slow=estimate(1)
 assert abs(fast['expected_s']-.83264771072)<1e-10
 assert fast['gain_s']>0 and slow['gain_s']<0
 base=('model-r1','tokenizer-r1','adapter-none','tenant-alpha',(11,22,33))
 cache={base:'état-KV-fictif'}
 requests=[('exact',base,True),('other_model',('model-r2',*base[1:]),False),('other_tenant',(*base[:3],'tenant-beta',base[4]),False),('different_tokens',(*base[:4],(11,22,34)),False)]
 keys=[{'case':name,'hit':k in cache,'expected':expected} for name,k,expected in requests]
 assert all(x['hit']==x['expected'] for x in keys)
 result={'notice':'Hypothèses inventées et simulation de clés exactes ; aucun moteur, GPU ou stockage distant mesuré.','fast':fast,'slow':slow,'cache_keys':keys,'shared_bandwidth_example':{'total_gbs':5,'simultaneous_equal_transfers':4,'ideal_per_transfer_gbs':1.25,'transfer_s_each':BYTES/1.25e9},'external_calls':0}
 return result
if __name__=='__main__':
 out=exercise();Path(__file__).with_name('resultats.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
