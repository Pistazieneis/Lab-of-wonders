const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1440,height:900}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.waitForTimeout(1000);
await p.evaluate(()=>{S.set.bg='crystal';document.querySelectorAll('.panel,#sideCards,#tabs').forEach(e=>e.style.visibility='hidden');});
for(const [ty,v,l] of [[3,0,6],[3,1,6],[3,2,6],[6,0,5],[5,0,4],[7,0,5],[2,0,6],[8,0,10]]){
 await p.evaluate(([ty,v,l])=>{let tt=null;for(let t=100;t<20000;t+=0.5){const ev=evPlan(t);if(ev.ty===ty&&Math.abs(ev.l-l)<0.26&&(ty!==3||Math.floor(ev.n/6)%3===v)){tt=t;break;}}window.__tFix=tt;window.__found=tt;},[ty,v,l]);
 await p.waitForTimeout(350);console.log(ty,v,await p.evaluate(()=>window.__found));await p.screenshot({path:`cv_${ty}_${v}.png`});}
console.log('Fehler:',e.join('|')||'keine');await b.close()})();
