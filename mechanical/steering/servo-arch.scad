// Original removable internal EMAX steering mount. Nominal mm coordinates.
// Retains both original seat panels and original 0100 carrier beam; 2L pins insert from front.
$fn=64; pin_bore=5; ear_hole=2.2;
module cb(p,d){translate(p)cube(d,center=true);}
module cx(p,d,h){translate(p)rotate([0,90,0])cylinder(d=d,h=h,center=true);}
difference(){union(){
 for(z=[29.8,45.8]){cb([15.065,0,z],[7.9,15,3.8]);cx([15.065,0,z],8,7.9);}
 for(s=[-1,1])cb([15.065,s*6,37.8],[7.9,3.8,18]);
 cb([15.065,0,49.5],[7.9,6,8]);
 cb([28.5,0,52.2],[29,6,3.6]);
 cb([41,-7,52.2],[4,32,3.6]);
 for(y=[-20.85,8.0])cb([41.6,y,45.0],[3.5,3.8,15.0]);
 for(y=[-20.85,7.5])cb([41.6,y,37.8],[3.5,4,7]);
 }
 for(z=[29.8,45.8])cx([15.065,0,z],pin_bore,12);
 for(y=[-20.85,6.75])cx([41.6,y,37.8],ear_hole,8);
}
