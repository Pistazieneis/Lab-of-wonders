const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const e=[];
for(const [w,h] of [[1700,1000],[1280,720],[390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',x=>e.push(x.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>{S.cnt[0]=5;S.life[0]=5;S.pts[0]=300;S.flags.form=true;S.set.toasts=false;S.set.mini=true;S.apOk=true;});await p.waitForTimeout(900);
for(const t of ['lab','l0','form'])if(t==='lab'||w>1500){await p.evaluate(t=>{S.tab=t},t);await p.waitForTimeout(500);await p.screenshot({path:`mini_${w}_${t}.png`});}
console.log(w,await p.evaluate(()=>({h:document.documentElement.scrollWidth>innerWidth+1,canv:['viz','viz3d','crys'].map(i=>{const c=document.getElementById(i);return c?getComputedStyle(c).display:'-'})})));await p.close()}
console.log('Fehler',e.join('|')||'keine');await b.close()})();
