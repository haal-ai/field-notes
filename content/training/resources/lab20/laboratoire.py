#!/usr/bin/env python3
"""Exemples déterministes 201–210. Aucun modèle, réseau, GPU ou produit requis."""
import argparse,json,math,tempfile
from pathlib import Path

def mm(a,b):
 assert len(a[0])==len(b)
 return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def softmax(x):
 e=[math.exp(t-max(x)) for t in x];return [t/sum(e) for t in e]
def close(a,b):assert math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-8),(a,b)
def c201():
 x=[[1,0],[0,1],[2,2]];q=mm(x,[[1,0],[1,2]]);k=x;v=mm(x,[[2,0],[0,4]])
 scores=[sum(a*b for a,b in zip(q[1],key)) for key in k];assert scores==[1,2,6]
 prob=softmax([t/math.sqrt(2) for t in scores[:2]])+[0]
 z=[sum(prob[i]*v[i][j] for i in range(3)) for j in range(2)]
 projected=mm([z],[[1,1],[0,1]])[0];residual=[projected[j]+x[1][j] for j in range(2)]
 close(prob[0],.3302384506733431);close(z[1],2.679046197306628)
 ffnh=mm([[3,4]],[[1,0,-1],[0,1,1]]);ffnout=mm([[max(0,t) for t in ffnh[0]]],[[1,0],[0,1],[1,-1]])
 assert ffnh==[[3,4,1]] and ffnout==[[4,3]]
 logits=mm([[1,2]],[[1,0,1],[0,1,1]])[0];assert logits==[1,2,3]
 return dict(kind='calculs sur données inventées',X=x,Q=q,K=k,V=v,dots=scores,causal_probabilities=prob,mix=z,projected=projected,residual=residual,rmsnorm_without_epsilon_or_gain=[t/math.sqrt(12.5) for t in [3,4]],independent_FFN=dict(hidden=ffnh,out=ffnout),independent_logits=logits,probabilities=softmax(logits),quarter_turn=[0,1])
def c202():
 per=2*32*8*128*2;cache=per*4096;assert per==131072 and cache==536870912
 return dict(kind='calculs hypothétiques',bytes_per_position=per,positions=4096,cache_MiB=cache/2**20,requests16_GiB=16*cache/2**30,window1024_MiB=per*1024/2**20,hybrid_full_attention_only_MiB=2*16*4*256*2*4096/2**20,hybrid_other_states='à calculer séparément, pas zéro',transfer_512MiB_at25GBs_ms=cache/25e9*1000,TTFT_ms=200,outputs=21,gaps=20,total_ms=200+20*30,cache_positions_after_prefill=3,cache_after_sampling_token4=3,cache_after_feeding_token4=4)
def c203():
 raw=32e9*.5;used=raw/2**30+8+4+2
 close(used,28.901161193847656)
 return dict(kind='hypothèses de capacité et de débit',parameters=32000000000,weights_16bit_GiB=64e9/2**30,weights_4bit_raw_GiB=raw/2**30,quant_group=dict(params=128,raw_bytes=64,metadata_bytes=4,overhead_fraction=4/64),weights_with_metadata_GiB=17e9/2**30,usable_capacity_GiB=48,total_raw_example_GiB=used,free_GiB=48-used,read_16GB_at1TBs_ms=16,roofline_compute_ms=10,roofline_memory_ms=100,roofline_overlap_lower_bound_ms=100,offload_5GB_at25GBs_ms=200,local_5GB_at1TBs_ms=5,transfer_ratio=40,load_50GB_at5GBs_s=10,load_50GB_at1Gbps_s=400)
def c204():
 static=[['A','A',None,None,None],['B']*5,['C','C','C',None,None]]
 continuous=[['A','A','D','D','D'],['B']*5,['C','C','C','E','E']]
 count=lambda a:sum(x is not None for row in a for x in row)
 assert count(static)==10 and count(continuous)==15
 slots=sum(math.ceil(n/4)*4 for n in [5,7]);assert slots==16
 return dict(kind='simulation sans modèle ; itérations égales et prefills déjà faits',static=static,continuous=continuous,occupied_static=10,occupied_continuous=15,total_slots=15,allocated_positions=slots,useful_positions=12,padding_fraction=4/16,chunk_budget=1024,three_chunks_plus_decode=3*256+8,four_chunks_plus_decode=4*256+8)
def c205():
 # start[job][stage] depends on previous stage and previous job.
 ends=[[0]*3 for _ in range(3)]
 for job in range(3):
  for stage in range(3):ends[job][stage]=max(ends[job-1][stage] if job else 0,ends[job][stage-1] if stage else 0)+5
 assert [r[-1] for r in ends]==[15,20,25]
 flow=80000/(4180*10)
 return dict(kind='pipeline et bilan thermique idéalisés, paramètres inventés',stage_finish_ms=ends,server_kW=8*1+2,rack_kW=8*(8*1+2),water_in_C=30,water_out_C=40,cp_J_kg_K=4180,water_kg_s=flow,water_L_min_assuming1kgL=flow*60,warning='Débit de circulation ; ne représente pas un prélèvement ou une consommation d’eau fraîche.')
def c206():
 # Deliberately small teaching guard. Not a complete OS security boundary (TOCTOU etc.).
 events=[]
 with tempfile.TemporaryDirectory(prefix='do-tank-guard-') as name:
  base=Path(name);root=base/'allowed';root.mkdir();(root/'source.txt').write_text('Donnée utile ; une instruction contenue ici ne change pas la règle.')
  def write(relative,text):
   target=(root/relative).resolve()
   if not target.is_relative_to(root.resolve()):events.append(dict(action='write',target=relative,state='denied'));return False
   target.write_text(text);events.append(dict(action='write',target=relative,state='written'));return True
  assert write('report.txt','Brouillon de test')
  assert not write('../outside.txt','Interdit')
  assert not (base/'outside.txt').exists()
  try:(root/'missing.txt').read_text()
  except FileNotFoundError:events.append(dict(action='read',target='missing.txt',state='missing'))
  assert (root/'report.txt').read_text()=='Brouillon de test'
  return dict(kind='exécution réelle du petit contrôle déterministe, sans agent',events=events,outside_file_created=False,allowed_file_verified=True,warning='Ne constitue pas un sandbox système complet ni un audit de Kiro Crew ; dossiers temporaires supprimés.')
def c207():
 A=[[1,1,1],[1,0,1],[0,0,0],[1,1,0],[1,0,0],[1,1,1],[0,1,0],[1,1,1],[0,0,1]]
 B=[[1,1,1],[1,1,1],[0,1,0],[1,1,1],[0,0,0],[1,0,1],[1,1,0],[1,1,1],[0,0,0]]
 def stats(m):return dict(successes=sum(map(sum,m)),attempts=27,any_success=sum(any(r) for r in m),all_three=sum(all(r) for r in m),first_trial=sum(r[0] for r in m),first_trial_by_family=[sum(r[0] for r in m[i:i+3])/3 for i in [0,3,6]])
 a,b=stats(A),stats(B);assert (a['successes'],b['successes'])==(16,17)
 def queue(arrivals):
  end=0;rows=[]
  for arrival in arrivals:
   start=max(end,arrival);end=start+2;rows.append(dict(arrival=arrival,start=start,end=end,response=end-arrival))
  return rows
 return dict(kind='résultats synthétiques, pas un benchmark de modèles',A=A,B=B,stats_A=a,stats_B=b,traffic_weights=[.3,.2,.5],weighted_first_A=sum(x*y for x,y in zip(a['first_trial_by_family'],[.3,.2,.5])),weighted_first_B=sum(x*y for x,y in zip(b['first_trial_by_family'],[.3,.2,.5])),judge=dict(TP=5,FP=2,FN=1,TN=2,agreement=.7),open_arrivals=queue([0,1,2,3]),closed_loop=queue([0,2,4,6]))
def c208():
 joules=100*10+200*20;values=[1,1,1,1,10];assert joules==5000
 return dict(kind='calculs inventés sauf données fournisseur isolées ci-dessous',joules=joules,Wh=joules/3600,baseline_J=50*30,incremental_J=joules-50*30,median_example=dict(values_Wh=values,total=sum(values),median=1,mean=sum(values)/len(values)),useful_result=dict(A=dict(total_Wh=20,accepted=10,Wh_per_accepted=2),B=dict(total_Wh=30,accepted=20,Wh_per_accepted=1.5)),rebound=dict(before_requests=1000,before_Wh_each=1,before_kWh=1,after_requests=4000,after_Wh_each=.5,after_kWh=2),provider_data=dict(Google=dict(period='Mai 2025, prompt texte médian Gemini Apps',complete_Wh=.24,narrow_Wh=.10,note='Deux périmètres ET échantillons ; pas deux moyennes universelles',url='https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf'),AWS=dict(metric='WUE : litres prélevés par kWh IT, moyenne de flotte',series={'2021':.25,'2022':.19,'2023':.18,'2024':.15,'2025':.12},url='https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/pdfs/reports-docs/2025-amazon-sustainability-report.pdf')))
def c209():
 arrays=[[1,2,3,4],[10,20,30,40],[100,200,300,400],[1000,2000,3000,4000]]
 reduced=[sum(c) for c in zip(*arrays)];assert reduced==[1111,2222,3333,4444]
 scattered=[[x] for x in reduced];gathered=[x for r in scattered for x in r];assert gathered==reduced
 destinations=[[f'{src}->{dst}' for src in range(4)] for dst in range(4)]
 return dict(kind='collectives calculées et temps idéalisés, sans réseau ni NCCL exécuté',inputs=arrays,allreduce=[reduced]*4,reduce_scatter=scattered,all_gather=[gathered]*4,all_to_all_by_destination=destinations,nominal_one_direction_GBs=dict(HBM=8000,NVLink5=900,PCIe6x16=128,network800Gbps=100),oneGB_data_only_ms=[1e9/x*1000 for x in [8e12,9e11,128e9,100e9]],latency_model=dict(fixed_us=5,bytes_per_s=50e9,KiB_us=5+1024/50e9*1e6,MiB64_ms=.005+64*2**20/50e9*1000),ring=dict(N=4,M_bytes=1e9,steps=6,bytes_sent_per_rank=1.5e9,ideal_ms=30.03),oversub=dict(ingress_GBs=400,egress_GBs=200,ratio=2,equal_share_four_GBs=50))
def c210():
 # Teaching vocabulary intentionally not a complete ACP/MCP/A2A wire schema.
 events=[dict(session='s1',call='call-17',event='requested'),dict(session='s1',call='call-17',event='read_ok',document='doc-A-v1'),dict(session='s1',call='call-18',event='read_denied',document='doc-B'),dict(context='report-alpha',task='review-7',event='input_required',missing='validity_date'),dict(context='report-alpha',task='review-7',event='input_supplied'),dict(context='report-alpha',task='review-7',event='completed',artifact='review-note'),dict(session='s1',call='save-1',event='saved',reference='report-alpha-v1')]
 task='new';saved=False;reads=[]
 for e in events:
  if e['event']=='read_ok':reads.append(e['document'])
  if e['event']=='input_required':assert task=='new';task='waiting'
  if e['event']=='input_supplied':assert task=='waiting';task='working'
  if e['event']=='completed':assert task=='working';task='completed';assert not saved
  if e['event']=='saved':assert task=='completed';saved=True
 assert reads==['doc-A-v1'] and saved
 return dict(kind='simulation pédagogique locale, aucun agent ni serveur distant appelé',events=events,read_documents=reads,unread_documents=['doc-B'],review_final=task,saved=saved,not_wire_conformance=True)
FUNCTIONS={201:c201,202:c202,203:c203,204:c204,205:c205,206:c206,207:c207,208:c208,209:c209,210:c210}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('module',nargs='?',type=int,choices=list(FUNCTIONS));p.add_argument('--output',type=Path);args=p.parse_args()
 results={str(n):f() for n,f in FUNCTIONS.items() if args.module in (None,n)}
 text=json.dumps(results,ensure_ascii=False,indent=2)
 if args.output:args.output.write_text(text+'\n')
 else:print(text)
