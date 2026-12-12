const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const G=__G;const o=[];S.flags.inf=true;S.tree[0].i20=1;S.perm.i20=1;S.cnt[0]=8;S.W=CAP_W;S.runW=CAP_W;S.rst=CAP_W;S.totW=CAP_W;S.gens[0].b=50;S.gens[0].a=50;recalc();
o.push(['brk',brk4(),gain(0),lgNow()]);G.silent=true;G.step(200);o.push(['nach200s',S.lgW,gain(0),nextLg0(),fracGain(),fmtLg(lgNow())]);return o});
console.log(JSON.stringify(r));
await p.evaluate(()=>{S.tab='l0'});await p.waitForTimeout(500);console.log(await p.evaluate(()=>document.getElementById('l0info').innerText));
await b.close()})();
