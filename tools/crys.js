const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1440,height:900}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(m.type()==='error')e.push('C:'+m.text())});
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.waitForTimeout(1200);
await p.evaluate(()=>{S.set.bg='crystal';document.querySelectorAll('.panel,#sideCards,#tabs').forEach(e=>e.style.visibility='hidden');});await p.waitForTimeout(800);
await p.screenshot({path:'cr_base.png'});
const tys=process.argv[2]?process.argv[2].split(',').map(Number):[1,2,3,5,6,7,8];
for(const ty of tys){
 for(const l of [3,6,9]){
  await p.evaluate(([ty,l])=>{let tt=null;for(let t=100;t<9000;t+=0.5){const ev=evPlan(t);if(ev.ty===ty&&Math.abs(ev.l-l)<0.26&&(ty!==3||Math.floor(ev.n/6)%3===(window.__v||0))){tt=t;break;}}window.__tFix=tt;},[ty,l]);
  await p.waitForTimeout(350);await p.screenshot({path:`cr_${ty}_${l}.png`});
 }}
console.log('Fehler:',e.join(' | ')||'keine');await b.close()})();
