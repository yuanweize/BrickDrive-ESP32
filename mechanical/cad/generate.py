# SPDX-License-Identifier: MIT
"""Original packaging/fixture concept; geometry is NOT a digital twin of set 42204.
Run: blender -b --python cad/generate.py
All input dimensions in mm; scene meshes and GLB in metres; STL mesh in mm.
"""
import bpy, math, json, os, struct
from mathutils import Vector
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CAD=ROOT/'cad'; MEDIA=ROOT/'media'
CAD.mkdir(exist_ok=True); MEDIA.mkdir(exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.unit_settings.system='METRIC';scene.unit_settings.length_unit='MILLIMETERS'
mm=lambda v:tuple(float(x)*.001 for x in v)
def mat(name,c,metal=0,rough=.35):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;return m
orange=mat('Orange reference boundary',(.95,.22,.035),.18)
dark=mat('Graphite',(.07,.09,.12)); rubber=mat('Rubber',(.02,.025,.03)); steel=mat('Steel',(.5,.57,.65),.7)
board=mat('Controller green',(.02,.34,.23)); violet=mat('Servo blue',(.09,.2,.6)); battery=mat('Protected pack blue',(.03,.25,.5))
teal=mat('Removable adapter cyan',(.015,.65,.7))
yellow=mat('Drive path gold',(.95,.57,.07),.45)
red=mat('Drive motor',(.67,.14,.08)); black=mat('IC',(.02,.02,.025))
def box(name,loc,dim,material,bevel=.5):
 bpy.ops.mesh.primitive_cube_add(size=1,location=mm(loc));o=bpy.context.object;o.name=name;o.dimensions=mm(dim);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(material)
 if bevel:
  mod=o.modifiers.new('Round corners','BEVEL');mod.width=bevel*.001;mod.segments=3
  bpy.ops.object.modifier_apply(modifier=mod.name)
 return o
def cyl(name,loc,diam,length,axis,material,vertices=48):
 rot={'X':(0,math.pi/2,0),'Y':(math.pi/2,0,0),'Z':(0,0,0)}[axis]
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=diam*.0005,depth=length*.001,location=mm(loc),rotation=rot);o=bpy.context.object;o.name=name
 bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
 if material:o.data.materials.append(material)
 return o
def cut(o,c):
 bpy.context.view_layer.objects.active=o;mod=o.modifiers.new('Hole','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=c
 bpy.ops.object.modifier_apply(modifier=mod.name);bpy.data.objects.remove(c,do_unlink=True)
def join(obs,name):
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.join();obs[0].name=name;return obs[0]
# edit numeric envelope parameters here; clearances NOT measured from actual assembled model
components=[
 {'name':'Single Buggy motor candidate envelope','loc':[-62,0,45],'dim':[86,44,40], 'color':red},
 {'name':'EMAX ES08MD II body envelope','loc':[69,12,43],'dim':[23,11.5,24],'color':violet},
 {'name':'Protected 2S 1000mAh pack candidate envelope','loc':[20,-30,29],'dim':[70,28,20],'color':battery},
 {'name':'Freenove ESP32-S3 WROOM camera board clearance envelope','loc':[112,0,55],'dim':[18,65,30],'color':board},
 {'name':'DRV8874 module candidate envelope','loc':[-55,35,43],'dim':[22,20,10],'color':board},
 {'name':'5V 3A regulator candidate envelope','loc':[15,29,30],'dim':[30,22,10],'color':board}]
# original mounting coupon, holes sized to validate printer and nominal pin interface;
# not a motor retention part, strap slots are included but check pull-through.
rail=box('Original perforated strap tray', (0,0,0),(64,40,4),teal,0)
for x in [-24,-16,-8,0,8,16,24]:
 for y in [-16,16]:cut(rail,cyl('cut',(x,y,0),4.8,12,'Z',None))
for x in [-20,20]:cut(rail,box('slot',(x,0,0),(4,18,12),dark,0))
for p in rail.data.polygons:p.use_smooth=False
# validate mesh manifold and dimensions then export custom STL in millimeters
import bmesh
bm=bmesh.new();bm.from_mesh(rail.data);bad=sum(not e.is_manifold for e in bm.edges);bm.free()
assert bad==0,bad
assert all(abs(a-b*.001)<1e-6 for a,b in zip(rail.dimensions,(64,40,4)))
rail.data.calc_loop_triangles()
with open(CAD/'strap-tray-mm.stl','wb') as f:
 f.write(b'Original conceptual mounting coupon / mm'.ljust(80,b' '));f.write(struct.pack('<I',len(rail.data.loop_triangles)))
 for tri in rail.data.loop_triangles:
  vals=tuple(tri.normal)
  for i in tri.vertices:vals+=tuple(c*1000 for c in rail.data.vertices[i].co)
  f.write(struct.pack('<12fH',*vals,0))
# original adjustable servo fit coupon: body aperture, slotted ear support, nominal Technic grid
adapter=box('Original adjustable servo fit coupon',(0,0,0),(48,32,4),teal,0)
cut(adapter,box('body clearance',(0,0,0),(24.5,12.5,12),dark,0))
for x in [-17,17]:cut(adapter,box('ear slot',(x,0,0),(6,3.2,12),dark,0))
for x in [-16,-8,0,8,16]:
 for y in [-12,12]:cut(adapter,cyl('cut',(x,y,0),4.8,12,'Z',None))
bm=bmesh.new();bm.from_mesh(adapter.data);adapter_bad=sum(not e.is_manifold for e in bm.edges);bm.free()
assert adapter_bad==0,adapter_bad
adapter.data.calc_loop_triangles()
with open(CAD/'servo-fit-coupon-mm.stl','wb') as f:
 f.write(b'Original conceptual adjustable servo fit coupon / mm'.ljust(80,b' '));f.write(struct.pack('<I',len(adapter.data.loop_triangles)))
 for tri in adapter.data.loop_triangles:
  vals=tuple(tri.normal)
  for i in tri.vertices:vals+=tuple(c*1000 for c in adapter.data.vertices[i].co)
  f.write(struct.pack('<12fH',*vals,0))
adapter.location=mm((69,12,43))
# model representative vehicle floor and wheels, not a reconstruction of actual vehicle
rail.location=mm((0,-29,15))
assembly=[rail,adapter]
for x in [-96,96]:
 for y in [-51,51]:
  assembly+=[cyl('Reference tyre 43.2 mm',(x,y,21.6),43.2,22 if x<0 else 14,'Y',rubber),
             cyl('Reference rim',(x,y,21.6),30.4,22.4 if x<0 else 14.4,'Y',steel)]
 assembly.append(cyl('Reference axle (position not measured)',(x,0,21.6),4.8,101,'Y',yellow))
for y in [-40,40]:
 o=box('Nominal frame rail',(0,y,17),(230,8,8),dark,0)
 for x in range(-104,105,8):cut(o,cyl('cut',(x,y,17),4.8,14,'Y',None,24))
 assembly.append(o)
for x in [-112,112]:assembly.append(box('Nominal cross member',(x,0,17),(8,76,8),dark))
# orange envelope corner brackets only, no branded bodywork
for x in [-150,150]:
 for y in [-65,65]:
  assembly.append(box('Envelope corner X',(x-15*(1 if x>0 else -1),y,4),(30,2,2),orange,.25))
  assembly.append(box('Envelope corner Y',(x,y-12*(1 if y>0 else -1),4),(2,24,2),orange,.25))
for i,c in enumerate(components):
 o=box(c['name'],c['loc'],c['dim'],c['color'],1.2);assembly.append(o);c['obj']=o
 if i==0:assembly.append(cyl('Buggy motor output-axis placeholder',(-110,0,45),5,10,'X',yellow))
 if i==1:
  servo_axis=cyl('Servo output shaft placeholder',(74,12,57),5,5,'Z',yellow);assembly.append(servo_axis)
  servo_horn=box('Servo horn/link attachment study',(79,12,60),(20,5,3),yellow,1);assembly.append(servo_horn)
 if i==3:
  camera_lens=cyl('OV2640 lens direction +X forward',(125,0,57),12,8,'X',black);assembly.append(camera_lens)
  camera_glass=cyl('Forward optical surface',(129.2,0,57),8,0.6,'X',steel);assembly.append(camera_glass)
# Visual 16-tooth reference gears (no production dimensions)
def gear(name,loc):
 n=16;out=8.65;root=7.15
 pts=[]
 for j in range(n*4):
  a=j*2*math.pi/(n*4);r=out if j%4 in [1,2] else root
  pts.append((r*math.cos(a),r*math.sin(a)))
 verts=[(*mm((x,y,z)),) for z in [-4,4] for x,y in pts];N=len(pts)
 faces=[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update();o=bpy.data.objects.new(name,mesh);bpy.context.collection.objects.link(o);o.location=mm(loc);o.data.materials.append(yellow);return o
assembly += [gear('94925 reference only',(-112,16,24))]
# Illustrative low-voltage cable routes (not exact routing, plugs or wire lengths)
def cable(name,points,color):
 cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=.0012;cu.bevel_resolution=3
 sp=cu.splines.new('POLY');sp.points.add(len(points)-1)
 for p,co in zip(sp.points,points):p.co=(*mm(co),1)
 ob=bpy.data.objects.new(name,cu);bpy.context.collection.objects.link(ob);ob.data.materials.append(color)
 return ob
cables=[
 cable('Candidate drive power path',[(-19,-29,32),(-30,-31,30),(-34,30,30),(-44,35,38)],red),
 cable('Candidate motor lead path',[(-56,35,42),(-60,28,42),(-63,22,42)],orange),
 cable('Candidate regulated 5V path',[(15,29,38),(33,29,38),(94,29,38),(103,29,48)],teal),
 cable('Candidate steering signal path',[(80,12,43),(89,12,43),(89,20,43),(103,20,48)],yellow)]
assembly+=cables
# Forward-facing lens orientation arrow, independent of body fit.
arrow=cable('Forward viewing direction (+X)',[(133,0,57),(145,0,57)],orange)
assembly.append(arrow)

# original assembly objects separated into useful Outliner collection
coll=bpy.data.collections.new('01 • Packaging study (original geometry)');scene.collection.children.link(coll)
for o in assembly:
 for c in list(o.users_collection):c.objects.unlink(o)
 coll.objects.link(o)
 for key,value in [('status','concept only; confirm actual fit'),('source','original envelope geometry')]:o[key]=value
# export GLB before setting floor/camera; select all assembly to avoid scenery
bpy.ops.object.select_all(action='DESELECT')
for o in assembly:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(CAD/'packaging-concept.glb'),export_format='GLB',use_selection=True)
# scenery
floor=mat('Studio floor',(.085,.105,.15),0,.68)
box('Studio platform',(0,0,-3),(1000,1000,4),floor,.2)
def aim(o,target):o.rotation_euler=(Vector(mm(target))-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=mm((340,-370,285)));camera=bpy.context.object;aim(camera,(0,0,30));camera.data.type='ORTHO';camera.data.ortho_scale=.39;scene.camera=camera
for loc,energy,sz in [((0,-260,300),4.5,.23),((-250,160,250),3,.22),((200,240,100),2,.16)]:
 bpy.ops.object.light_add(type='AREA',location=mm(loc));light=bpy.context.object;light.data.energy=energy;light.data.shape='DISK';light.data.size=sz;aim(light,(0,0,20))
scene.world.color=(.10,.10,.10)
scene.render.engine='CYCLES';scene.cycles.samples=48;scene.cycles.use_denoising=False;scene.render.threads_mode='FIXED';scene.render.threads=6
scene.render.resolution_x=1400;scene.render.resolution_y=920;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False
scene.render.filepath=str(MEDIA/'assembly.png')
bpy.ops.wm.save_as_mainfile(compress=True,filepath=str(CAD/'packaging-concept.blend'))
bpy.ops.render.render(write_still=True)
# exploded: lift electronic envelopes so assembly relationships are visible; not exact mating instructions
for i,c in enumerate(components):c['obj'].location.z+=(45+8*i)*.001
rail.location.z+=.035
adapter.location.z+=.04
servo_axis.location.z+=(45+8)*.001
servo_horn.location.z+=(45+8)*.001
camera_lens.location.z+=(45+8*3)*.001
camera_glass.location.z+=(45+8*3)*.001
arrow.location.z+=(45+8*3)*.001
for c in cables:c.hide_render=True

aim(camera,(0,0,58));camera.data.ortho_scale=.42;scene.render.filepath=str(MEDIA/'exploded.png')
bpy.ops.wm.save_as_mainfile(compress=True,filepath=str(CAD/'exploded-concept.blend'))
bpy.ops.render.render(write_still=True)
from itertools import combinations
collisions=[]
for a,b in combinations(components,2):
 if all(abs(a['loc'][i]-b['loc'][i]) < (a['dim'][i]+b['dim'][i])/2 for i in range(3)):collisions.append([a['name'],b['name']])
assert not collisions,collisions
report={'component_AABB_intersections':collisions,'scope':'concept, unmeasured reference layout, not original set CAD','version':bpy.app.version_string,'vehicle_envelope_mm':[300,130,80],
 'component_envelopes':[{k:v for k,v in c.items() if k not in ('obj','color')} for c in components],
 'reference_wheelbase_mm':192,'strap_tray_mm':[64,40,4],'pin_grid_mm':8,'nominal_hole_mm':4.8,'tray_nonmanifold_edges':bad,
 'servo_coupon_mm':[48,32,4],'servo_body_aperture_mm':[24.5,12.5],'servo_ear_slots_mm':[6,3.2],'servo_coupon_nonmanifold_edges':adapter_bad,'assembly_objects':len(assembly),'stl_triangles':len(rail.data.loop_triangles)}
(CAD/'geometry-report.json').write_text(json.dumps(report,indent=2))
