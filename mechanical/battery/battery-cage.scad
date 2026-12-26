// Original removable 450mAh pack cage. Units mm. No pouch compression or screws into the cell.
// Side-specific cage, nominal original plate 8mm stud grid. Print stud-fit and screw-pilot coupons first.
$fn=64;
side=1; part="rail"; stud_socket_d=5.2; pilot_d=1.6; keeper_clearance_d=2.2;
module cb(p,d){translate(p)cube(d,center=true);}
module cz(p,d,h){translate(p)cylinder(d=d,h=h,center=true);}
module rail(s){difference(){union(){
 cb([79.065,s*20,43],[47,8,5.4]);
 for(x=[64,96])cb([x,s*16.5,50.65],[7,6,11.7]);
 for(x=[57.5,102.5])cb([x,s*14,46],[1.5,6,7]);
 }
 for(x=[59.065,67.065,75.065,83.065,91.065,99.065])cz([x,s*20,40.5],stud_socket_d,3.8);
 for(x=[64,96])cz([x,s*16.5,55.0],pilot_d,3.2);
}}
module keeper(s){difference(){cb([64,s*16.5,57.4],[7,12,1.8]);cz([64,s*16.5,57.4],keeper_clearance_d,4);}}
if(part=="rail")rail(side);
else if(part=="keeper")keeper(side);
