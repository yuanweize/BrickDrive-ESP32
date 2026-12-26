"""Original nominal routing study, millimetres. No third-party model. Blender -b -P harness_routes.py."""
import bpy, math, csv, json, os
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,c):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);return m
colors={'motor':(1,.27,.12),'control':(.15,.80,.85),'regulated':(.9,.67,.15),'ground':(.27,.34,.45),'board':(.16,.27,.34),'marker':(.85,.85,.85)}
mats={k:mat(k,v) for k,v in colors.items()}
def box(n,loc,dim,material):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(mats[material]);return o
def route(n,pts,kind,rad):
 cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=rad;cu.bevel_resolution=3
 sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,xyz in zip(sp.points,pts):p.co=(*xyz,1)
 obj=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(obj);obj.data.materials.append(mats[kind]);return sum(math.dist(a,b) for a,b in zip(pts,pts[1:]))
# Component proxies follow the mechanical agent's reviewed nominal centers/bounds, not vendor CAD.
box('MCU camera envelope [-32,0,75]',(-32,0,75),(15.75,64.8,26),'board')
box('DRV8874 module envelope',(10,1,59),(15.24,17.78,6.708),'board')
box('UBEC candidate envelope',(70,1,65),(32,19,7.4),'board')
box('450mAh pack and connector allowance',(88,0,49),(59,23,13),'board')
box('Elevated servo envelope proxy',(39.065,0,94),(23,11.5,24),'board')
box('Tentative service junction (not mounted)',(102,-25,64),(9,9,7),'marker')
box('M-format motor proxy',(-62.935,0,21.799),(48,23.6,23.2),'board')
# Origin/axle guide only; chassis geometry deliberately absent.
box('front axle datum X=-80.935',(-80.935,0,5),(1,104,1),'marker')
box('rear axle datum X=79.065',(79.065,0,5),(1,96,1),'marker')
# Provisional connector exits, not actual pad coordinates or clearance-certified paths.
routes=[
 ('H2 motor paired 20AWG', [(-65,-12,22),(-65,-21,34),(-55,-21,49),(-35,-21,52),(6,-21,52),(6,-8,59)],'motor',1.8,2,'20'),
 ('H3 driver logic bundle', [(-24,-21,75),(-16,-21,75),(-16,-17,67),(14,-17,67),(14,-8,59)],'control',2.2,6,'26'),
 ('H5 UBEC to MCU 5V', [(70,11,65),(70,23,70),(15,23,70),(-20,23,74),(-24,23,75)],'regulated',1.5,2,'22'),
 ('H1A pack feed to tentative protection junction', [(117.5,0,49),(122,-15,49),(110,-25,64),(102,-25,64)],'motor',1.8,2,'20'),
 ('H1B distribution to driver power', [(102,-25,64),(65,-25,57),(10,-25,57),(10,-8,59)],'motor',1.8,2,'20'),
 ('H1C distribution to UBEC input', [(102,-25,64),(91,-20,68),(86,-9,66)],'motor',1.8,2,'20'),
 ('H4 servo 5V/GND and signal bundle planning', [(70,11,65),(70,25,76),(42,25,100),(39,7,100)],'regulated',1.8,3,'22'),
 ('H6 pack ADC sense pair to MCU', [(102,-25,64),(70,-31,68),(20,-34,73),(-20,-35,73),(-24,-30,73)],'control',1.2,2,'26'),
]
boxes={'MCU':((-32,0,75),(15.75,64.8,26)),'driver':((10,1,59),(15.24,17.78,6.708)),'regulator':((70,1,65),(32,19,7.4)),'battery':((88,0,49),(59,23,13)),'servo':((39.065,0,94),(23,11.5,24)),'motor':((-62.935,0,21.799),(48,23.6,23.2))}
allowed=[{'motor','driver'},{'MCU','driver'},{'regulator','MCU'},{'battery'},{'driver'},{'regulator'},{'regulator','servo'},{'MCU'}]
rows=[]
for i,(n,pts,kind,r,conductors,awg) in enumerate(routes):
 for name,(center,dim) in boxes.items():
  if name in allowed[i]:continue
  for a,b in zip(pts,pts[1:]):
   for j in range(101):
    q=[a[k]+(b[k]-a[k])*j/100 for k in range(3)]
    d=math.sqrt(sum(max(0,abs(q[k]-center[k])-dim[k]/2)**2 for k in range(3)))
    assert d>=r,(n,name,q,d)
 L=route(n,pts,kind,r)
 allowance=math.ceil((L+50)/10)*10
 rows.append(dict(harness=n,nominal_route_mm=round(L,1),planning_cut_mm_per_conductor=allowance,conductors=conductors,awg=awg,status='Provisional; verify with string on real chassis'))
# All route cuts are planning allowances; protection junction and servo termination remain unresolved.

with open(out/'harness-routes.csv','w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(out/'harness-study.json').write_text(json.dumps({'scope':'Nominal route, no retained-stock mesh clearance verification; actual pad coordinates unknown; battery/servo envelopes shown; terminal locations and route fit provisional','units':'mm','nonendpoint_proxy_route_intersections':0,'clearance_test':'101 samples per route segment, radius included, other component proxies only; not retained stock','rows':rows},indent=2))
# Original .blend scene coordinates are millimetres; use unit scale for display.
bpy.context.scene.unit_settings.system='METRIC';bpy.context.scene.unit_settings.scale_length=.001
for o in bpy.context.scene.objects:o.select_set(False)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'harness-concept.blend'))
# Export glTF in actual metres using explicit object-scale conversion on a duplicate scene.
for o in bpy.context.scene.objects:
 o.location*=.001;o.scale*=.001
bpy.ops.export_scene.gltf(filepath=str(out/'harness-concept.glb'),export_format='GLB')
print('Harness routes:',[(r['harness'],r['nominal_route_mm'],r['planning_cut_mm_per_conductor']) for r in rows])
