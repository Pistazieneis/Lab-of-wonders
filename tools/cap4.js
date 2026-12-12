const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const o=[];S.flags.inf=true;S.earned[0]=1e308;S.pts[0]=1e308;recalc();o.push(['1e308',gain(4)]);S.earned[0]=CAP_W;S.pts[0]=CAP_W;recalc();o.push(['cap',gain(4),lgE()]);S.tab='l4';return o});
console.log(JSON.stringify(r));await p.waitForTimeout(500);console.log(await p.evaluate(()=>document.getElementById('l4info')&&document.getElementById('l4info').innerText));await b.close()})();
