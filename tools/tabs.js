const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.evaluate(()=>{S.cnt[0]=5;S.life[0]=5;S.pts[0]=300;S.flags.inf=true;S.flags.form=true;S.set.toasts=false;S.cnt[1]=2;S.life[1]=2;S.cnt[2]=1;S.life[2]=1;S.st.pubTot=12;S.apOk=true;});
const tabs=await p.evaluate(()=>TABS.filter(t=>!t.vis||t.vis()).map(t=>t.id));console.log(tabs.join(','));
for(const t of (process.argv[2]?process.argv[2].split(','):tabs)){await p.evaluate(t=>{S.tab=t},t);await p.waitForTimeout(500);await p.screenshot({path:'tb_'+t+'.png'});
 const intro=await p.evaluate(()=>{const s=document.querySelector('section:not([hidden])[id^=t-]')||document.querySelector('.tab.on');const sec=[...document.querySelectorAll('[id^="t-"]')].find(e=>e.offsetParent!==null);return sec?[...sec.querySelectorAll('p.muted, .muted.small')].slice(0,4).map(e=>e.innerText.slice(0,150)):[]});console.log('==',t,JSON.stringify(intro));}
await b.close()})();
