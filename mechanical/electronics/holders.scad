// Original BrickDrive module fit coupons, dimensions in millimetres. NOT a final chassis mount.
// Change part and measured dimensions before final fit. All parts print flat, without supports.
part = "driver"; // [driver,regulator,camera,wire_clip]
board_l = 0;      // override default with measured board length
board_w = 0;      // override default with measured board width
board_h = 0;      // override default with maximum underside clearance needed
clearance=0.6;    // coupon: total extra clearance each dimension
wall=2.2; base=2.8; edge_lip=1.2; tie_w=3.0; $fn=48;
// Model open-ended tray/saddle. Opposing edge pads only; no hole coordinates invented.
// Strap apertures outside PCB edge; don't put a strap over components, pads, or antenna.
module saddle(L,W,stand){
  X=L+clearance;Y=W+clearance; shelf=2.2; tab=9; 
  assert(L>=12 && W>=12 && stand>=3);
  difference(){
    union(){
      translate([-tab,-wall-4,0]) cube([X+2*tab,Y+2*wall+8,base]);
      for(y=[-wall,Y]){
       translate([0,y,base]) cube([X,wall,stand+edge_lip]);
      }
      translate([0,0,base]) cube([X,shelf,stand]);
      translate([0,Y-shelf,base]) cube([X,shelf,stand]);
    }
    // Removable Technic fastening holes only reference dimensions; validate anchor and fit.
    for(x=[-4.5,X+4.5]) for(y=[(Y/2)-4,(Y/2)+4])
       translate([x,y,-0.5]) cylinder(h=base+1,d=4.8);
    // Outer strain-retention tie slots; pass ties around support structure, not PCB electronics.
    for(x=[X*.25,X*.75]) for(y=[-wall-2.7,Y+wall+.2])
       translate([x-3.5,y,-.5]) cube([7,tie_w,base+1]);
    // Vent window under board, preserves two side ledges and attachment tabs.
    translate([2.5,4,-.5]) cube([X-5,Y-8,base+1]);
  }
}
module wire_clip(){
 difference(){
  union(){cube([16,14,2.8]);translate([3,5,2.8]) cube([10,4,8]);}
  translate([8,7,-.5]) cylinder(h=12,d=4.8);
  translate([1,1,-.5]) cube([14,2.5,4]);
  translate([1,10.5,-.5]) cube([14,2.5,4]);
 }
}
L=board_l>0?board_l:part=="driver"?17.78:part=="regulator"?32:64.8;
W=board_w>0?board_w:part=="driver"?15.24:part=="regulator"?19:26;
H=board_h>0?board_h:part=="camera"?5:3;
if(part=="wire_clip")wire_clip();else if(part=="edge_clip")edge_clip();else saddle(L,W,H);

// A slim local edge clip is a separate geometry probe. Fit on measured PCB at edge only.
// It has no chassis anchor by itself; map an independently restrained strap or bracket.
module edge_clip(){
 difference(){
  union(){cube([8,5.2,2]);translate([0,2.7,1.8])cube([8,.8,2]);}
  translate([1,.6,-.5])cube([6,1.5,3]);
 }
}
