"""Run: blender -b -P verify.py. Checks exported STL manifold topology and GLB scale only."""
import bpy,bmesh,json
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parent
result={}
for f in sorted(p.glob('*.stl')):
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 bpy.ops.wm.stl_import(filepath=str(f))
 obj=bpy.context.selected_objects[0];bm=bmesh.new();bm.from_mesh(obj.data)
 bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0001)
 bad=sum(not e.is_manifold for e in bm.edges); volume=bm.calc_volume()
 # Count components by connected vertices.
 seen=set();bodies=0
 for v in bm.verts:
  if v in seen:continue
  bodies+=1;todo=[v];seen.add(v)
  while todo:
   for e in todo.pop().link_edges:
    for x in e.verts:
     if x not in seen:seen.add(x);todo.append(x)
 result[f.name]={'nonmanifold_edges':bad,'connected_components':bodies,'dimensions_mm':list(obj.dimensions),'volume_mm3':volume}
 assert bad==0 and bodies==1 and volume>0,f.name
 bm.free()
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(p/'harness-concept.glb'))
pts=[o.matrix_world@Vector(c) for o in bpy.context.scene.objects if o.type=='MESH' for c in o.bound_box]
lo=[min(x[i] for x in pts) for i in range(3)];hi=[max(x[i] for x in pts) for i in range(3)]
dims=[hi[i]-lo[i] for i in range(3)]
# longest object extent includes axle guide separation ~161 mm; no hidden 1000x scale error.
assert .18<max(dims)<.23,dims
result['harness-concept.glb']={'bounds_m':[lo,hi],'dimensions_m':dims}
(p/'verification.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
