"""Original exploratory route search. Blender external private local scene required; no third-party geometry bundled.
Usage: blender -b -P route_search.py -- --scene path-to-local-fit-study.blend --output route-screen.json
Static point/surface sampled centerlines; not an installation, containment, retention, or dynamic clearance certificate.
"""
import argparse,sys,bpy,numpy as np,math,itertools,heapq,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--scene',required=True);parser.add_argument('--output',required=True);parser.add_argument('--cradle',required=True);args=parser.parse_args(sys.argv[sys.argv.index('--')+1:]);bpy.ops.wm.open_mainfile(filepath=args.scene)
stock=bpy.data.collections['PRIVATE 42204 source model']; rm={137,138,139,147,*range(150,156),*range(230,237),*range(565,578),287,288,289,101,102,103,105,106,107}
retained=[o for o in stock.objects if int(o.name.split()[0]) not in rm]
motor=[o for o in bpy.data.objects if o.name.startswith('LDraw 58120 reference')];bpy.ops.object.select_all(action='DESELECT');bpy.ops.wm.stl_import(filepath=args.cradle);v4=bpy.context.selected_objects[0];v4.matrix_world=Matrix.Translation(Vector((-92.935,-28.2,6.2))*.001)@Matrix.Diagonal((.001,.001,.001,1));bpy.context.view_layer.update();cradle=[v4]
# stock and new motor+bracket wall surfaces; exact cable outlet/port still TBD
vv=[];ff=[];ii=[];names=[]
for ob in retained+motor+cradle:
 e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();V=[list(e.matrix_world@v.co) for v in m.vertices];F=[list(t.vertices) for t in m.loop_triangles];e.to_mesh_clear()
 n=len(vv);vv.extend([[x*1000 for x in v] for v in V]);ff.extend([[int(x+n) for x in f] for f in F]);ii.extend([len(names)]*len(F));names.append(ob.name)
t=BVHTree.FromPolygons(vv,ff,all_triangles=True,epsilon=.02)
# Component occupancy envelopes; actual board mounting not guaranteed.
boxes={'cam':((-32,0,75),(15.75,64.8,26)),'driver':((10,1,59),(15.24,17.78,6.708)),'buck':((70,1,65),(32,19,7.4)),'battery':((80,0,49),(43,23,13)),'steering':((37.9,-7.05,37.77),(27.8,33.1,11.56)),'pcm':((79,-1,58),(43.5,16,3)),'angular_motor':((-63.185,0,21.799),(48.5,25,25))}
# Candidate endpoints are near connector exits, not confirmed pad centers. Keep away from motor shell by more than wire radius.
routes=[('motor_to_driver',(-91.6,0,21.8),(5,-10,58),1.25,{'driver'}),('logic',(-23,-21,75),(14,-10,59),2.2,{'cam','driver'}),('5v', (70,11,65),(-23,23,75),1.5,{'buck','cam'}),('common_ground',(10,12,59),(70,11,65),1.2,{'driver','buck'}),('battery_to_pcm',(119,0,49),(101,-1,58),1.8,{'battery','pcm'}),('pcm_to_distribution',(57,-1,58),(90,13,65),1.8,{'pcm','buck'}),('servo_signal',(37.9,12,39),(-23,10,75),1.2,{'steering','cam'})]
# 3mm grid; sampled point-to-surface margin not exact solid clearance. Restrict path to interior envelope.
xs=np.arange(-114,22,2.);ys=np.arange(-34,36,2.);zs=np.arange(8,86,2.)
shape=(len(xs),len(ys),len(zs));dist=np.empty(shape,np.float32)
for i,j,k in np.ndindex(shape):
 _,_,_,d=t.find_nearest(Vector((xs[i],ys[j],zs[k])));dist[i,j,k]=d if d is not None else 0
print('grid',shape,flush=True)
coords=lambda idx:(float(xs[idx[0]]),float(ys[idx[1]]),float(zs[idx[2]]))
def boxdist(p,c,d):return math.sqrt(sum(max(0,abs(p[k]-c[k])-d[k]/2)**2 for k in range(3)))
prior=[]
def pathdist(p, path):
 return min(math.dist(p,tuple(a[k]+u*(b[k]-a[k]) for k in range(3))) for a,b in zip(path,path[1:]) for u in [max(0,min(1,sum((p[k]-a[k])*(b[k]-a[k]) for k in range(3))/sum((b[k]-a[k])**2 for k in range(3))))])
def clear_point(p,r,omit):
 _,_,_,d=t.find_nearest(Vector(p))
 return d is not None and d>=r+.55 and all(pathdist(p,pp)>=r+pr+.5 for pp,pr in prior) and all(boxdist(p,c,dims)>=r+.55 for n,(c,dims) in boxes.items() if n not in omit)
def seg(a,b,r,omit,step=.5):
 n=max(1,int(math.dist(a,b)/step)+1)
 return all(clear_point(tuple(a[k]+(b[k]-a[k])*i/n for k in range(3)),r,omit) for i in range(n+1))
def nearest_grid(p,r,omit):
 cand=[]
 for i in range(len(xs)):
  if abs(xs[i]-p[0])>12:continue
  for j in range(len(ys)):
   if abs(ys[j]-p[1])>12:continue
   for k in range(len(zs)):
    if abs(zs[k]-p[2])>12:continue
    q=(i,j,k);v=coords(q)
    if clear_point(v,r,omit) and all(boxdist(v,c,d)>=r+.55 for n,(c,d) in boxes.items() if n not in omit):cand.append((math.dist(v,p),q))
 if not cand:return None
 return min(cand)[1]
routes=routes[:1]
results=[]
# Test separated logic corridor against motor centerline only; other shared endpoints intentionally not included.
for name,start,end,r,omit in routes:
 prior=[] if name!='logic' else [(results[0]['path_mm'],results[0]['wire_bundle_radius_mm'])] if results and 'path_mm' in results[0] else []
 # No endpoint geometry invented: shifted grid-clear endpoint locations are suggested only.
 a=nearest_grid(start,r,omit);b=nearest_grid(end,r,omit)
 row={'name':name,'requested_nominal_exits_mm':[start,end],'wire_bundle_radius_mm':r,'grid_mm':2,'note':'Open mesh surface-distance screening; nominal PCM endpoints are alternative hypothetical ends, not identified pads; no closed solid/dynamic containment or exact port/mount verification'}
 if a is None or b is None:row['status']='HOLD no nearby grid-clear endpoint';results.append(row);continue
 goal=coords(b);q=[(math.dist(coords(a),goal),0,a)];parents={};g={a:0};done=set();neighbors=[(dx,dy,dz) for dx,dy,dz in itertools.product([-1,0,1],repeat=3) if dx or dy or dz]
 ok=False
 while q:
  _,gc,u=heapq.heappop(q)
  if u in done:continue
  done.add(u)
  if u==b:ok=True;break
  for d in neighbors:
   v=tuple(u[k]+d[k] for k in range(3));
   if not all(0<=v[k]<shape[k] for k in range(3)) or v in done or dist[v]<r+.55:continue
   p=coords(v)
   if any(boxdist(p,c,ds)<r+.55 for n,(c,ds) in boxes.items() if n not in omit):continue
   nc=gc+math.dist(coords(u),p)
   if nc>=g.get(v,math.inf):continue
   if not seg(coords(u),p,r,omit,1.0):continue
   g[v]=nc;parents[v]=u;heapq.heappush(q,(nc+math.dist(p,goal),nc,v))
 if not ok:row['status']='HOLD no tested route';results.append(row);print(row,flush=True);continue
 pp=[coords(b)];p=b
 while p!=a:p=parents[p];pp.append(coords(p))
 pp=pp[::-1]; simple=[pp[0]];i=0
 while i<len(pp)-1:
  j=len(pp)-1
  while j>i+1 and not seg(pp[i],pp[j],r,omit):j-=1
  simple.append(pp[j]);i=j
 assert all(seg(x,y,r,omit) for x,y in zip(simple,simple[1:]))
 row.update(status='SAMPLED_CLEAR_CENTERLINE',shifted_grid_exits_mm=[simple[0],simple[-1]],nominal_exit_displacement_mm=[math.dist(start,simple[0]),math.dist(end,simple[-1])],path_mm=simple,length_mm=round(sum(math.dist(x,y) for x,y in zip(simple,simple[1:])),1),exit_connection_clear=[seg(start,simple[0],r,omit),seg(end,simple[-1],r,omit)])
 results.append(row);print(row,flush=True)
open(args.output,'w').write(json.dumps({'scope':'Rear-face photo-estimated motor exit and V4 with conservative expanded body, radius 1.25mm thickness-core-only followed by route separation; exact ports, extra 250mm cable storage, containment, retention and dynamic clearance unresolved','stock_parts':len(retained),'results':results},indent=2))
