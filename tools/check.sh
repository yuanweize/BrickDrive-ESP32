#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=$(mktemp -d)
trap 'rm -rf "$OUT"' EXIT
c++ -std=c++17 -Wall -Wextra -Werror -I firmware/include tests/safety.cpp -o "$OUT/safety"
"$OUT/safety"
c++ -std=c++17 -Wall -Wextra -Werror -I firmware/include tests/pins.cpp -o "$OUT/pins"
"$OUT/pins"
python3 tests/simulator.py
node --check web/app.js
python3 tools/arm_workspace.py >/dev/null
python3 - <<'PY'
import csv,json,pathlib
rows=list(csv.DictReader(open('hardware/BOM.csv',encoding='utf-8')))
assert sum(int(x['low_cny']) for x in rows)==196
assert sum(int(x['high_cny']) for x in rows)==360
r=json.load(open('mechanical/cad/geometry-report.json'))
assert r['vehicle_envelope_mm']==[300,130,80]
assert r['tray_nonmanifold_edges']==0 and r['servo_coupon_nonmanifold_edges']==0 and not r['component_AABB_intersections']
assert pathlib.Path('mechanical/cad/packaging-concept.glb').read_bytes()[:4]==b'glTF'
print('BOM arithmetic and exported CAD report/GLB header checks PASS')
PY
