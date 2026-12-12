// Mehrlauf-Bot: Lauf 1 wie real.js (Hand-Spieler), danach Autopilot des Spiels + Publish von Hand + Baumkauf. Gibt Minuten je Lauf aus.
const {chromium}=require('playwright');
(async()=>{const cfg=JSON.parse(process.argv[2]||'{}');const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>{S.tab='opt'});await p.waitForTimeout(300);await p.click('#oApEarly');
const r=await p.evaluate((cfg)=>{const G=__G;if(cfg.m)G.LM_MODE=cfg.m;if(cfg.k!=null)G.FORM_KEEP=cfg.k;if(cfg.sc!=null)G.FORM_SC=cfg.sc;S.set.pause=false;G.silent=true;const runs=[],dump=[];let T=0,t0=0,ready=null,nextF=0;const N=cfg.n||8;
 const treeBuy=()=>{let any=true,n=0;while(any&&n<400){any=false;for(const it of [...G.TREE[0]].sort((a,b)=>a.c-b.c)){if(G.buyTree(0,it.id)){any=true;n++;break}}}};
 while(runs.length<N&&T<3600*60){G.step(2);T+=2;
  if(S.cnt[0]<1){ if(G.canBoost()){if(ready==null)ready=T;if(T-ready>=20){G.doBoost();ready=null}}else ready=null;
    if(G.canAcc()&&G.accMult(G.accNext())>=G.accMult(S.sac)*(S.sac<=0?5:4))G.doAcc(false);}
  if(S.flags.form&&T>=nextF){nextF=T+30;if(S.cnt[0]<1)G.formSmartBuy();if(G.canPublish()&&S.form.T>=10*Math.max(1,S.form.best))G.doPublish()}
  G.checkAch();
  if(G.lgNow()>=308.24){runs.push(+((T-t0)/60).toFixed(1));t0=T;if([40,44,45,46,47].includes(S.cnt[0]))dump.push('FORM '+S.cnt[0]+' phi='+S.form.phi+' T='+S.form.T+' best='+S.form.best+' pub='+S.form.pub+' lv='+S.form.lv.join(',')+' rate='+G.formRate()+' fb='+D.fb);if([40,47,50].includes(S.cnt[0]))dump.push(S.cnt[0]+': '+[...D.bd].sort((x,y)=>y.lg-x.lg).slice(0,7).map(b=>b.n+' e'+b.lg.toFixed(1)).join(' | ')+' | gm0 e'+Math.log10(D.gm[0]).toFixed(1)+' tick e'+Math.log10(D.tickM).toFixed(1)+' boost e'+Math.log10(D.boostM).toFixed(1)+' acc e'+Math.log10(D.accM).toFixed(1)+' fb '+(D.fb||0).toFixed(2));G.prestige(0,true);treeBuy();ready=null;nextF=0;if(cfg.px&&G.gain(1)>=1&&!S.__px){S.__px=1;runs.push('P');G.prestige(1,true);const tb=()=>{let any=true;while(any){any=false;for(const it of [...G.TREE[1]].sort((a,b)=>a.c-b.c)){if(G.buyTree(1,it.id)){any=true;break}}}};tb();treeBuy();}}}
 return {runs_min:runs.join(','),dump}},cfg);
console.log(JSON.stringify(cfg),JSON.stringify(r));await b.close()})();
