"""Render independently screened candidate centerlines on original generic envelopes only."""
import bpy,json,math
from pathlib import Path
p=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(p/'harness-concept.blend'))
for o in list(bpy.data.objects):
 if o.type=='CURVE':bpy.data.objects.remove(o,do_unlink=True)
r=json.loads((p/'route-screen.json').read_text())
colors={'motor_to_driver':(1,.22,.12),'logic':(.12,.8,.86),'5v':(.9,.67,.15),'common_ground':(.35,.5,.75),'battery_to_distribution':(.78,.28,.8),'servo_signal':(.25,.85,.39)}
for q in r['results']:
 name=q['name'];m=bpy.data.materials.new(name);m.diffuse_color=(*colors[name],1)
 c=bpy.data.curves.new('screened '+name,'CURVE');c.dimensions='3D';c.bevel_depth=q['wire_bundle_radius_mm'];c.bevel_resolution=3
 pts=q['path_mm'];sp=c.splines.new('POLY');sp.points.add(len(pts)-1)
 for a,v in zip(sp.points,pts):a.co=(*v,1)
 o=bpy.data.objects.new(name+' — centerline only',c);bpy.context.collection.objects.link(o);o.data.materials.append(m)
 # Mark a failed nominal join visibly; no false connection.
 for i,ok in enumerate(q['exit_connection_clear']):
  if not ok:
   x=q['requested_nominal_exits_mm'][i];bpy.ops.mesh.primitive_uv_sphere_add(radius=2,location=x)
   o=bpy.context.object;o.name='BLOCKED MOTOR EXIT — no joined path';o.data.materials.append(m)
bpy.ops.wm.save_as_mainfile(filepath=str(p/'screened-harness-concept.blend'))
for o in bpy.context.scene.objects:o.location*=.001;o.scale*=.001
bpy.ops.export_scene.gltf(filepath=str(p/'screened-harness-concept.glb'),export_format='GLB')
print('Independent route screens only:',len(r['results']))
