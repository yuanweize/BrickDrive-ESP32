// Original calibration part. Dimensions and STL units millimetres.
// This coupon measures the printer's actual hole sizes; it is not a chassis component.
$fn=80;
length=72; width=30; height=7; radius=3;
xs=[8,22,36,50,64];
pins=[4.6,4.8,5.0,5.2,5.4];
screws=[2.1,2.3,2.6,2.8,3.2];
module label(s,x,y) { translate([x,y,height-.45]) linear_extrude(.6) text(s,size=2.7,halign="center",valign="center",font="Liberation Sans:style=Bold"); }
difference() {
  hull() for(x=[radius,length-radius],y=[radius,width-radius]) translate([x,y,0]) cylinder(r=radius,h=height);
  for(i=[0:4]) {
    translate([xs[i],8,-1]) cylinder(d=pins[i],h=height+2);
    translate([xs[i],22,-1]) cylinder(d=screws[i],h=height+2);
    label(str(pins[i]),xs[i],13.5);
    label(str(screws[i]),xs[i],26.8);
  }
}
