// Original dimension envelope, not vendor CAD. Millimetres. No exact pad or lead model.
// Select AYAA packaging inquiry or Enepower alternate, never install both.
variant="AYAA";
show_lead_clearance=true;
board=variant=="AYAA"?[33.5,16,3]:[54,12,3];
color([0.14,0.44,0.32])cube(board,center=true);
if(show_lead_clearance) color([0.9,0.5,0.15,0.25])for(s=[-1,1])translate([s*(board[0]/2+2.5),0,0])cube([5,board[1],board[2]],center=true);
