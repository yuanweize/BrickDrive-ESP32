"""Check binary or ASCII millimetre STL topology. Not a print-strength certificate."""
import argparse
import collections
import json
import math
import re
import struct
from pathlib import Path


def inspect(path):
    data=Path(path).read_bytes()
    count=struct.unpack_from('<I',data,80)[0] if len(data)>=84 else 0
    if count and len(data)==84+50*count:
        triangles=[[tuple(vals[j:j+3]) for j in (3,6,9)] for i in range(count) for vals in [struct.unpack_from('<12fH',data,84+50*i)]]
    else:
        pts=[tuple(float(x) for x in v) for v in re.findall(rb'(?m)^\s*vertex\s+([-+.eE0-9]+)\s+([-+.eE0-9]+)\s+([-+.eE0-9]+)',data)]
        if not pts or len(pts)%3: raise ValueError(f'{path}: invalid/empty STL')
        triangles=[pts[i:i+3] for i in range(0,len(pts),3)];count=len(triangles)
    vertices=[]; index={}; faces=[]; edges=collections.defaultdict(list); neighbors=collections.defaultdict(set)
    volume=0.; degenerate=0; min_area=math.inf
    def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    def sub(a,b):return tuple(x-y for x,y in zip(a,b))
    for pts in triangles:
        if not all(math.isfinite(x) for p in pts for x in p):raise ValueError('Non-finite STL point')
        ix=[]
        for p in pts:
            # Float32 vertices from the exporter can differ by tiny rounding.
            key=tuple(round(x,5) for x in p)
            if key not in index:index[key]=len(vertices);vertices.append(key)
            ix.append(index[key])
        a,b,c=pts; n=cross(sub(b,a),sub(c,a)); area=.5*math.sqrt(sum(x*x for x in n));min_area=min(area,min_area)
        if area<1e-8 or len(set(ix))!=3:degenerate+=1
        volume+=sum(x*y for x,y in zip(a,cross(b,c)))/6
        faces.append(ix)
        for u,v in [(ix[0],ix[1]),(ix[1],ix[2]),(ix[2],ix[0])]:
            ordered=(min(u,v),max(u,v)); edges[ordered].append(1 if u<v else -1);neighbors[u].add(v);neighbors[v].add(u)
    missing=sum(len(v)==1 for v in edges.values()); nonmanifold=sum(len(v)>2 for v in edges.values()); winding=sum(len(v)==2 and sum(v)!=0 for v in edges.values())
    visited=set(); components=0
    for v in range(len(vertices)):
        if v in visited:continue
        components+=1;todo=[v];visited.add(v)
        while todo:
            x=todo.pop()
            for k in neighbors[x]-visited:visited.add(k);todo.append(k)
    lo=[min(p[i] for p in vertices) for i in range(3)];hi=[max(p[i] for p in vertices) for i in range(3)]
    return {'file':Path(path).name,'triangles':count,'unique_vertices':len(vertices),'bounds_mm':[lo,hi],'extent_mm':[round(y-x,5) for x,y in zip(lo,hi)],'watertight':missing==nonmanifold==0,'boundary_edges':missing,'nonmanifold_edges':nonmanifold,'winding_conflicts':winding,'connected_components':components,'degenerate_faces':degenerate,'smallest_triangle_area_mm2':min_area,'signed_volume_mm3':volume,'pass_topology':missing==nonmanifold==winding==degenerate==0 and components==1 and volume>0}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('files',nargs='+');p.add_argument('--output',type=Path);a=p.parse_args();rows=[inspect(x) for x in a.files];s=json.dumps(rows,indent=2)+'\n';print(s,end='')
    if a.output:a.output.write_text(s)
    raise SystemExit(0 if all(r['pass_topology'] for r in rows) else 1)
