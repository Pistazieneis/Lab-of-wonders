const {chromium}=require('playwright');
const R=[[1280,720],[1920,1080],[1024,768],[390,844]];
(async()=>{const b=await chromium.launch();
for(const [w,h] of R){const p=await b.newPage({viewport:{width:w,height:h}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>{S.cnt[0]=5;S.life[0]=5;S.pts[0]=300;S.flags.inf=true;S.flags.form=true;S.set.toasts=false;S.cnt[1]=2;S.life[1]=2;S.cnt[2]=1;S.life[2]=1;S.st.pubTot=12;S.apOk=true;});
const tabs=await p.evaluate(()=>TABS.filter(t=>!t.vis||t.vis()).map(t=>t.id));
for(const t of tabs){await p.evaluate(t=>{S.tab=t},t);await p.waitForTimeout(350);
 const m=await p.evaluate(()=>({h:document.documentElement.scrollWidth>innerWidth+1}));
 if(m.h)console.log(w+'x'+h,t,'HSCROLL');
 if(t==='lab'||t==='chal'||t==='fx')await p.screenshot({path:`r2_${w}_${t}.png`});}
// Tooltip-Emoji-Test
const tip=await p.evaluate(()=>{S.tab='lab';const el=document.querySelector('[data-tip],[title]');return el?(el.dataset.tip||el.title):''});
console.log(w+'x'+h,'tabs',tabs.length,'Fehler',e.join('|')||'keine');await p.close()}
await b.close()})();
