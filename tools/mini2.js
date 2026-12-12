const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1500,height:900}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.waitForTimeout(600);
const st=()=>p.evaluate(()=>({par:document.getElementById('sideCards').parentNode.id||document.getElementById('sideCards').parentNode.tagName,gl:document.getElementById('viz3d').style.display}));
await p.evaluate(()=>{S.set.mini=true});await p.waitForTimeout(700);console.log('mini',await st());
await p.evaluate(()=>{S.tab='stats'});await p.waitForTimeout(500);console.log('stats',await st());
await p.evaluate(()=>{S.tab='lab';S.set.mini=false});await p.waitForTimeout(700);console.log('off',await st());
console.log(e.join('|')||'keine');await b.close()})();
