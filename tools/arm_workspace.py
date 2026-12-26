#!/usr/bin/env python3
"""Independent static forward-arm design arithmetic; never drives hardware."""
import argparse
import json
import math

BASE_X, BASE_Z = -166.0, 46.0
L1, L2 = 50.0, 56.0
FRONT_AXLE_X, REAR_AXLE_X = -80.94, 79.06
FRONT_NOSE_X = -148.81

def forward_wrist(shoulder, elbow, yaw=0.0):
    a,b,y = map(math.radians,(shoulder,elbow,yaw))
    reach = L1*math.cos(a)+L2*math.cos(a+b)
    return (BASE_X-reach*math.cos(y),reach*math.sin(y),
            BASE_Z+L1*math.sin(a)+L2*math.sin(a+b))

def inverse_wrist(x,z):
    reach = BASE_X-x
    height = z-BASE_Z
    c = (reach**2+height**2-L1**2-L2**2)/(2*L1*L2)
    if not -1 <= c <= 1:
        raise ValueError("outside ideal two-link reach, before mechanical limits")
    b=-math.acos(c)
    a=math.atan2(height,reach)-math.atan2(L2*math.sin(b), L1+L2*math.cos(b))
    return math.degrees(a),math.degrees(b)

def arm_cg_pick_g():
    # Design study mass assumptions, not measured hardware.
    points=[(10,-146),(13.4,-166),(13.4,-166),(6,-183.9254175),
            (13.4,-201.8508349),(5,-212.4254175),(13.4,-223),(3,-223)]
    m=sum(a for a,_ in points)
    return m, sum(a*b for a,b in points)/m

def tip_margin(car_g, car_cg_x, payload_g, payload_x=-223.0):
    m,x=arm_cg_pick_g()
    cg=(car_g*car_cg_x+m*x+payload_g*payload_x)/(car_g+m+payload_g)
    return cg-FRONT_AXLE_X

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--car-g',type=float,default=300)
    p.add_argument('--car-cg-x',type=float,default=-35)
    p.add_argument('--payload-g',type=float,default=30)
    a=p.parse_args()
    if not (a.car_g>0 and FRONT_AXLE_X<=a.car_cg_x<=REAR_AXLE_X and a.payload_g>=0):
        p.error('positive mass and car centre of gravity between axle centres required')
    sh,el=inverse_wrist(-223,29)
    w=forward_wrist(sh,el)
    assert math.dist(w,(-223,0,29))<1e-8
    print(json.dumps({'scope':'static geometry and assumed mass only; no servo control, collision or stability certification',
          'wrist_mm':w,'ground_pick_target_mm':[-223,0,9],
          'beyond_nose_mm':FRONT_NOSE_X-w[0],
          'shoulder_deg':sh,'elbow_deg':el,'arm_estimated_mass_g':arm_cg_pick_g()[0],
          'arm_estimated_cg_x_mm':arm_cg_pick_g()[1],
          'static_front_tip_margin_mm':tip_margin(a.car_g,a.car_cg_x,a.payload_g),
          'car_mass_g_assumed':a.car_g,'car_cg_x_mm_assumed':a.car_cg_x,
          'payload_g_assumed':a.payload_g},indent=2))
if __name__=='__main__':main()
