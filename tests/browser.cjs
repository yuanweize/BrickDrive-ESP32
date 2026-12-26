const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {spawn}=require('node:child_process');
const server=spawn('python3',['tools/simulator.py'],{stdio:'ignore'});
process.on('exit',()=>server.kill());
const base='http://127.0.0.1:8080';
async function until(fn){for(let i=0;i<60;i++){let x=await fn();if(x)return x;await new Promise(r=>setTimeout(r,25))}throw Error('condition timed out')}
async function status(p){return p.evaluate(()=>fetch('/api/status').then(r=>r.json()))}
(async()=>{
 await until(async()=>{if(server.exitCode!==null)throw Error('simulator failed to start');try{return (await fetch(base+'/api/status')).ok}catch{return false}});
 const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,headless:true,args:['--no-sandbox']});
 try{
 for(const [name,width,height] of [['portrait',390,844],['landscape',844,390]]){
  const p=await b.newPage({viewport:{width,height},isMobile:true,hasTouch:true,deviceScaleFactor:2});
  const errors=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.goto(base);await p.locator('#arm:not([disabled])').waitFor();
  assert.match(await p.locator('#notice').innerText(),/SIMULATION/);
  await p.locator('#cameraToggle').click();await p.locator('#frame:not([hidden])').waitFor();
  assert.match(await p.locator('#cameraNote').innerText(),/SIMULATED FEED/);
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'horizontal overflow '+name);
  assert(await p.evaluate(()=>document.documentElement.scrollHeight<=innerHeight+2),'vertical overflow '+name);
  await p.screenshot({path:'/tmp/brickdrive-'+name+'.png',fullPage:true});
  await p.locator('#settings').click();assert(await p.locator('#settingsDialog').isVisible());
  await p.locator('#steerRange').selectOption('50');await p.locator('#invertSteer').check();await p.locator('#settingsDone').click();
  await p.locator('#arm:not([disabled])').click();await until(async()=>(await status(p)).armed);
  const a=await p.locator('#steerPad').boundingBox(),d=await p.locator('#drivePad').boundingBox();
  const cdp=await p.context().newCDPSession(p);
  await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:a.x+a.width-4,y:a.y+a.height/2,id:1},{x:d.x+d.width/2,y:d.y+4,id:2}]});
  const motion=await until(async()=>{const s=await status(p);return s.throttle>0&&s.steer<0?s:false});
  assert(motion.throttle<=30&&motion.steer>=-50);
  await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
  await until(async()=>{const s=await status(p);return !s.armed&&s.throttle===0});
  await p.locator('#cameraToggle').click();await p.locator('#frame[hidden]').waitFor({state:'attached'});
  await p.locator('#language').click();assert.equal(await p.locator('h1').innerText(),'无线驾驶');
  await p.locator('#arm:not([disabled])').click();await until(async()=>(await status(p)).armed);await p.locator('#stop').click();await until(async()=>!(await status(p)).armed);
  await p.locator('#arm:not([disabled])').click();await until(async()=>(await status(p)).armed);
  // Interrupt all control POSTs; the server's independent lease still expires.
  await p.route('**/api/control',r=>r.abort());await until(async()=>!(await status(p)).armed);
  assert.equal(errors.length,0);await p.close();console.log(name+': FPV, no overflow, settings, simultaneous touch, boundary, release, language, stop, disconnect PASS');
 }
 }finally{await b.close();server.kill()}
})().catch(e=>{server.kill();console.error(e);process.exitCode=1});
