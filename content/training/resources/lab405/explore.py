"""Finite interleavings + deterministic toy reproductions. Standard Python only.
This explores a specified model; it is not a formal proof of Python or C++.
"""
from collections import Counter
from itertools import permutations
from threading import Barrier,Lock,Thread
import json

def explore():
 results=[]
 for order in permutations(('Ar','Aw','Br','Bw')):
  if order.index('Ar')>order.index('Aw') or order.index('Br')>order.index('Bw'):continue
  counter=0;local={};trace=[]
  for event in order:
   who,operation=event
   if operation=='r':local[who]=counter
   else:counter=local[who]+1
   trace.append({'event':event,'counter':counter,'local':dict(local)})
  results.append({'order':list(order),'final':counter,'contractHolds':counter==2,'trace':trace})
 assert len(results)==6
 assert Counter(x['final'] for x in results)=={1:4,2:2}
 return results

def reproduce(mode):
 state={'counter':0};lock=Lock();barrier=Barrier(2,timeout=5);errors=[]
 def worker():
  try:
   if mode=='fixed':
    barrier.wait()
    with lock:state['counter']+=1
   elif mode=='split-lock':
    with lock:value=state['counter']
    barrier.wait()
    with lock:state['counter']=value+1
   else:
    value=state['counter'];barrier.wait();state['counter']=value+1
  except BaseException as e:errors.append(repr(e))
 threads=[Thread(target=worker),Thread(target=worker)]
 for t in threads:t.start()
 for t in threads:t.join(6)
 assert not any(t.is_alive() for t in threads)
 assert not errors,errors
 assert state['counter']==(2 if mode=='fixed' else 1)
 return state['counter']

if __name__=='__main__':
 traces=explore()
 print(json.dumps({'modelOrders':len(traces),'finalCounts':dict(Counter(x['final'] for x in traces)),
 'measuredProductionProbability':None,'runs':{mode:[reproduce(mode) for _ in range(3)] for mode in ('broken','split-lock','fixed')},'traces':traces},indent=2))
