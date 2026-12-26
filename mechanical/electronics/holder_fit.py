"""Private reference BVH audit. Provide external blend path as argument; no reference geometry exported."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parent
scene_path=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.open_mainfile(filepath=scene_path)
stock=[o for o in bpy.data.collections['PRIVATE 42204 source model'].all_objects if o.type=='MESH']
def geo(objects):
 v=[];f=[];names=[];owner=[]
 for o in objects:
  mesh=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();mesh.calc_loop_triangles()
  off=len(v);idx=len(names);names.append(o.name)
  v.extend(tuple(x*1000 for x in o.matrix_world@x.co) for x in mesh.vertices)
  f.extend(tuple(off+j for j in t.vertices) for t in mesh.loop_triangles);owner.extend([idx]*len(mesh.loop_triangles))
  o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear()
 return v,f,names,owner
sv,sf,sn,si=geo(stock); st=BVHTree.FromPolygons(sv,sf,all_triangles=True,epsilon=.02)
def trial(name,path,L,W,stand,center,rot,variant):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.wm.stl_import(filepath=str(p/path))
 o=bpy.context.selected_objects[0];o.name=name
 # STL is mm; saddle interior starts local (0,0), centered on PCB; support top meets nominal PCB bottom.
 xy=Vector((-(L+.6)/2,-(W+.6)/2,-(2.8+stand)))
 R=Matrix.Rotation(rot[0],3,'X') if rot[1]==0 else Matrix.Rotation(rot[1],3,'Z')@Matrix.Rotation(rot[0],3,'X')
 o.matrix_world=Matrix.Translation(Vector(center)*.001)@R.to_4x4()@Matrix.Translation(xy*.001)@Matrix.Diagonal((.001,.001,.001,1))
 bpy.context.view_layer.update()
 v,f,_,_=geo([o]); t=BVHTree.FromPolygons(v,f,all_triangles=True,epsilon=.02)
 pairs=t.overlap(st); blockers={}
 for _,b in pairs:blockers[sn[si[b]]]=blockers.get(sn[si[b]],0)+1
 report={'variant':variant,'holder':name,'stock_triangle_crossings':len(pairs),'stock_blockers':dict(sorted(blockers.items(),key=lambda x:-x[1])),'status':'REJECT' if pairs else 'SURFACE_CLEAR_ONLY','board_support_center_mm':center,'reference_note':'No anchor retention, moving sweep, containment or physical verification'}
 bpy.data.objects.remove(o,do_unlink=True);return report
trials=[
 ('camera','camera-fit-coupon-mm.stl',64.8,26,5,(-28.325,0,75),(-math.pi/2,math.pi/2)),
 ('driver','driver-fit-coupon-mm.stl',17.78,15.24,3,(10,1,59.538),(0,math.pi/2)),
 ('regulator','regulator-fit-coupon-mm.stl',32,19,3,(60,1,55.3),(0,math.pi/2)),
]
out=[trial(*x,'full-saddle') for x in trials]
(p/'holder-fit-report.json').write_text(json.dumps({'scope':'Static stock BVH crossing with private reference model only; source geometry not distributed','stock_objects':len(sn),'stock_triangles':len(sf),'results':out},indent=2));print(json.dumps(out,indent=2))
