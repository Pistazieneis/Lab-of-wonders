// REALISTISCHER Spieler bis zur ersten Unendlichkeit (Wand lg 308), alle Vor-Infinity-Features:
//  Auto-Buyer von Anfang an (Option) | Finetuning von Hand nach Reaktionszeit D | Particle Accelerator nach Empfehlung (x5 erst, dann x2) |
//  Formula Lab: Upgrades kaufen (smart oder billigste zuerst) alle F Sekunden, Publish wenn Phi >= 10 x bestes | Zeit-Schritt 2 s (Spielzeit = Echtzeit)
// cfg: d (Reaktion s), f (Formel-Intervall s, 0 = Formel ignorieren), sm (1 = formSmartBuy, 0 = billigste), acc (0/1), pub (Publish-Faktor, Standard 10), hours (Limit)
const {chromium}=require('playwright');
(async()=>{const cfg=JSON.parse(process.argv[2]||'{}');const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1280,height:800}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.GAME_DIR||'file:///home/user/lab-of-wonders')+'/index.html');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>{S.tab='opt'});await p.waitForTimeout(300);await p.click('#oApEarly');
const r=await p.evaluate((cfg)=>{const G=__G;S.set.pause=false;G.silent=true;const D=cfg.d==null?20:cfg.d,F=cfg.f==null?30:cfg.f,SM=cfg.sm==null?1:cfg.sm,PUB=cfg.pub||10;
 let T=0,ready=null,nextF=0,nAcc=0,nPub=0,firstPub=null,firstForm=null;const ft=[];const H=3600*(cfg.hours||10);
 while(T<H&&G.lgNow()<308.24){G.step(2);T+=2;
  if(G.canBoost()){if(ready==null)ready=T;if(T-ready>=D){G.doBoost();ready=null;ft.push((T/60).toFixed(0))}}else ready=null;
  if(cfg.acc!==0&&G.canAcc()&&G.accMult(G.accNext())>=G.accMult(S.sac)*(S.sac<=0?5:(cfg.ak||2))){if(cfg.g1)G.buyGen(0,'next');G.doAcc(false);nAcc++}
  if(F>0&&S.flags.form){if(firstForm==null)firstForm=T;if(T>=nextF){nextF=T+F;(SM?G.formSmartBuy():G.buyFormMax());
     if(G.canPublish()&&S.form.T>=PUB*Math.max(1,S.form.best)){G.doPublish();nPub++;if(firstPub==null)firstPub=T}}}
  G.checkAch()}
 const m=x=>x==null?'-':(x/60).toFixed(0);
 return {ZEIT_BIS_WAND_min:(T/60).toFixed(0),FT_min:ft.join(','),FT_n:S.boost,PA:nAcc,Publish:nPub,Formel_ab_min:m(firstForm),erstes_Publish_min:m(firstPub),Ticks:S.tick,Phi_best:S.form.best}},cfg);
console.log(JSON.stringify(cfg),JSON.stringify(r));await b.close()})();
