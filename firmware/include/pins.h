#pragma once
namespace brickdrive {
constexpr int DriveEN=21,DrivePH=42,Sleep=40,Fault=39,Servo=41,Pack=1,ReservedBoardLED=2;
constexpr int CamSDA=4,CamSCL=5,CamVSYNC=6,CamHREF=7,CamXCLK=15,CamPCLK=13;
constexpr int CamD0=11,CamD1=9,CamD2=8,CamD3=10,CamD4=12,CamD5=18,CamD6=17,CamD7=16;
// GPIO2 is reserved onboard LED; not current sensing.
// Arduino S3 LEDC: paired channels use the same timer. Camera config reserves timer0/channel0; S3 LCD_CAM generates XCLK.
constexpr int DriveChannel=2,ServoChannel=4;
}
