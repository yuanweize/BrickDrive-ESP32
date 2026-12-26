#include "pins.h"
#include <cassert>
#include <set>
#include <cstdio>
using namespace brickdrive;
int main(){
 int pins[]={DriveEN,DrivePH,Sleep,Fault,Servo,Pack,ReservedBoardLED,CamSDA,CamSCL,CamVSYNC,CamHREF,CamXCLK,CamPCLK,CamD0,CamD1,CamD2,CamD3,CamD4,CamD5,CamD6,CamD7};
 std::set<int> seen;for(int p:pins){assert(seen.insert(p).second);assert(p!=0&&p!=3&&p!=19&&p!=20&&p!=35&&p!=36&&p!=37&&p!=45&&p!=46);}
 assert(DriveChannel/2!=ServoChannel/2&&DriveChannel/2!=0&&ServoChannel/2!=0);
 puts("pin assignment and LEDC timer separation PASS");
}
