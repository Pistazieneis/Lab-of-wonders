const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>{S.cnt[0]=6;S.life[0]=6;S.pts[0]=300;S.flags.form=true;S.set.toasts=false;S.tab='l0';});await p.waitForTimeout(500);
await p.evaluate(()=>{[...document.querySelectorAll('button')].find(b=>/Milestones/.test(b.textContent)).click()});await p.waitForTimeout(500);
const el=await p.evaluateHandle(()=>[...document.querySelectorAll('[data-tip],[title]')].find(x=>/Milestone base/.test(x.title||x.dataset.tip||'')));
await p.screenshot({path:'ms.png'});console.log(e.join('|')||'keine');await b.close()})();
