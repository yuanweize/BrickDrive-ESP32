"""Scan original clip locations at PCB edges using private 42204 source reference. No CAD redistributed."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=sys.argv[sys.argv.index('--')+1])
stock=[o for o in bpy.data.collections['PRIVATE 42204 source model'].all_objects if o.type=='MESH' and not (o.name.split()[0].isdigit() and 565<=int(o.name.split()[0])<=577)]
def geo(objects):
 v=[];f=[];names=[];owner=[]
 for o in objects:
  ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh();m.calc_loop_triangles()
  off=len(v);idx=len(names);names.append(o.name)
  v.extend(tuple(x*1000 for x in o.matrix_world@x.co) for x in m.vertices)
  f.extend(tuple(off+j for j in t.vertices) for t in m.loop_triangles);owner.extend([idx]*len(m.loop_triangles));ev.to_mesh_clear()
 return v,f,names,owner
sv,sf,sn,si=geo(stock);st=BVHTree.FromPolygons(sv,sf,all_triangles=True,epsilon=.02)
bpy.ops.object.select_all(action='DESELECT');bpy.ops.wm.stl_import(filepath=str(p/'edge-clip-fit-coupon-mm.stl'));o=bpy.context.selected_objects[0]
# PCB dimensions from nominal private envelopes; Regulator after NOS decor omission now unrotated.
trials=[('camera',60,26,(-28.325,0,75),(-math.pi/2,math.pi/2)),('driver',17.78,15.24,(10,1,59.538),(0,math.pi/2)),('regulator',28,19,(70,1,61.3),(0,0))]
reports=[]
for name,L,W,center,rot in trials:
 R=Matrix.Rotation(rot[1],3,'Z')@Matrix.Rotation(rot[0],3,'X')
 candidates=[]
 for side in (-1,1):
  for ratio in (-.7,-.35,0,.35,.7):
   xc=ratio*(L/2-4)
   # clip extends from edge of board 3.5mm outwards, 1.7mm inside; nominal supports from below.
   if side<0:offset=(xc-4,-W/2-3.5,-2); flip=Matrix.Identity(4)
   else:offset=(xc+4,W/2+3.5,-2);flip=Matrix.Rotation(math.pi,4,'Z')
   o.matrix_world=Matrix.Translation(Vector(center)*.001)@R.to_4x4()@Matrix.Translation(Vector(offset)*.001)@flip@Matrix.Diagonal((.001,.001,.001,1))
   bpy.context.view_layer.update()
   v,f,_,_=geo([o]);t=BVHTree.FromPolygons(v,f,all_triangles=True,epsilon=.02); pairs=t.overlap(st)
   blockers={}
   for _,b in pairs:blockers[sn[si[b]]]=blockers.get(sn[si[b]],0)+1
   candidates.append({'side':side,'local_x_mm':round(xc,3),'triangle_crossings':len(pairs),'blockers':blockers,'transform_mm':offset})
 clear=[x for x in candidates if not x['triangle_crossings']]
 reports.append({'module':name,'trials':len(candidates),'clear_surface_count':len(clear),'clear_candidates':clear,'all_trials':candidates,'status':'SURFACE_CLEAR_ONLY — anchor still HOLD' if clear else 'REJECT'})
(p/'edge-clip-fit-report.json').write_text(json.dumps({'scope':'810 stock mesh reference minus NOS decor IDs 565–577 only; 0.02 mm surface BVH epsilon; no anchor or physical retention proof','stock_meshes':len(sn),'results':reports},indent=2));print([(r['module'],r['clear_surface_count'],r['trials']) for r in reports])
