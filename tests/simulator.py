import json,time,socket,urllib.request,urllib.parse,urllib.error,subprocess,sys
SERVER='http://127.0.0.1:8080'
server=subprocess.Popen([sys.executable,'tools/simulator.py'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def call(path,args=None,origin=True):
 h={'Origin':SERVER if origin else 'https://other.invalid'};data=None if args is None else urllib.parse.urlencode(args).encode();req=urllib.request.Request(SERVER+path,data=data,headers=h)
 try:
  with urllib.request.urlopen(req,timeout=2) as r:return r.status,json.load(r)
 except urllib.error.HTTPError as e:return e.code,json.load(e)
try:
 for _ in range(50):
  try:call('/api/status');break
  except OSError:time.sleep(.02)
 status=call('/api/status')[1];assert status['mode']=='simulator' and not status['armed'];assert call('/api/session',{},False)[0]==403
 tok=call('/api/session',{})[1]['token'];cmd=dict(token=tok,seq=1,arm=1,held=0,engage=1,throttle=0,steer=0);assert call('/api/control',cmd)[0]==200
 cmd.update(seq=2,held=1,engage=0,throttle=30,steer=80);assert call('/api/control',cmd)[0]==200;assert call('/api/status')[1]['throttle']==30
 assert call('/api/control',cmd)[0]==409;time.sleep(.23);assert not call('/api/status')[1]['armed'];cmd.update(seq=3,held=0,throttle=0,steer=0);assert call('/api/control',cmd)[0]==409;cmd.update(seq=4,engage=1);assert call('/api/control',cmd)[0]==200
 # A partial client must not hold the state lock or prevent timeout/status.
 slow=socket.create_connection(('127.0.0.1',8080),timeout=1)
 slow.sendall(b'POST /api/control HTTP/1.1\r\nHost: 127.0.0.1:8080\r\nOrigin: http://127.0.0.1:8080\r\nContent-Length: 100\r\n\r\nx')
 t0=time.monotonic();assert call('/api/status')[0]==200;assert time.monotonic()-t0<.2
 slow.close()
 cmd.update(seq=5,arm=0,engage=0);assert call('/api/control',cmd)[0]==200;assert not call('/api/status')[1]['armed'];print('simulator loopback API: origin, arm, drive, anti-replay, timeout, no automatic rearm, slow-client isolation, stop PASS')
finally:server.terminate();server.wait(timeout=3)
