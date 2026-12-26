#include <Arduino.h>
#include <cerrno>
#include <WiFi.h>
#include <WebServer.h>
#include <esp_system.h>
#include <esp_camera.h>
#include <esp_task_wdt.h>
#include "pins.h"
#include "safety.h"
#if __has_include("config.local.h")
#include "config.local.h"
#else
#include "config.example.h"
#endif
#include "web_embedded.h"
using namespace brickdrive;
WebServer server(80); Safety safety; portMUX_TYPE mux=portMUX_INITIALIZER_UNLOCKED;
String token; uint32_t packMV=0; bool driverFault=false;
String randomHex(){char b[17];snprintf(b,sizeof b,"%08lx%08lx",(unsigned long)esp_random(),(unsigned long)esp_random());return b;}
bool cameraReady=false; bool actuatorInitOK=false;
WebServer cameraServer(81);
void motor(int duty){
 static bool reverse=false;bool next=duty<0;
 if(duty==0){ledcWrite(DriveChannel,0);return;}
 if(next!=reverse){ledcWrite(DriveChannel,0);digitalWrite(DrivePH,next);reverse=next;}
 ledcWrite(DriveChannel,abs(duty)*255/100);
}
void servo(int steer){
 int us=BRICKDRIVE_SERVO_CENTER_US+(steer>=0?steer*(BRICKDRIVE_SERVO_MAX_US-BRICKDRIVE_SERVO_CENTER_US)/100:steer*(BRICKDRIVE_SERVO_CENTER_US-BRICKDRIVE_SERVO_MIN_US)/100);
 ledcWrite(ServoChannel,(uint32_t)us*16384/20000);
}
void cameraWorker(void*){
 camera_config_t c={};c.ledc_channel=LEDC_CHANNEL_0;c.ledc_timer=LEDC_TIMER_0;
 c.pin_d0=CamD0;c.pin_d1=CamD1;c.pin_d2=CamD2;c.pin_d3=CamD3;c.pin_d4=CamD4;c.pin_d5=CamD5;c.pin_d6=CamD6;c.pin_d7=CamD7;
 c.pin_xclk=CamXCLK;c.pin_pclk=CamPCLK;c.pin_vsync=CamVSYNC;c.pin_href=CamHREF;c.pin_sccb_sda=CamSDA;c.pin_sccb_scl=CamSCL;c.pin_pwdn=-1;c.pin_reset=-1;
 c.xclk_freq_hz=20000000;c.pixel_format=PIXFORMAT_JPEG;c.frame_size=FRAMESIZE_QVGA;c.jpeg_quality=14;c.fb_count=1;c.fb_location=CAMERA_FB_IN_PSRAM;c.grab_mode=CAMERA_GRAB_WHEN_EMPTY;
 bool ok=psramFound()&&esp_camera_init(&c)==ESP_OK;portENTER_CRITICAL(&mux);cameraReady=ok;portEXIT_CRITICAL(&mux);
 if(!ok){vTaskDelete(nullptr);return;}
 cameraServer.on("/frame",HTTP_GET,[]{
  if(cameraServer.hostHeader()!="192.168.4.1:81"){cameraServer.send(403,"text/plain","Local camera only");return;}
  camera_fb_t *frame=esp_camera_fb_get();if(!frame){cameraServer.send(503,"text/plain","Camera unavailable");return;}
  cameraServer.sendHeader("Cache-Control","no-store");cameraServer.sendHeader("Cross-Origin-Resource-Policy","same-site");
  cameraServer.setContentLength(frame->len);cameraServer.send(200,"image/jpeg","");
  cameraServer.client().write(frame->buf,frame->len);esp_camera_fb_return(frame);
 });
 cameraServer.begin();for(;;){cameraServer.handleClient();vTaskDelay(pdMS_TO_TICKS(5));}
}
void actuator(void*){
 uint32_t measured=0;unsigned n=0;bool faultLatched=false;TickType_t wake=xTaskGetTickCount();
 if(esp_task_wdt_add(nullptr)!=ESP_OK){digitalWrite(Sleep,LOW);portENTER_CRITICAL(&mux);actuatorInitOK=false;portEXIT_CRITICAL(&mux);vTaskDelete(nullptr);return;}
 for(;;){esp_task_wdt_reset();uint32_t m=analogReadMilliVolts(Pack)*BRICKDRIVE_ADC_SCALE_MILLI/1000;measured=n?(measured*7+m)/8:m;n++; bool f=digitalRead(Fault)==LOW;if(f)faultLatched=true;
  bool valid=actuatorInitOK && BRICKDRIVE_BATTERY_CALIBRATED && BRICKDRIVE_STEERING_VALIDATED && BRICKDRIVE_DRIVE_VALIDATED && n>=8 && measured>=BRICKDRIVE_LOW_MV && measured<=8500 && m>=BRICKDRIVE_LOW_MV && m<=8500;
  portENTER_CRITICAL(&mux); packMV=measured;driverFault=faultLatched;safety.conditions(valid,faultLatched);Output o=safety.tick(millis());portEXIT_CRITICAL(&mux);
  if(!o.enabled){digitalWrite(Sleep,LOW);motor(0);if(BRICKDRIVE_STEERING_VALIDATED)servo(0);else ledcWrite(ServoChannel,0);}else{motor(o.drive);servo(o.steer);digitalWrite(Sleep,HIGH);}
  vTaskDelayUntil(&wake,pdMS_TO_TICKS(10));
 }
}
bool originOK(){String host=server.hostHeader();if(host!="192.168.4.1" && host!="192.168.4.1:80")return false; return server.header("Origin")=="http://"+host;}
void sendJSON(int status,const String&s){server.sendHeader("Cache-Control","no-store");server.sendHeader("X-Content-Type-Options","nosniff");server.send(status,"application/json",s);}
bool parseNumber(const String &s,long &out){if(s.length()==0||s.length()>11)return false; char* e=nullptr; errno=0;long x=strtol(s.c_str(),&e,10);if(errno==ERANGE||!e||*e!='\0')return false;out=x;return true;}
void status(){portENTER_CRITICAL(&mux);bool a=safety.armed,r=safety.ready,f=safety.fault;bool cam=cameraReady,init=actuatorInitOK;int d=safety.actual,st=safety.steering;uint32_t m=packMV;portEXIT_CRITICAL(&mux);String j="{\"mode\":\"hardware\",\"armed\":"+String(a?"true":"false")+",\"ready\":"+String(r&&!f?"true":"false")+",\"fault\":\""+String(f?"driver-fault":!init?"actuator-init":!BRICKDRIVE_BATTERY_CALIBRATED||!BRICKDRIVE_STEERING_VALIDATED||!BRICKDRIVE_DRIVE_VALIDATED?"commissioning-lock":!r?"battery-check":"")+"\",\"throttle\":"+String(d)+",\"steer\":"+String(st)+",\"battery_mv\":"+(BRICKDRIVE_BATTERY_CALIBRATED?String(m):"null")+",\"camera\":"+String(cam?"true":"false")+"}";sendJSON(200,j);}
void setup(){pinMode(Sleep,OUTPUT);digitalWrite(Sleep,LOW);pinMode(Fault,INPUT_PULLUP);for(auto p:{DriveEN,DrivePH,Servo}){pinMode(p,OUTPUT);digitalWrite(p,LOW);}Serial.begin(115200);
 analogReadResolution(12);analogSetPinAttenuation(Pack,ADC_11db);
 bool pwmOK=ledcSetup(DriveChannel,15000,8)>0;ledcAttachPin(DriveEN,DriveChannel);ledcWrite(DriveChannel,0);
 pwmOK=(ledcSetup(ServoChannel,50,14)>0)&&pwmOK;ledcAttachPin(Servo,ServoChannel);ledcWrite(ServoChannel,0);
 actuatorInitOK=pwmOK&&esp_task_wdt_init(2,true)==ESP_OK;
 if(actuatorInitOK&&xTaskCreate(actuator,"actuator",4096,nullptr,4,nullptr)!=pdPASS)actuatorInitOK=false;
 WiFi.mode(WIFI_AP);String password=BRICKDRIVE_AP_PASSWORD;if(password.length()<8)password=randomHex(); WiFi.softAP(BRICKDRIVE_AP_SSID,password.c_str(),1,0,1);Serial.printf("AP: %s pass: %s IP: %s\n",BRICKDRIVE_AP_SSID,password.c_str(),WiFi.softAPIP().toString().c_str());
 const char* hdrs[]={"Origin"};server.collectHeaders(hdrs,1);
 server.on("/",HTTP_GET,[]{server.sendHeader("Cache-Control","no-store");server.send_P(200,"text/html; charset=utf-8",WEB_UI);});
 server.on("/api/status",HTTP_GET,status);
 server.on("/api/session",HTTP_POST,[]{if(!originOK()){sendJSON(403,"{}");return;}portENTER_CRITICAL(&mux);safety.resetSession();portEXIT_CRITICAL(&mux);token=randomHex();sendJSON(200,"{\"token\":\""+token+"\"}");});
 server.on("/api/control",HTTP_POST,[]{if(!originOK()||token.isEmpty()||server.arg("token")!=token){sendJSON(403,"{}");return;}long seq,t,st,a,h,e;if(!parseNumber(server.arg("seq"),seq)||!parseNumber(server.arg("throttle"),t)||!parseNumber(server.arg("steer"),st)||!parseNumber(server.arg("arm"),a)||!parseNumber(server.arg("held"),h)||!parseNumber(server.arg("engage"),e)||seq<1||(e!=0&&e!=1)||t< -100||t>100||st< -100||st>100||(a!=0&&a!=1)||(h!=0&&h!=1)){sendJSON(400,"{}");return;}portENTER_CRITICAL(&mux);bool ok=safety.accept({(uint32_t)seq,(int)t,(int)st,a!=0,h!=0,e!=0},millis());portEXIT_CRITICAL(&mux);sendJSON(ok?200:409,ok?"{\"ok\":true}":"{\"ok\":false}");});
 server.onNotFound([]{server.send(404,"text/plain","Not found");});server.begin();xTaskCreate(cameraWorker,"camera",8192,nullptr,1,nullptr);}
void loop(){server.handleClient();delay(1);}
