"""Static Blender BVH audit for a locally supplied engineering assembly.
Usage: blender -b model.blend -P validate_scene.py -- --stock 'PRIVATE 42204 source model' --candidate-prefix 'Original cradle' --exclude 137,138,139 --output /tmp/fit.json
The external model is not included. Surface crossings cannot prove solid containment, fastener retention or dynamic clearance.
"""
import argparse
import json
import sys
from pathlib import Path
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--stock', required=True, help='Collection name of unmodified reference objects')
parser.add_argument('--candidate-prefix', required=True, action='append', help='Repeat for original candidate object name prefixes')
parser.add_argument('--exclude', default='', help='Comma-separated numeric source placement IDs explicitly omitted')
parser.add_argument('--output', required=True, type=Path)
parser.add_argument('--epsilon-mm', type=float, default=0.02)
parser.add_argument("--mm-per-unit",type=float,default=1000,help="Millimetres per Blender world coordinate unit; default 1000 for reference scene")
args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
if not 0 <= args.epsilon_mm <= 0.1:
    raise SystemExit('epsilon outside allowed 0–0.1 mm')
exclude = {int(x) for x in args.exclude.split(',') if x.strip()}
scale = args.mm_per_unit
if not 0 < scale <= 100000: raise SystemExit("Invalid unit conversion")
stock_collection = bpy.data.collections.get(args.stock)
if stock_collection is None:
    raise SystemExit('No matching stock collection')
stock = [o for o in stock_collection.all_objects if o.type=='MESH' and not (o.name.split()[0].isdigit() and int(o.name.split()[0]) in exclude)]
candidate = [o for o in bpy.data.objects if o.type in {'MESH','CURVE'} and any(o.name.startswith(p) for p in args.candidate_prefix)]
if not stock or not candidate:
    raise SystemExit('Stock or candidate selection was empty; no pass')
if set(stock) & set(candidate):
    raise SystemExit('Candidate and stock selections overlap')

def geometry(objects):
    vertices, faces, owners, names = [], [], [], []
    deps = bpy.context.evaluated_depsgraph_get()
    for ob in objects:
        evaluated=ob.evaluated_get(deps); mesh=evaluated.to_mesh()
        try:
            if not mesh.vertices: continue
            mesh.calc_loop_triangles()
            start=len(vertices); idx=len(names); names.append(ob.name)
            vertices.extend(tuple(x*scale for x in (evaluated.matrix_world @ v.co)) for v in mesh.vertices)
            for tri in mesh.loop_triangles:
                faces.append(tuple(start+i for i in tri.vertices)); owners.append(idx)
        finally: evaluated.to_mesh_clear()
    if not faces: raise RuntimeError('No triangles from object selection')
    return vertices,faces,owners,names

sv,sf,si,sn=geometry(stock); cv,cf,ci,cn=geometry(candidate)
stock_tree=BVHTree.FromPolygons(sv,sf,all_triangles=True,epsilon=args.epsilon_mm)
ct=BVHTree.FromPolygons(cv,cf,all_triangles=True,epsilon=args.epsilon_mm)
pairs=ct.overlap(stock_tree)
by_pair={}
for a,b in pairs:
    key=f'{cn[ci[a]]} :: {sn[si[b]]}'
    by_pair[key]=by_pair.get(key,0)+1
# This is sampled point-to-surface distance, not a guaranteed global minimum.
step=max(1,len(cv)//10000)
distance=[]
for v in cv[::step]:
    _,_,_,d=stock_tree.find_nearest(Vector(v))
    if d is not None:distance.append(d)
# Closed-volume assumptions are intentionally avoided for third-party open surfaces.
report={
    'status':'SURFACE_CLEAR_ONLY' if not pairs else 'INTERSECTION_REVIEW',
    'stock_mesh_objects':len(sn),'candidate_mesh_objects':len(cn),'omitted_source_ids':sorted(exclude),
    'stock_triangles':len(sf),'candidate_triangles':len(cf),'epsilon_mm':args.epsilon_mm,
    'triangle_crossing_pairs':len(pairs),'intersecting_object_pairs':by_pair,
    'sampled_candidate_vertices':len(distance),'minimum_sampled_point_to_surface_mm':min(distance) if distance else None,
    'not_verified':['solid containment','tolerance','insertion and retention','moving mechanism sweep','wire harness fit','physical assembly or strength']}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
