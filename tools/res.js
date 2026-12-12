const {chromium}=require('playwright');
const R=[[1280,720],[1366,768],[1536,864],[1920,1080],[2560,1440],[1024,768],[390,844],[768,1024]];
(async()=>{const b=await chromium.launch();
for(const [w,h] of R){const p=await b.newPage({viewport:{width:w,height:h}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>{S.cnt[0]=5;S.life[0]=5;S.pts[0]=300;S.flags.inf=true;S.flags.form=true;S.set.toasts=false;S.cnt[1]=2;S.life[1]=2;S.cnt[2]=1;S.life[2]=1;S.st.pubTot=12;S.apOk=true;});
for(const t of ['lab','form','l0','ach','opt']){await p.evaluate(t=>{S.tab=t},t);await p.waitForTimeout(450);
 const m=await p.evaluate(()=>{const de=document.documentElement;const nav=document.getElementById('tabs');const nr=nav.getBoundingClientRect();const last=nav.lastElementChild.getBoundingClientRect();
  return {hscroll:de.scrollWidth>innerWidth+1,navScroll:nav.scrollHeight>nav.clientHeight+1,lastBottom:Math.round(last.bottom),vh:innerHeight,navLeft:Math.round(nr.left),z:getComputedStyle(document.documentElement).getPropertyValue('--z')}});
 console.log(w+'x'+h,t,JSON.stringify(m));
 if(t==='lab'||t==='l0'||t==='ach')await p.screenshot({path:`rs_${w}_${t}.png`});}
console.log(w+'x'+h,'Fehler',e.join('|')||'keine');await p.close()}
await b.close()})();
