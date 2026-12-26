#!/usr/bin/env python3
"""Loopback-only UI simulator; never forwards commands to hardware."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import parse_qs
import json, secrets, time, threading
from pathlib import Path
lock=threading.Lock(); state={'token':'','seq':0,'armed':False,'throttle':0,'steer':0,'last':0}
def check(ok):
 if not ok: raise ValueError('invalid command')
def stop(): state.update(armed=False,throttle=0,steer=0)
def expired():
 if state['armed'] and time.monotonic()-state['last']>=.2: stop()
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(Path(__file__).resolve().parents[1]/'web'),**kw)
 def sendj(self,code,body):
  b=json.dumps(body).encode();self.send_response(code);self.send_header('Content-Type','application/json');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  if self.path=='/api/status':
   with lock: expired(); s={k:state[k] for k in ('armed','throttle','steer')}
   self.sendj(200,dict(s,mode='simulator',ready=True,fault='',battery_mv=7400,camera=True));return
  super().do_GET()
 def do_POST(self):
  if self.headers.get('Host')!='127.0.0.1:8080' or self.headers.get('Origin')!='http://127.0.0.1:8080':self.sendj(403,{});return
  if self.path not in ('/api/session','/api/control'):self.sendj(404,{});return
  # Read bounded request body outside the shared state lock so a slow client cannot monopolize it.
  try:
   n=int(self.headers.get('Content-Length','0'));check(0<=n<512)
   self.connection.settimeout(.3)
   body=self.rfile.read(n);check(len(body)==n)
   if self.path=='/api/control':
    check(n>0)
    p=parse_qs(body.decode(),strict_parsing=True)
    check(set(p)=={'token','seq','throttle','steer','arm','held','engage'} and all(len(v)==1 for v in p.values()))
    seq,t,s,a,h,e=(int(p[k][0]) for k in ('seq','throttle','steer','arm','held','engage'))
    check(1<=seq<=2147483647 and -100<=t<=100 and -100<=s<=100 and a in (0,1) and h in (0,1) and e in (0,1))
  except (ValueError,KeyError,UnicodeError,TimeoutError,OSError):self.sendj(400,{'ok':False});return
  with lock:
   expired()
   if self.path=='/api/session':
    stop();state.update(token=secrets.token_hex(8),seq=0);code=200;response={'token':state['token']}
   else:
    try:
     check(p['token'][0]==state['token'] and state['token'])
     check(seq>state['seq'])
     state['seq']=seq
     if not a:stop()
     elif not state['armed']:
      check(e and not (h or t or s));state['armed']=True
     elif e:raise ValueError('duplicate engage')
     elif h:state.update(throttle=t,steer=s)
     else:state.update(throttle=0,steer=0)
     state['last']=time.monotonic();code=200;response={'ok':True}
    except ValueError:code=409;response={'ok':False}
  self.sendj(code,response)
if __name__=='__main__':
 print('SIMULATION ONLY: http://127.0.0.1:8080',flush=True); ThreadingHTTPServer(('127.0.0.1',8080),Handler).serve_forever()
