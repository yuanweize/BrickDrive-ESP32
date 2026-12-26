"""Independent 0.25 mm sampled pairwise routing check. Geometry candidates only; not a clearance certificate."""
import argparse, itertools, json, math
import numpy as np
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');a=p.parse_args();rows=json.load(open(a.source))['results']
def sample(path):
 return np.array([tuple(x[k]+(y[k]-x[k])*i/n for k in range(3)) for x,y in zip(path,path[1:]) for n in [max(1,int(math.dist(x,y)/.25)+1)] for i in range(n+1)])
checks=[]
for x,y in itertools.combinations(rows,2):
 if 'path_mm' not in x or 'path_mm' not in y:continue
 d=float(np.linalg.norm(sample(x['path_mm'])[:,None,:]-sample(y['path_mm'])[None,:,:],axis=2).min());req=x['wire_bundle_radius_mm']+y['wire_bundle_radius_mm']+.5
 shared={x['name'],y['name']}=={'5v','common_ground'} and d<.01
 checks.append(dict(routes=[x['name'],y['name']],sampled_distance_mm=round(d,3),target_mm=round(req,3),status='SHARED_JUNCTION_ONLY_REVIEW_REQUIRED' if shared else 'SAMPLED_SEPARATED' if d>=req else 'HOLD'))
json.dump({'sample_step_mm':.25,'scope':'Sampled straight centerline segments only; shared ground junction needs retention and insulation; no known connector/physical installation proof','checks':checks},open(a.output,'w'),indent=2)
print(len(checks),'pairs;',sum(x['status']=='SAMPLED_SEPARATED' for x in checks),'separated;',sum(x['status']=='HOLD' for x in checks),'unplanned proximity')
