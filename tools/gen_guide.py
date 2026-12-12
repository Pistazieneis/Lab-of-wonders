# Erzeugt /home/user/lab-of-wonders/flowchart.html (Leitfaden + Flowcharts). Bei grundlegenden Spieländerungen: Daten unten anpassen, neu erzeugen, neu veröffentlichen.
from html import escape
def box(x,y,w,h,t,lines,cls=''):
    s=f'<g class="node {cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
    s+=f'<text class="t" x="{x+w/2}" y="{y+20}" text-anchor="middle">{escape(t)}</text>'
    for i,l in enumerate(lines):
        s+=f'<text class="s" x="{x+w/2}" y="{y+38+i*14}" text-anchor="middle">{escape(l)}</text>'
    return s+'</g>'
def edge(pts,label='',dash=False,lx=None,ly=None):
    p=' '.join(f'{a},{b}' for a,b in pts)
    s=f'<polyline class="edge{" dash" if dash else ""}" points="{p}" marker-end="url(#ar)"/>'
    if label:
        if lx is None: lx=(pts[0][0]+pts[-1][0])/2
        if ly is None: ly=(pts[0][1]+pts[-1][1])/2-6
        s+=f'<text class="l" x="{lx}" y="{ly}" text-anchor="middle">{escape(label)}</text>'
    return s
DEFS='<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>'

# ---------- Diagramm 1: Lauf ----------
W=190;H=70
d1=DEFS
d1+=box(40,30,W,H,'Start',['10 Energy','no click button – fully idle'])
d1+=box(290,30,W,H,'Buy a Quark',['Gen 1 costs 10','Quarks make Energy'])
d1+=box(540,30,W,H,'Generator chain 1–8',['each feeds the stage below','×2 per 10 bought'],'acc')
d1+=box(790,30,W,H,'Energy / s',['grows polynomially','no Wall before 1e308'])
d1+=box(790,170,W,H,'Spend Energy',['Generators · 22 Upgrades','Time Warp (×1.125 per step)'])
d1+=box(540,170,W,H,'Particle Accelerator',['from the first Molecule','Collide: Quarks → Molecules ×N'],'opt')
d1+=box(40,310,W,H,'Finetuning',['Req 20× Gen 4+n (then +15)','×2 gens (staggered) · resets gens'],'gate')
d1+=box(290,310,W,H,'Formula Lab',['from Finetuning 3 · runs alongside','boosts generators + Time Warp'],'opt')
d1+=box(540,310,W,H,'Goal: 1e308 Energy',['first Infinity','(Break Infinity lifts the cap)'],'goal')
d1+=box(790,310,W,H,'Research Breakthrough',['gives Inspiration','resets the run'],'goal')
d1+=edge([(230,65),(290,65)])+edge([(480,65),(540,65)])+edge([(730,65),(790,65)])
d1+=edge([(885,100),(885,170)],'invest',lx=915,ly=140)
d1+=edge([(790,205),(730,205)],'',True)
d1+=f'<text class="l" x="690" y="270" text-anchor="middle">once Molecules owned</text>'
d1+=edge([(600,170),(600,100)],'Molecules ×',True,560,140)
d1+=edge([(850,170),(850,140),(690,140),(690,100)],'more gens',True,770,134)
d1+=edge([(885,240),(885,285),(135,285),(135,310)],'requirement reached',lx=510,ly=278)
d1+=edge([(230,345),(290,345)])+edge([(480,345),(540,345)])
d1+=edge([(730,345),(790,345)])
d1+=edge([(885,380),(885,440),(20,440),(20,65),(40,65)],'next run is stronger (Inspiration tree, upgrades kept)',lx=450,ly=432)
svg1=f'<svg viewBox="0 0 1000 460" role="img" aria-label="Flow of one run: buy a Quark, build the generator chain, invest, collect Finetunings, reach 1e308 and break through">{d1}</svg>'

# ---------- Diagramm 2: Ebenen ----------
d2=DEFS
names=[('Breakthrough','💡 Inspiration',['source: Energy per run','(limit 1e308)'],'goal'),
       ('Paradigm Shift','🔭 Paradigms',['from Inspiration','unlocks Institute + Research'],''),
       ('Nobel Prize','🏅 Nobel Points',['from Paradigms','own upgrade tree'],''),
       ('Big Bang','🌠 Singularities',['from Nobel Points','own upgrade tree'],''),
       ('Eternity','♾️ Eternity Points',['Inspiration beyond 1e308','(needs Break Infinity)'],'')]
for i,(a,b,l,c) in enumerate(names):
    x=20+i*198
    d2+=box(x,40,176,84,a,[b]+l,c)
    if i<4: d2+=edge([(x+176,82),(x+198,82)])
d2+=edge([(108,124),(108,160),(900,160),(900,124)],'each layer resets everything below it, but raises its gain',True,500,152)
svg2=f'<svg viewBox="0 0 1000 190" role="img" aria-label="Five prestige layers, each fed by the currency of the one below">{d2}</svg>'

# ---------- Diagramm 3: Multiplikatoren ----------
d3=DEFS
cx,cy=500,160
d3+=f'<g class="node goal"><rect x="{cx-100}" y="{cy-30}" width="200" height="60" rx="12"/><text class="t" x="{cx}" y="{cy-4}" text-anchor="middle">Energy production</text><text class="s" x="{cx}" y="{cy+14}" text-anchor="middle">what multiplies it</text></g>'
items=[('Generators','×2 per 10 bought',20,20),('Upgrades','22, one-off per run',270,10),('Time Warp','×1.125 per step',520,10),
       ('Achievements','×1.03 each, ×1.25 / row',770,20),('Finetuning','×2 on generators 1…n',20,110),('Inspiration tree','permanent',770,110),
       ('Culture + Fields','after 1st Paradigm Shift',20,200),('Institute + Projects','roles, 5 projects',270,250),('Challenges','rewards, 18 levels',520,250),('Prestige layers','Paradigm … Eternity',770,200)]
for t,s,x,y in items:
    d3+=box(x,y,210,52,t,[s])
    tx=x+105; ty=y+52 if y<cy else y
    px=cx+(-100 if x<cx-100 else 100 if x>cx else 0); py=cy-30 if y<cy else cy+30
    if y+26<cy+30 and y+26>cy-30: py=cy; ty=y+26; tx=x+210 if x<cx else x
    d3+=edge([(tx,ty),(px,py)])
svg3=f'<svg viewBox="0 0 1000 320" role="img" aria-label="Sources that multiply Energy production">{d3}</svg>'

# ---------- Etappen (Bot, erster Lauf) ----------
etappen=[('Attentive player (Finetuning after 5 s, Formula every 10 s, smart purchases)',269,269),
         ('Normal player (Finetuning after 20 s, Formula every 30 s, smart purchases)',274,274),
         ('Formula every 2 min, smart purchases',285,285),
         ('Finetuning only after 2 min',286,286),
         ('Formula every 30 s, but cheapest upgrade first',300,300),
         ('No Particle Accelerator',323,323),
         ('Formula only every 5 min, cheapest first',324,324),
         ('Casual (no Accelerator, Formula every 2 min, Finetuning after 1 min)',372,372),
         ('Formula ignored completely (not finished after 10 h – shown as 10 h)',600,600)]
tr=''
mx=max(c for _,c,_ in etappen)
for n,c,_ in etappen:
    tr+=f'<tr><td>{escape(n)}</td><td class="num">{c//60} h {c%60:02d} min</td><td><div class="bar" style="width:{max(2,int(c/mx*100))}%"></div></td></tr>'

changes=[
('2026-12-12','Balance','Fixed the runaway after Breakthrough 20 (Formula Lab no longer resets): the variables grew faster than their costs, so phi exploded (bot: phi 1e248 at BT44, Infinity at BT45). Now phi per second is divided by sqrt(1 + phi/1e15). Bot check: runs stay around 1.5-2 min from BT25 to BT75 instead of dropping to seconds.'),
('2026-12-12','Options','New option "Calm numbers": top bar and overview numbers update once per second instead of every frame (anti-flicker when you hit Infinity every few seconds).'),
('2026-12-12','Balance','Breakthrough Energy bonus: x2 per Breakthrough up to 30 Breakthroughs, after that it grows only as a power of the Breakthrough count (100 Breakthroughs ~ e20 instead of e30, 1000 ~ e41 instead of e301).'),
('2026-12-12','UI','Popup at the bottom whenever a Breakthrough milestone is reached (unlocks and permanent bonuses).'),
('2026-12-12','UI','Fixed: short tabs could be scrolled although nothing was off-screen (page minimum height ignored the UI scale).'),
('2026-12-12','UI','Challenges moved into the Breakthrough tab as a third sub-tab (Infinity Tree · Milestones · Challenges); the separate Challenges tab is gone. Break Infinity is bought there as before.'),
('2026-12-12','Visuals','Crystal lattice upgrade: shaded spheres with highlights, bonds between neighbours (they glow warm when excited), an electron orbiting every front atom, a constant gentle lattice wave and softer, larger back layer for depth. Auto switch to the lattice now only when the average of your last 3 runs is under 1 min.'),
('2026-12-12','UI','Milestones panel: tooltips for Milestone base, Formula start and φ̇ base rate; clearer wording and values in the Formula start row.'),
('2026-12-12','UI','New option Options > Display > Minimal mode: no background scene, no light effects, no collision animation, no UI animations. The Lab gets an Overview panel with the key numbers (Energy, rate, run time, progress, Breakthroughs, Inspiration, φ, Time Warp, Finetunings, last run, play time) next to the generators; Finetuning/Accelerator cards move into it. Wider centred layout.'),
('2026-12-12','UI','Follow-up: φ in the top bar uses the same colour as Energy and Inspiration; Challenges header shows progress towards Break Infinity; phone layout: compact bottom cards, no sideways scrolling in Automation.'),
('2026-12-12','UI','Overlay review: icons now only where they identify something (generators, achievement tiles); navigation, headings, buttons, options, tips and tooltips use words. Unmapped emoji are stripped automatically.'),
('2026-12-12','UI','Top bar: brand renamed to Lab of Wonders; layer currencies shown as words (Paradigms, Nobel Points) instead of icon chips; tighter spacing next to the symbols; formula multipliers show 6 decimals instead of 20.'),
('2026-12-12','UI','Navigation bar compacted so every tab fits at 720p; Options grouped into Display / Game / Sound / Saving; Challenges show goal, reward and done count in words; achievement tiles lost their nested frame and are easier to read; achievements usable on phones.'),
('2026-12-12','Visuals','Lab background: a calm endless crystal lattice (classic two-species lattice, like rock salt) replaces the atom once your runs get fast (average of the last 3 Breakthroughs under 1 min, back above 1.5 min; the switch is a slow zoom: the atom shrinks into the lattice). Option: Options > Lab background (Auto / Atom / Crystal). Later layers keep their scenes.'),
('2026-12-12','Visuals','Special events also run in the crystal: guest particle with wake, photon excitation, phonon wave / vacancy / shear slip, Rabi colour patch, tunnelling ghost, spin-flip domino wave, pair creation and annihilation. Same schedule and achievements as in the atom.'),
('2026-12-12','UI','Inspiration is now shown as a third big currency in the top bar next to Energy and φ (with a per-second line, currently 0).'),
    ('2026-12-12','Formula','Corrected: the +0.005 per Breakthrough (from the 3rd on, more per higher stage) now raises the BASE RATE of φ̇ (the first number of the formula, 0.03) – visible in the formula line and in the Milestones. The earlier "start φ" is gone.'),
    ('2026-12-12','Balance','Inspiration limit for Eternity is now also 1.79e308 (same float limit as Energy). Break Infinity is described in the Challenges tab in all hints.'),
    ('2026-12-12','Balance','Energy limit (Infinity) is now 1.79e308 instead of 1e308 (just below the largest floating-point number). Texts, progress bar, Breakthrough gain and the Break-Infinity log counting use the new limit; Inspiration keeps its own limit of 1e308. Bot: first run unchanged at about 265 min.'),
    ('2026-12-12','Achievements','Stages 4 and 5 reordered by theme: "Layers & Challenges" (challenges, tree, Paradigm/Nobel/Big Bang/Eternity, Break Infinity) and "Mastery" (speed runs, deep runs, long-term). Paradigm Shifts are possible after a few Breakthroughs, so they no longer sit under "Beyond Infinity". Duplicates fixed: Researcher now needs 25 tree upgrades, "Twenty Tunings" became "Thirty Tunings" (30 Finetunings), Energy Hoarder needs 1e400 in one run. Saves migrate by name.'),
    ('2026-12-12','UI','Intro texts removed from Automation, Achievements, Challenges, Research, Institute, Options and How to Play (the content moved into How to Play). Stats shown as small cards with a tidy history table. Energy tooltip lists only multipliers on Energy.'),
    ('2026-12-12','Formula','Start φ (+0.005 per Breakthrough from the 3rd on, more per higher stage) no longer depends on the number of Publishes.'),
    ('2026-12-12','Tooltips','Tooltips tidied: obvious ones removed (Formula/Fractures header boxes, Time Warp row), long ones shortened (Formula Lab, Collider, Finetuning, Start φ, auto-buyer option, tree formulas without prefix). Checked in all tabs: same look (background, border, font, position inside the window).'),
    ('2026-12-12','Cleanup','Dead automation code removed: old tree automation (nodes i3/i10/i18 no longer existed), the "Tree automation" box, the always-"Waiting" auto-buy status line and the unused smart-buy simulation. Automation tab now only shows working options.'),
    ('2026-12-12','Infinity tree','Tree rearranged by theme into 4 columns × 6 (Start · Generators · Energy · Inspiration). Two new nodes: Eureka III (Inspiration ×1.25) and Night Shift II (offline +4 h). "Sorted by price" tag and spoiler texts removed. Break Infinity moved from the tree to a card in the Challenges tab.'),
 ('2026-12-12','UI','All tooltips now use the game look (same frame as the Energy tooltip) instead of the grey browser hints: any element with a hint text is picked up automatically; the first line is the heading, the rest smaller.'),
 ('2026-12-12','UI','Formula variables now have a game-style tooltip (same look as the Energy multiplier tooltip): it shows how the current value is built, above all how much base every Breakthrough adds to c1, c2 and r, plus the gain of the next level. The Milestones list merges entries with the same Breakthrough number under one heading and lists the Formula start phi under Breakthrough 3.'),
 ('2026-12-12','Content','Automation tab: one place for every automatic function, grouped by game stage (Breakthrough, Paradigm, ...). Each Autopilot function can be switched on or off: auto-buyer, formula variables, Finetuning, Particle Accelerator and the new smart Auto-Publish (publishes once phi is 10x your best and its growth flattens, or at 40x). Finetuning, Accelerator and Publish become automatic from the 3rd Breakthrough. The tree automations (auto Time Warp, auto per generator, auto-prestige per stage) moved there too. Locked functions stay visible with the unlock condition. New: from the 10th Publish on the formula starts each run with some phi (+0.005 per Breakthrough from the 3rd on, more per higher prestige stage). Fix: Publish now respects the option to skip confirmations.'),
 ('2026-12-12','Visuals','Atom effects under heavy load: the cascade ionisation (which strips the electron cloud) could cover special events such as Rabi oscillation or spin flip. It now only starts when no special event runs during its 16 seconds (events are planned ahead). Finetuning effects are staggered over a few frames and purchases right after a Finetuning or Breakthrough no longer spawn photons.'),
 ('2026-12-11','Cleanup','Time Dilation is now fully removed from the code, UI and Stats (the Stats page still showed a TD column and a Finetunings / Time Dilations line). Its two unobtainable achievements were replaced by reachable ones (Energy Hoarder: 1e200 Energy in a run, Twenty Tunings: 20 Finetunings in a run), so every achievement stage can be completed. The tree node Time Dilation is now called Temporal Drive, Dilation Trio / Station are Warp Trio / Station. Balance is unchanged (bot: 267 min to the first Infinity). A lag log was added: frames over 250 ms are recorded with context in __lag (browser console).'),
 ('2026-12-11','Performance','Cleanup and speed pass against occasional frozen frames: all backdrop blur filters are gone (they were recomputed for every panel on every frame of the animated background and were the likely cause of freezes); panels use a denser background instead. The WebGL atom now has a pixel budget (big screens render fewer pixels), renders coarser and at 30 fps behind the full-screen tabs, can drop to 0.35 resolution, and recovers from a lost WebGL context (before, the picture stayed frozen). Panel light effects only update when something moved. Removed leftovers: dead ionisation shader code, unused CSS and constants. The x2 income popup now sits to the right of / sec and no longer shifts the layout.'),
 ('2026-12-11','UI','Formula Lab: the phi-over-time plot is now stored in the save and recorded in the background, so it survives reloading the game and leaving the tab. It is only cleared by a Publish or when the Formula Lab is reset (Breakthrough before milestone 20). The auto-buyer hint (saving for ...) moved to the top right of the Variables panel, and the atom no longer jumps when switching from Formula to Lab.'),
 ('2026-12-11','Content','Achievement stage bonuses: completing every achievement of a stage gives a permanent bonus, shown above the grid and announced by a toast. First hour: start every run with 6 more Time Warp steps. First run: Inspiration gain x1.15. Breakthroughs: Formula speed x1.5. Mastery: start every run with 4 more Finetunings. Beyond Infinity: all generators x1.5. Also fixed: the Energy per second line no longer shows a long gap before /sec, and the full-screen tabs no longer run under the toolbar when the UI scale is above 100 %. The atom now stays at the same place and size on every tab, the panels outside the Lab are blurred more.'),
 ('2026-12-11','Balance','New Breakthrough milestone at 20 Breakthroughs: the Formula Lab (phi, variable levels, Publish counter) is no longer reset by a Breakthrough. Higher prestige layers still reset it. The plasma halo around the nucleus lost its rainbow rings (only the glow remains), the UI scale now follows the window size automatically (button Auto in Options) and the atom effects were toned down.'),
 ('2026-12-11','Balance','Formula variable r is now priced like a c upgrade: it starts at 500 phi (growth x2.2) and sits between c2 and q in the list, which is now sorted by price. Before, r cost 2e6 phi and was never reachable in a normal run. Saved levels are migrated. Bot-measured runs 2-5: 114 / 82 / 59 / 44 min (before 120 / 84 / 60 / 46).'),
 ('2026-12-11','Visual','Atom power stages (pure visuals, no balance change): the atom reacts to how far Energy/s jumps above the run so far plus the sustained tempo - warming (brighter nucleus, shimmering cloud), Stark shift (cloud wobbles and polarises), multi-photon flicker (sparks jump between levels), cascade ionisation (three electron shells are stripped outside-in with light rings, then the cloud regrows; at most every 150 s) and plasma halo with rainbow harmonic rings at extreme sustained power. The ionisation event was removed. Photon absorption now tints the cloud in the photon colour with colour rings and a zoom punch, collisions send a shock ring, pair creation was rebuilt (zoom, shock wave, curved light trails, annihilation with two gamma rays and screen shake). The atom keeps a constant size (depends only on window height). Phi shows two decimals.'),
 ('2026-12-11','UI','Full-screen tabs: every tab outside the Lab now fills the whole area up to the toolbar. The Breakthrough tab has two sub-tabs, Infinity Tree and Milestones (milestones depend on the stage, so every layer can get its own). Prestige buttons (Breakthrough, Paradigm Shift, Nobel Prize, Big Bang, Eternity) moved into a popup at the bottom above the progress bar; it only appears when a prestige is possible and shows a short hint whether it is worth it yet. All upgrade trees are laid out as one grid sorted by price (no categories) - this rule applies to future trees too. Achievements are split into five game-progress stages (First hour, First run, Breakthroughs, Mastery, Beyond Infinity) with a counter per stage; saves are migrated automatically. Formula Lab got a new layout: header with formula and bonuses on top, chart and publish on the left, variables on the right.'),
 ('2026-12-11','Content','48 new achievements in 6 rows, staged by game progress: (A) first runs - watch the atom special events (ionisation, tunnelling, spin flip, Rabi, pair creation, all five), Night Owl; (B) Breakthrough tempo - 2/10 Breakthroughs, runs under 2 h / 1 h, Steady Pace, Hot Streak, Welcome Back, Overnight Run; (C) Formula Lab - publishes, 1e15 / 1e20 phi, q and r levels, Full Spectrum (several give Formula speed as reward); (D) records - runs under 30 / 15 / 5 / 1 min, 50 / 250 / 500 Breakthroughs; (E) challenges and tree; (F) late game - Time Dilations, shards, Paradigms, Accelerator x1e20. Appended after the old rows, so saves keep their achievements. Bot: run 1 now 268 min, run 2 120 min.'),
 ('2026-12-11','Balance','More Breakthrough milestones with real effects (shown in the Milestones panel): 3 BT +4 starting Time Warp steps, 5 BT Inspiration gain +10 %, 10 BT offline limit +2 h, 15 BT +2 starting Finetunings, 25 BT +10 starting Time Warp steps, 50 / 100 BT Energy x1.25 each, 250 BT Energy x1.5. Bot runs 1-8: 268, 120, 84, 61, 46, 35, 29, 24 min (not hand-played).'),
 ('2026-12-11','UI','Bigger windows: every tab except the Lab now uses the full width up to the toolbar (the Lab stays narrow so the atom stays visible). Sub-tabs: Breakthrough, Paradigm, Nobel, Big Bang and Eternity have Overview / Upgrade tree, Research has Culture / Field of study / Team / Projects; Overview of the Breakthrough tab shows the prestige box and the Milestones side by side; the Formula Lab is split into two columns (formula + chart | variables).'),
 ('2026-12-11','Content','New "Milestones" panel at the top of the Breakthrough tab: compact list of what every Breakthrough gives (Energy x2, milestone base, Formula start bonus for c1, c2, r) with the current values, plus what unlocks at which Breakthrough (1: Autopilot, Inspiration tree, Formula Lab; 6: Challenges; after all 9 challenges: Break Infinity). The Formula tab no longer carries those hints.'),
 ('2026-12-11','Balance','Formula Lab after a Breakthrough: it resets completely again (run 2 stays at about 2 h in the bot: 123 min). Compensation: variables c1 and c2 start +0.25 higher per Breakthrough from the 2nd on (and r +0.1 per Breakthrough). Bot: runs 1-6 take 272, 123, 88, 64, 48, 37 min (bot-measured, not hand-played; a human will be slower). The ionisation effect no longer leaves an orange haze around the nucleus.'),
 ('2026-12-11','Visual','Atom ionisation redone: the photon blows the electron cloud away like smoke (it is stretched into a tail, swirled and thins out), the bare nucleus stays for a moment, then a completely new cloud forms at the nucleus (small to full size, flash on capture). Density waves calmed down: old nucleus positions now only count 30 % and fade with travel time, so the rings no longer wobble for a long time after a guest atom has passed.'),
 ('2026-12-11','Visual','Speed feeling: while your Energy exponent grows quickly the density waves of the electron cloud run faster and hit harder, and the nucleus pulses in time with them (replaced two earlier ideas, light streaks and outgoing rings, which looked wrong) (measured in decades per minute over ~4 s) and every action gives them a short boost; in slow phases they fade out. When production suddenly jumps (purchase, Finetuning, Accelerator ...), a "▲ xN" tag appears next to Energy/s and the Energy number flashes. Atom: the detached electron cloud (ionisation) was cut off as a hard crescent by the render sphere – fixed. How to Play no longer has NEW badges or an unread dot (reading is voluntary).'),
 ('2026-12-11','Visual','Atom events are far more frequent: 30 s slots, every second slot is a special event (ionisation/orbital detachment, Rabi, tunnelling, spin flip, pair creation) in a fixed order, so each special event shows up exactly every 5 minutes (before: roughly every 10-20 minutes, sometimes much later). The other slots show the normal events (guest atom, photon, fly-by) about every 90 s each.'),
 ('2026-12-11','Cleanup','Endless Research and the Forks are gone from all upgrade trees: both sides of every former fork are now normal upgrades you can buy, and points spent on Endless Research are refunded once in old saves. The Breakthrough tree is rebuilt as grouped cards (Energy, Pioneers, Inspiration, Run start & economy, Infinity, After Break Infinity) with a bought counter per group. Achievement "Decision Maker" became "Researcher" (buy 10 tree upgrades). Bot times unchanged (272, 123, 98, 81, 69, 60 min for runs 1-6).'),
 ('2026-12-11','Content','Stats tab split into General / Breakthroughs / Layers. Breakthroughs shows this run, overall figures and a history of the last 15 runs (time, Inspiration, Finetunings, Time Dilations, Energy reached).'),
 ('2026-12-11','Balance','Energy multiplier from Breakthroughs simplified: x2 per Breakthrough (2^BT) instead of the old Inspiration formula (that one gave x33 after the first). Bot: 272, 123, 98, 81, 69, 60, 54, 49 min for runs 1-8 (a linear 2*BT gave nearly the same numbers in the first 8 runs; 2^BT keeps growing later).'),
 ('2026-12-11','Balance','First-Breakthrough Energy bonus cut from x33 to about x15. The Formula Lab now resets with every Breakthrough (for now) – as compensation variable r starts +0.1 higher per Breakthrough. The Autopilot no longer collides in the Accelerator the moment x5/x4 is reached: it measures every 10 s and collides once the gain grows by less than 10 % per measurement (or at 4x the recommendation). Bot: 272 min to the first Infinity, then about 111, 86, 72, 62, 53 min for runs 2-6 (bot-measured, not hand-played).'),
 ('2026-12-11','Content','Challenges rebuilt after Revolution Idle: 9 one-time challenges, sorted from easy to hard – Fewer Tools (no Accelerator), Decay (production halves every 8 s since the last Finetuning), Four Gens (no Finetuning), Weak Tuning (Finetuning half as strong), Inflation, Standstill (no Time Warp), Sprinter (timed), Naked Run, Monotony (only 2 generators). Each gives one permanent reward (Monotony: Inspiration ×2). All nine unlock Break Infinity. The goals were set with the bot (when each becomes doable, roughly Breakthrough 6 up to about 55). Earlier challenge levels now count as done.'),
 ('2026-12-11','Cleanup','The Lab upgrades (22 one-off Energy upgrades) are gone, incl. the tree item "Archive" (points refunded), the achievement "All Energy Upgrades" became "Collector". The bot needs the same 272 min to the first Infinity (the upgrades only existed after the first Breakthrough).'),
 ('2026-12-11','Visual','Particle Accelerator animation is now a 3D shader scene: two rings cross like at the LHC, two proton bunches accelerate in 4 stages (magnets flash), the camera zooms slowly onto the collision point, the protons (3 coloured quarks each) meet – flash, shock wave and curved particle tracks. The text says everything is sacrificed except Molecules.'),
 ('2026-12-11','Visual','Atom: the nucleus is now simulated in the screen frame of the rotating camera (slow guests no longer pushed it in a wrong direction); the guest no longer stops during a slow fly-by (its recoil is limited to half its own speed); density waves start from the nucleus position at the time they were emitted (4/8/12 s history), so old and new waves interfere.'),
 ('2026-12-11','Visual','Nucleus simulation: the nucleus now sits in a soft anharmonic spring (like an atom in a chain), is pushed by a passing foreign atom with a Coulomb force 1/r² always directly away from it, and is damped. The pass rotates the force direction by about half a turn, so the swing is slightly curved. Computed numerically per event (checked over 300+ events: no NaN, max. deflection 0.26, smooth, back at rest). The foreign atom feels the push as well.'),
 ('2026-12-11','Visual','Galaxy and Black Hole stages redone: nebula backdrop, deep-field galaxies, diffraction cross (galaxy); nebula, photon-ring glow and jets (black hole). Five events each, one every ~30 s: Galaxy – supernova shell, pulsar beams, dwarf galaxy fly-by with tidal tail, AGN jet, lensing arcs; Black hole – tidal disruption, disk flare, jet outburst, gravitational waves, star behind the hole (Einstein ring).'),
 ('2026-12-11','Visual','Planetary system events (comet, meteor shower, solar flare, planet transit, asteroid impact) and five special atom events (ionisation, Rabi oscillation, tunnelling, spin flip, pair production), now more frequent and rotating so every type shows up within minutes. Photons can excite the 5g and 6h orbitals.'),
 ('2026-12-10','QoL','Auto-buyer buys instantly. The Formula Lab has its own auto-buyer: it buys the best affordable variable, and another one only if that does not delay the best target (shows "saving for …"). Formula chart rescales (starts just under the current value, zooms out as it grows); numbers update every frame; "New best" is a one-time popup; best φ and ×10 timer sit in the header row.'),
 ('2026-12-10','Balance','Particle Accelerator recommendation raised to ×4. Inspiration tree after Antimatter-Dimensions-style: Curiosity (Energy × play time^0.15) and Pioneers I–IV (generator pairs, scale with Breakthroughs). Bot (autobuyer from start): first Infinity about 4.5 h; playtests FT2 48, FT3 71, FT7 135, FT11 198, FT12 214 min vs bot 48, 73, 142, 200, 215.'),
 ('2026-12-09','Content','Time-to-Infinity table replaced by a realistic player model: auto-buyer from the start, Finetuning pressed by hand after a reaction time, Particle Accelerator by its recommendation, Formula Lab upgrades and Publish at ×10 of the best φ. The bot matches the first real playtest (FT2 at ~50 min, FT3 at ~75 min). Ignoring the Formula Lab does not reach Infinity within 10 h – it is part of the pace by design.'),
 ('2026-12-09','UI','New "How to Play" tab (chapters unlock step by step, NEW badges), Finetuning and Particle Accelerator as a card column beside the toolbar (wide screens), bigger and livelier popups, the atom acts as a light source (soft rim light and glow on the panels, option "Light & shadows") and a small orbital name (1s … 4f) top right of the canvas.'),
 ('2026-12-09','Visual','Atom scene events: every ~40–55 s something happens – a foreign atom (own speed, any direction, direct hit / grazing / miss, Coulomb repulsion and recoil of the nucleus), a photon as a wave packet (colour = energy = 1–3 orbital steps; the cloud climbs the orbitals step by step and later emits the same colour again), or a fast fly-by. Shooting stars in the background work again with the WebGL scene.'),
 ('2026-12-09','Cleanup','Removed dead code (unused test knobs bShift/gb0/gb1/gbMax/bqg, unused functions, the abandoned two-centre orbital event, the old photon shock wave). Verified: nine bot runs give exactly the same times before and after.'),
 ('2026-12-09','Content','Guide updated: Time Dilation removed from the flow chart and key numbers, Formula Lab shown as a side system, the bot table now shows the variants to the first Infinity.'),
 ('2026-12-09','UI','Formula tab tidied up: the long intro is behind an ⓘ, a "slot machine" box shows both bonuses (generators per 10, Time Warp step) with 20 decimals that change live, the formula is one line, and the chart now plots total φ of this Publish over time (linear, auto-scaling axes, glowing area, comet tail, "×10 every …" take-off factor with ▲ when accelerating, NEW BEST when you beat your record). Publish shows the extra multiplier, not the new total, plus a short timing hint (good from ×10 of your best φ).'),
 ('2026-12-09','Balance','Time Dilation removed (code behind the switch noTD, achievements about it replaced by Time Warp steps, start-of-run gifts no longer include it). Instead the Formula Lab adds 5 % of its bonus to the Time Warp step. Bot, first Infinity: 5.2 h (old default 5.4 h). Bot win after Infinity about 40 h instead of 52 h – deliberately left for later.'),
 ('2026-12-09','QoL','New auto-buyer with fixed priorities (whole game): first 10 of Gen 1 one by one, then whatever the next Finetuning needs, new generator, Gen 1 to the next ten, Time Warp, upgrades, other generators ascending. Option "Auto-buyer from the start" turns it on before Infinity – it never buys Finetuning, Accelerator or Publish.'),
 ('2026-12-09','Balance','Particle Accelerator weaker: exponent 2 → 1.5, S-curve bump ×21 → ×9; recommended collision at ×5 for the first, ×2 afterwards (bar glows then). It is now a slim bar in the bottom strip above Finetuning, same design as those cards, whole bar is the button. It needs the 8th generator to be owned.'),
 ('2026-12-09','Balance','Molecule price factor per 10 back to 1e15 (as in Antimatter Dimensions). Bot first Infinity 5.15 → 5.40 h at that time.'),
 ('2026-12-09','UI','Ambient sound is now a deep bass drone: two tones about 0.38 Hz apart (the density-wave rate of the visualisation) beat against each other, plus a quiet octave and brown-noise rumble. UI text can no longer be selected, tooltips no longer flicker (only rewritten when changed and frozen while hovered), the page scrollbar is hidden, the Time Warp and multiplier readouts show more decimals.'),
 ('2026-12-09','Content','Bot tooling: formula purchases now pick the variable with the best φ-rate gain per φ and buy every step; first Infinity 5.21 h → 4.62 h (bot).'),
 ('2026-12-09','Balance','Fractures re-balanced (bot-measured win times, not hand-played): exponents Energy 30, Inspiration 8, Tempo 0.012. Split over all three 53.0 h, Inspiration only 57.8 h, Tempo only 58.1 h, Energy only 58.6 h, no Fractures 62.1 h – so the pure paths are about equal and mixing is best. Tempo was too strong before.'),
 ('2026-12-09','Fix','Particle Accelerator needs the 8th generator to be owned: it only boosts that generator, and before this change you could sacrifice after a Time Dilation without it and stall your production.'),
 ('2026-12-09','UI','Formula Lab chart is now a small moving window (about 2 decades around the current φ): the point stays at ~70 % width while the curve scrolls and both axes (ticks and labels) shift continuously.'),
 ('2026-12-09','New system','Infinity Fractures (tab + 💠 box in the top bar, after Break Infinity): every Breakthrough gives 1 + (lg − 308)/20 shards (×1.5 Shard Magnet, ×2 Shard Vault). Spread them freely (re-spreading is free) over Energy (1+n)^7, Inspiration gain (1+n)^4.5, Tempo = game speed (1+n)^0.03; Prism / Deep Prism make every path +10 % stronger. Shards survive every prestige. Bot test of the paths (win time): Tempo 51 h, split 51 h, Inspiration 57 h, Energy 60 h, none ≈ 62 h – Tempo is the strongest because game speed compresses every phase. Not hand-played.'),
 ('2026-12-09','Balance','Eternity bonuses toned down: no direct Energy multiplier any more. Instead the milestone base (×2 per 10 bought) rises by 0.008·ln(1 + Breakthroughs) and 0.012 per Eternity; Inspiration gain ×10 per Eternity. New upgrades: Inspiration tree Shard Magnet / Echo / Prism (after the Break), Eternity tree Echo Chamber (memory +0.10) / Shard Vault / Deep Prism. Particle Accelerator now resets with Finetuning and Time Dilation. First Breakthrough onwards every run starts with 100 Energy. Formula chart follows the curve live (view grows with φ, solid = so far, dashed = outlook).'),
 ('2026-12-09','Balance','Passive milestone bonuses (never reset): every Breakthrough ×1.02 Energy (up to 1000), every Eternity ×1e25 Energy and ×1e6 Inspiration gain; after the Break the best φ also boosts Inspiration gain ((1+log10 φ)²). Eternity memory: after an Eternity you keep 10^(308·(0.40 + 0.10·Eternities)) Inspiration (max 0.85), so every cycle starts further ahead. Beyond-Infinity challenges (e1/e2/e3/e6) now unlock with Break Infinity instead of the first Eternity (goal = max(700, record lg) × factor). Theory of Everything costs 15 Eternity Points (was 2). Bot (auto-prestige when gain ≥ ×1000 or after 20 min and ≥ ×2): Break ≈ 30 h, Eternities at 36 / 45 / 52 / 57 / 61 h, win ≈ 61 h; cycles 9 h → 7 → 5 → 3.5 h (faster each time, as intended). Earlier flat 85–91 h came from a bot waiting hours for ×1000 near the Inspiration cap. Not hand-played.'),
 ('2026-12-08','Structure','Challenges are now walls: fixed goals (log10 Energy), 2 levels each, best-so-far bar on every card, and ALL of them are required for Break Infinity (12 levels). New challenge Standstill (no Time Warp, Accelerator idle; reward Time Warp Memory: keep 15 %/30 % of your Time Warp steps after a Breakthrough). Sprinter/Penny Pincher/Naked Run are time-limited because a normal run already reaches 1e300 once you are strong. Every cleared level pays an Inspiration bounty (3 × level). Old saves: 3 levels map to 2 (1→1, 2/3→2).'),
 ('2026-12-08','New features','Run-start upgrades: Warm-up (8 Time Warp steps, 3 💡), Quick Hands (3 Finetunings, 7 💡), Preheated Lab (30 steps, 14 💡), Afterburner (Paradigm, +25 steps), Time Capsule (Nobel, +40), Singular Warm-up (Big Bang, +120). Auto-Breakthrough default is now ×1000 instead of ×2. Bot (cheapest-10-pack, human reaction 1.5 s): Break Infinity at ≈ 30 h, first Eternity ≈ 69 h with ×2 but ≈ 39 h with ×1000, win ≈ 85–91 h. Threshold ×10 or ×1e6 and above are slower – ×1000 is the sweet spot of the bot test. Not hand-played.'),
 ('2026-12-08','Balance','Formula Lab effect now grows towards the end: the curve slope scales with ln(1 + Inspiration total) (0.8) and every Publish adds a direct +0.04·√publishes. Bot, 12 consecutive Breakthroughs: 33.3 h without the Lab → 25.4 h with it (−24 %); the saving stays ≈ −27 % in run 2 and run 12 (before: −15 % → −6 %). Formula tab shows the bonus curve (● now, ○ after next Publish, dashed = Publish threshold).'),
 ('2026-12-08','Content','40 new achievements (64 → 104, five new rows): Formula Lab, generators, speed and tuning, prestige depth, dedication. Each is ×1.03, each full row ×1.25 – not yet re-measured. Generator tooltip lists all factors one per line (Finetuning, Time Dilation, 10 bought, φ, Accelerator, Upgrades, Achievements, Skill tree …) with 4 decimals.'),
 ('2026-12-08','Measurement','Human-like bot (1.5 s reaction, ≤3 actions per step, manual buying until automation unlocks). First Breakthrough: cheapest 10-pack first 4.8 h; your fixed order (new gen → 10× Gen 1 → Tick → 10× Gen 2 … → Gen 8, skipping what cannot be paid at once) 5.9 h. Whole game (bot, no projects/fields): first Paradigm ≈ 25 h, Nobel ≈ 38 h, Big Bang ≈ 43 h, first Eternity ≈ 73 h, win ≈ 96 h – the grind between Big Bang and Eternity (~1,200 runs) dominates and is probably too long. Not hand-played.'),
 ('2026-12-08','New system','Formula Lab (tab unlocked at the 3rd Finetuning or the first Breakthrough): φ̇ = 0.03 · c₁ · c₂ · q · (one variable per prestige layer: r, s, t, u, v) · Publish factor. Best φ raises the multiplier per 10 generators by 0.03 · (1 + 0.25 · layers) · y^0.7 with y = log10(1+φ) − 2.5 – no cap, the curve alone limits it. Publish resets the run, keeps the best φ and speeds the formula up by (1 + best)^0.12. Bot (first run, buys every 5 min): 8.27 h → 7.65 h; never buying: 8.18 h. φ shown in the top bar; tabs get a dot when something affordable is waiting.'),
 ('2026-12-08','Structure','Card system removed completely (packs, binder, variants, set bonuses, Card Ban challenge, 23 card/pack tree upgrades, achievement rows 9–11). Saves are migrated: tree points refunded, 64 achievements remain. Planned replacement: a parallel formula sub-game that raises the multiplier per 10 generators.'),
 ('2026-12-08','UI','GUI scale: detected once on the very first start, afterwards a slider in Options (70–160 %). Numbers use monospace with fixed decimals and smooth interpolation; Time Warp is a generator-style row with a separator; Finetuning card shows “×2 Generator 1–n” (staggered like AD).'),
 ('2026-12-08','Structure','Currency renamed Knowledge → Energy; orbitals now real hydrogen orbitals; background stars thinned and sharpened.'),
 ('2026-12-08','Balance','Molecule price factor per 10 set to 1e14 (AD: 1e15) to even out the Finetuning 7→8 phase; Particle Accelerator gets an S-curve bonus (×1…×21 between 1e50 and 1e80 sacrificed Quarks).'),
 ('2026-12-08','Achievements','64 achievements in 8 themed rows of 8; ×1.03 each (multiplicative) and ×1.25 per completed row; special rewards for generators, accelerator, all generators.'),
 ('2026-12-07','Balance','Generator price factors per 10 aligned with AD (1e3, 1e4, 1e5, 1e6, 1e8, 1e10, 1e12; Molecule 1e14); Time Warp ×1.125 per step, Time Dilation +0.02; Finetuning ×2 staggered per generator.'),
 ('2026-12-07','UI','Whole game in English; Finetuning / Time Dilation cards at the bottom with requirement + bonus; locked generators hidden; header full width.'),
]
cl=''.join(f'<tr><td class="num">{d}</td><td>{escape(k)}</td><td>{escape(t)}</td></tr>' for d,k,t in changes)

html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lab of Wonders – Flowchart &amp; Guide</title>
<meta name="claude:search" content="A living guide and flowchart for the idle game Lab of Wonders. It shows the loop of one run, the prestige layers, what multiplies Energy production, how long each stage takes (measured with a simulation bot) and a change log. Resembles design documentation for an Antimatter Dimensions style incremental game.">
<style>
:root{{--bg:#0b1018;--panel:#121a26;--line:#243246;--txt:#e6edf5;--muted:#8fa1b8;--acc:#5cc9ad;--or:#f0a35e}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--txt);font:15px/1.55 system-ui,Segoe UI,Roboto,sans-serif}}
main{{max-width:1080px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{font-size:18px;margin:38px 0 8px;color:var(--acc)}}p{{margin:6px 0;color:var(--muted)}}
.panel{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:10px 0}}
figure{{margin:10px 0}}figcaption{{color:var(--muted);font-size:13px;margin-top:6px}}
svg{{width:100%;height:auto;color:var(--txt)}}
.node rect{{fill:#101826;stroke:var(--line);stroke-width:1.4}}.node.acc rect{{stroke:var(--acc)}}.node.gate rect{{stroke:var(--or)}}.node.goal rect{{stroke:var(--acc);fill:#10241f}}.node.opt rect{{stroke-dasharray:5 4;stroke:var(--muted)}}
.t{{font:600 13px system-ui;fill:var(--txt)}}.s{{font:11.5px system-ui;fill:var(--muted)}}.l{{font:11px system-ui;fill:var(--acc)}}
.edge{{fill:none;stroke:currentColor;stroke-width:1.5;opacity:.85}}.edge.dash{{stroke-dasharray:5 4;opacity:.6}}
table{{width:100%;border-collapse:collapse;font-size:14px}}td,th{{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:500}}
.num{{white-space:nowrap;font-variant-numeric:tabular-nums}}.bar{{height:10px;border-radius:5px;background:linear-gradient(90deg,var(--acc),#3e8f7c)}}
.legend span{{display:inline-block;margin-right:14px;font-size:13px;color:var(--muted)}}.legend i{{display:inline-block;width:12px;height:12px;border:1.5px solid;border-radius:3px;margin-right:5px;vertical-align:-2px}}
</style></head><body><main>
<h1>Lab of Wonders – Flowchart &amp; Guide</h1>
<p>Living document: updated whenever something fundamental in the game changes. Last update: 2026-12-09 · game version <code>1796860112-2520</code>.</p>

<h2>1 · One run, step by step</h2>
<div class="panel legend"><span><i style="border-color:var(--acc)"></i>core / goal</span><span><i style="border-color:var(--or)"></i>gate (requirement, partial reset)</span><span><i style="border-color:var(--muted);border-style:dashed"></i>optional</span><span>dashed arrow = feedback</span></div>
<figure>{svg1}<figcaption>The loop of the first run: generators make Energy, Energy buys more generators, upgrades and Time Warp. Finetunings are the pacing gates and the Formula Lab runs alongside; 1e308 Energy ends the run with a Research Breakthrough.</figcaption></figure>
<p><b>Resets.</b> Finetuning resets generators and Energy (not Time Warp). Breakthrough resets the whole run; Inspiration, the Inspiration tree and achievements stay.</p>

<h2>2 · Time to the first Infinity (simulation)</h2>
<div class="panel"><p>Measured with a simulation bot that plays like a realistic player <b>with the auto-buyer on from the start</b>: it presses Finetuning by hand after a reaction time, collides in the Particle Accelerator when the card recommends it (×4), buys Formula Lab upgrades (smartly or cheapest first) in a fixed interval and publishes at ×10 of the best φ. Two real playtests: first Infinity 3 h 45 min (hand-played), FT2 at 48 min and FT3 at 71 min (the bot: 52 and 73 min). The table was measured with an older balance (before the instant auto-buyer, PA ×4 and the formula auto-buyer); the current bot needs about 4.5 h. Treat it as a comparison between play styles; later layers are not measured here.</p>
<table><tr><th>Play style</th><th>Time to 1e308</th><th style="width:34%"></th></tr>{tr}</table>
<p>Finding: a second Time Dilation made the bot <i>slower</i> (it resets all Finetunings for ×1.5), which is why Time Dilation was removed. Fully measured win time of the bot after Infinity is currently about <b>40 h</b> (was about 52 h with Time Dilation) – post-Infinity balance is still open.</p></div>

<h2>3 · Prestige layers</h2>
<figure>{svg2}<figcaption>Every layer takes the previous layer’s currency as its source, resets everything below it and has its own upgrade tree.</figcaption></figure>
<table><tr><th>Layer</th><th>Unlocks / adds</th></tr>
<tr><td>Breakthrough</td><td>Inspiration tree (incl. Break Infinity), Challenges after 6 Breakthroughs</td></tr>
<tr><td>Paradigm Shift</td><td>Institute (4 roles, 5 projects), Research tab (Culture and 6 fields)</td></tr>
<tr><td>Nobel Prize / Big Bang</td><td>Further trees; higher layers give starting Finetunings</td></tr>
<tr><td>Eternity</td><td>Eternity challenges and tree; Inspiration is capped at 1e308 until then</td></tr></table>

<h2>4 · What multiplies Energy production</h2>
<figure>{svg3}<figcaption>All sources multiply each other, so every new system should be judged by the factor it adds.</figcaption></figure>

<h2>5 · Key numbers (current)</h2>
<div class="panel"><table>
<tr><td>Generator prices</td><td>10, 100, 1e4, 1e6, 1e9, 1e13, 1e18, 1e24 · factor per 10 bought: 1e3, 1e4, 1e5, 1e6, 1e8, 1e10, 1e12, 1e15 (as in AD)</td></tr>
<tr><td>Production</td><td>Gen 1: 1 Energy/s per unit; Gen 2–8: 0.1 per second of the stage below; ×2 per 10 bought</td></tr>
<tr><td>Finetuning</td><td>Req 20 of Gen 4,5,6,7 (then Molecules 20, 35, 50 …); ×2, staggered: Gen d gets it from the d-th Finetuning</td></tr>
<tr><td>Time Dilation</td><td>Removed from the game (code kept behind a switch); the Formula Lab raises the Time Warp step instead</td></tr>
<tr><td>Time Warp</td><td>Step price 1000·10ⁿ; ×1.125 per step + 5 % of the Formula Lab bonus (shown with 5 decimals)</td></tr>
<tr><td>Particle Accelerator</td><td>Factor (1 + lg/10)^1.5 · S-curve bump (up to ×9); recommended: collision from ×4 · achievement rewards, only on the last generator</td></tr>
<tr><td>Achievements</td><td>88 in 11 rows; ×1.03 each, ×1.25 per full row of 8</td></tr>
</table></div>

<h2>6 · Change log</h2>
<div class="panel"><table><tr><th>Date</th><th>Area</th><th>Change</th></tr>{cl}</table></div>
</main></body></html>'''
open('/home/user/lab-of-wonders/flowchart.html','w',encoding='utf-8').write(html)
print(len(html))
