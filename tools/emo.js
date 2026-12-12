const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.evaluate(()=>{S.cnt[0]=5;S.life[0]=5;S.pts[0]=300;S.flags.inf=true;S.flags.form=true;S.set.toasts=false;S.cnt[1]=2;S.life[1]=2;S.cnt[2]=1;S.life[2]=1;S.st.pubTot=12;S.apOk=true;});
const tabs=await p.evaluate(()=>TABS.filter(t=>!t.vis||t.vis()).map(t=>t.id));
const re=/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{1F000}-\u{1F2FF}ℹ←-⇿⌚-⏿Ⓜ■-◿]/u;
for(const t of ['lab',...tabs.filter(x=>x!=='lab')]){await p.evaluate(t=>{S.tab=t},t);await p.waitForTimeout(400);
 const r=await p.evaluate(()=>{const out=new Set();const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(!e||!e.offsetParent&&e.tagName!=='BODY')continue;if(/SCRIPT|STYLE/.test(e.tagName))continue;const t=n.textContent.trim();if(t)out.add(t.slice(0,60));}return [...out];});
 console.log('==',t,r.filter(x=>re.test(x)).join(' | '));}
await b.close()})();
