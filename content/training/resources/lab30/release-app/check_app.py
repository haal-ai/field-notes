#!/usr/bin/env python3
import asyncio,json,tempfile,threading,unittest
from pathlib import Path
from types import SimpleNamespace
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from server import make_server
from backend.service import preview,create_draft,Conflict
ROOT=Path(__file__).resolve().parent
INPUT=json.loads((ROOT.parent/'release-digest/input.json').read_text())
class AppTests(unittest.TestCase):
 def test_service_coherent_draft(self):
  with tempfile.TemporaryDirectory() as d:
   data={'records':INPUT};p=preview(data);r=create_draft({**data,'expected_hash':p['input_hash']},Path(d))
   self.assertEqual((Path(d)/r['reference']).read_text(),p['report'])
 def test_conflict_no_write(self):
  with tempfile.TemporaryDirectory() as d:
   p=preview({'records':INPUT});changed=json.loads(json.dumps(INPUT));changed[0]['version']='9.9'
   with self.assertRaises(Conflict):create_draft({'records':changed,'expected_hash':p['input_hash']},Path(d))
   self.assertFalse(list(Path(d).rglob('*.md')))
 def test_route_adapter(self):
  try:
   from backend.routes import register_routes
   from kiro_crew.apps.route_registry import _route_fields
  except ImportError:self.skipTest("Adaptateur facultatif : environnement aiohttp/Kiro Crew absent.")
  async def check():
   class Req:
    def __init__(self,data):self.data=data
    async def json(self):return self.data
   with tempfile.TemporaryDirectory() as d:
    ctx=SimpleNamespace(data_dir=Path(d));routes=register_routes(ctx)
    from kiro_crew.apps.route_registry import _route_fields
    self.assertEqual([_route_fields(r)[:2] for r in routes],[('POST','/preview'),('POST','/draft')])
    p=await routes[0].handler(Req({'records':INPUT}),ctx);self.assertEqual(p.status,200);content=json.loads(p.text)
    r=await routes[1].handler(Req({'records':INPUT,'expected_hash':content['input_hash']}),ctx);self.assertEqual(r.status,200)
    self.assertEqual(len(list(Path(d).rglob('*.md'))),1)
    bad=await routes[1].handler(Req({'records':INPUT,'expected_hash':'wrong'}),ctx);self.assertEqual(bad.status,409)
    invalid=await routes[0].handler(Req({'records':[{}]}),ctx);self.assertEqual(invalid.status,400)
  asyncio.run(check())
 def test_http(self):
  with tempfile.TemporaryDirectory() as d:
   s=make_server(Path(d));t=threading.Thread(target=s.serve_forever,daemon=True);t.start();base='http://127.0.0.1:'+str(s.server_port)
   def post(path,data):
    try:
     with urlopen(Request(base+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})) as r:return r.status,json.load(r)
    except HTTPError as r:
     with r:return r.code,json.load(r)
   try:
    self.assertIn('Release',urlopen(base).read().decode())
    code,p=post('/preview',{'records':INPUT});self.assertEqual(code,200)
    code,r=post('/draft',{'records':INPUT,'expected_hash':p['input_hash']});self.assertEqual(code,200);self.assertEqual((Path(d)/r['reference']).read_text(),p['report'])
    self.assertEqual(post('/draft',{'records':INPUT,'expected_hash':'bad'})[0],409)
    self.assertEqual(post('/preview',{'records':[{}]})[0],400)
   finally:s.shutdown();s.server_close();t.join()
if __name__=='__main__':unittest.main(verbosity=2)
