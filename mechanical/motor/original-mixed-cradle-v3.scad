// Original BrickDrive reversible motor cradle, mm. Static CAD fit candidate only.
// Local build origin matches exact geometry after translation to positive XYZ.
// Dimensions: 53 mm rails, 1.5 mm annular walls, 5 mm bores, 8 mm slats.
$fn=64;
module cube_c(p,d){translate(p) cube(d,center=true);}
module bore_y(p,d,l){translate(p) rotate([90,0,0]) cylinder(d=d,h=l,center=true);}
module bore_z(p,d,l){translate(p) cylinder(d=d,h=l,center=true);}
module cradle(){
 difference(){
  union(){
   for(s=[-1,1]){
    cube_c([-64.935,s*16.5,13.8],[53,6,7]);
    bore_y([-88.935,s*16.5,13.8],8,6);
   }
   for(x=[-76.935,-52.935]){
    cube_c([x,0,8.75],[8,33,2.5]);
    for(s=[-1,1])cube_c([x,s*16.5,10.6],[8,6,3.8]);
   }
   for(x=[-80.935,-64.935]){
    cube_c([x,-22.2,20],[8,12,3.8]);
    cube_c([x,-16.5,18.3],[8,6,3]);
   }
  }
  for(y=[-16.5,16.5])bore_y([-88.935,y,13.8],5,12);
  for(x=[-80.935,-64.935])bore_z([x,-24,20],5,8);
  for(x=[-76.935,-52.935],y=[-12.8,12.8])cube_c([x,y,8.75],[4.5,1.4,8]);
 }
}
translate([92.935,28.2,-7.5]) cradle();
