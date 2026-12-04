#!/usr/bin/env python3
"""Local standalone demo. Binds loopback only; not a production server or auth boundary."""
import argparse,json,tempfile
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from backend.service import preview,create_draft,Conflict
ROOT=Path(__file__).resolve().parent

def make_server(data_dir,port=0):
 class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def reply(self,status,data):
        blob=json.dumps(data,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(blob)));self.end_headers();self.wfile.write(blob)
    def do_GET(self):
        if self.path=='/health':return self.reply(200,{'state':'ok','mode':'standalone_training'})
        if self.path!='/':return self.reply(404,{'state':'not_found'})
        blob=(ROOT/'standalone.html').read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(blob)));self.end_headers();self.wfile.write(blob)
    def do_POST(self):
        if self.path not in ['/preview','/draft']:return self.reply(404,{'state':'not_found'})
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0<length<=65536:raise ValueError('Taille de requête refusée.')
            data=json.loads(self.rfile.read(length));result=preview(data) if self.path=='/preview' else create_draft(data,data_dir);return self.reply(200,result)
        except Conflict as e:return self.reply(409,{'state':'conflict','error':str(e)})
        except (ValueError,TypeError) as e:return self.reply(400,{'state':'error','error':str(e)})
 return ThreadingHTTPServer(('127.0.0.1',port),Handler)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8790);p.add_argument('--data',type=Path);a=p.parse_args()
 with tempfile.TemporaryDirectory(prefix='release-lab-') as name:
    server=make_server(a.data or Path(name),a.port);print('http://127.0.0.1:'+str(server.server_port),flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
