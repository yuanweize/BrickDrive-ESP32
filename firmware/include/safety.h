#pragma once
#include <stdint.h>
#include <stdlib.h>
namespace brickdrive {
constexpr uint32_t TimeoutMs=200;
struct Command { uint32_t seq; int throttle, steer; bool arm, held, engage=false; };
struct Output { int drive=0, steer=0; bool enabled=false; };
struct Safety {
 bool armed=false, ready=false, fault=false, seen=false; uint32_t seq=0, last=0; int requested=0, steering=0, actual=0;
 void stop(){armed=false; requested=steering=actual=0;}
 void resetSession(){stop();seen=false;seq=0;}
 void conditions(bool r,bool f){ready=r; fault=f; if(!r||f)stop();}
 bool accept(Command c,uint32_t now){
  if(armed&&uint32_t(now-last)>=TimeoutMs)stop();
  if(c.throttle < -100 || c.throttle > 100 || c.steer < -100 || c.steer > 100) return false;
  if(seen && c.seq<=seq) return false;
  seen=true;seq=c.seq;
  if(!c.arm){stop();return true;}
  if(!ready||fault){stop();return false;}
  if(!armed){if(!c.engage||c.held||c.throttle||c.steer)return false;armed=true;last=now;return true;}
  if(c.engage)return false;
  last=now;
  if(!c.held){requested=steering=actual=0;return true;}
  requested=c.throttle;steering=c.steer;return true;
 }
 Output tick(uint32_t now){
  if(!ready||fault||(armed&&uint32_t(now-last)>=TimeoutMs))stop();
  if(!armed)return {};
  // 4% per 10 ms (~250 ms full scale); reverse must cross zero first.
  int dst=requested;if((actual>0&&dst<0)||(actual<0&&dst>0))dst=0;
  int delta=dst-actual;if(delta>4)delta=4;if(delta<-4)delta=-4;actual+=delta;
  return {actual,steering,true};
 }
};
}
