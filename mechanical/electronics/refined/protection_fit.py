"""Original exploratory route search. Blender external private local scene required; no third-party geometry bundled.
Usage: blender -b -P route_search.py -- --scene path-to-local-fit-study.blend --output route-screen.json
Static point/surface sampled centerlines; not an installation, containment, retention, or dynamic clearance certificate.
"""
import argparse,sys,bpy,numpy as np,math,itertools,heapq,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--scene',required=True);parser.add_argument('--output',required=True);args=parser.parse_args(sys.argv[sys.argv.index('--')+1:]);bpy.ops.wm.open_mainfile(filepath=args.scene)
stock=bpy.data.collections['PRIVATE 42204 source model']; rm={137,138,139,147,*range(150,156),*range(230,237),*range(565,578),287,288,289,101,102,103,105,106,107}
retained=[o for o in stock.objects if int(o.name.split()[0]) not in rm]
motor=[o for o in bpy.data.objects if o.name.startswith('LDraw 58120 reference')]; cradle=[o for o in bpy.data.objects if 'mixed-anchor motor cradle' in o.name.lower()]
# stock and new motor+bracket wall surfaces; exact cable outlet/port still TBD
vv=[];ff=[];ii=[];names=[]
for ob in retained+motor+cradle:
 e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();V=[list(e.matrix_world@v.co) for v in m.vertices];F=[list(t.vertices) for t in m.loop_triangles];e.to_mesh_clear()
 n=len(vv);vv.extend([[x*1000 for x in v] for v in V]);ff.extend([[int(x+n) for x in f] for f in F]);ii.extend([len(names)]*len(F));names.append(ob.name)
t=BVHTree.FromPolygons(vv,ff,all_triangles=True,epsilon=.02)
# Component occupancy envelopes; actual board mounting not guaranteed.
boxes={'cam':((-32,0,75),(15.75,64.8,26)),'driver':((10,1,59),(15.24,17.78,6.708)),'buck':((70,1,65),(32,19,7.4)),'battery':((80,0,49),(43,23,13)),'steering':((37.9,-7.05,37.77),(27.8,33.1,11.56))}
# Candidate endpoints are near connector exits, not confirmed pad centers. Keep away from motor shell by more than wire radius.
routes=[('motor_to_driver',(-64,-16,25),(5,-10,58),1.8,{'driver'}),('logic',(-23,-21,75),(14,-10,59),2.2,{'cam','driver'}),('5v', (70,11,65),(-23,23,75),1.5,{'buck','cam'}),('common_ground',(10,12,59),(70,11,65),1.2,{'driver','buck'}),('battery_to_distribution',(119,0,49),(90,13,65),1.8,{'battery','buck'}),('servo_signal',(37.9,12,39),(-23,10,75),1.2,{'steering','cam'})]
# 3mm grid; sampled point-to-surface margin not exact solid clearance. Restrict path to interior envelope.
xs=np.arange(-100,124,3.);ys=np.arange(-31,34,3.);zs=np.arange(13,103,3.)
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

# candidate 43.5×16×3 mm includes lead margin; 1 mm clearance from all surfaces, sample closed box volume along 2mm grid.
found=[]
for cx in np.arange(49,109,3):
 for cy in np.arange(-22,25,3):
  for cz in np.arange(40,76,3):
   for orient in [(43.5,16,3),(16,43.5,3),(43.5,3,16),(3,43.5,16),(16,3,43.5),(3,16,43.5)]:
    p=(float(cx),float(cy),float(cz));
    if any(abs(p[k]-c[k])< (orient[k]+d[k])/2+1 for n,(c,d) in [] for k in range(3)):pass
    if any(all(abs(p[k]-c[k])<(orient[k]+d[k])/2+1 for k in range(3)) for c,d in boxes.values()):continue
    # corners, surfaces and internal samples are near mesh; robust BVH overlap along thin box by cube triangle surface also checked
    ox,oy,oz=[d/2 for d in orient]; vs=[Vector((p[0]+a*ox,p[1]+b*oy,p[2]+c*oz)) for a,b,c in itertools.product([-1,1],repeat=3)];
    fb=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    bt=BVHTree.FromPolygons(vs,fb,epsilon=.1)
    if bt.overlap(t):continue
    samples=itertools.product(*(np.linspace(-d/2,d/2,max(2,int(d/2)+1)) for d in orient));
    md=100.
    for offs in samples:
     q=Vector(tuple(p[k]+offs[k] for k in range(3)));d=t.find_nearest(q)[3];md=min(md,d if d is not None else 0)
     if md<1:break
    if md>=1:found.append({'center_mm':p,'envelope_mm':orient,'sample_min_clearance_mm':round(md,2),'score':round(math.dist(p,(80,0,49)),2)})
found.sort(key=lambda i:(i['score'],-i['sample_min_clearance_mm']));open(args.output,'w').write(json.dumps({'scope':'PCM candidate 43.5x16x3 lead-inclusive envelope; stock surface BVH intersection plus sampled 1mm clearance; no closed solid/dynamic containment or exact ports','count':len(found),'best':found[:30]},indent=2));print('PCM',len(found),found[:5])
