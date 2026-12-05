# MASTERY CONTENT (expansion step 8 — docs/EXPANSION_PLAN.md §6)
#  - a hidden TRIAL LANTERN in every chapter: a timed ghost course over the chapter's own checkpoints
#    (two new challenges per chapter: TRIAL RUNNER silver, GHOST PACE gold)
#  - mastery cosmetics per chapter: LV2 trail, LV5 lantern, LV8 outfit, LV10 prestige outfit (earn-only, never sold)
#  - LV7 camp trophy on a shelf beside the Mastery Board; LV10 gold crest on the chapter card
#  Not in this step: new secret rooms inside the chapters (needs hand edits to each chapter's geometry).

JS = r"""
/* ============================== MASTERY CONTENT (tools/patch_mastery2.py) ============================== */
/* ---- earn-only cosmetics (rarity 3-5, flagged mast so the shop never lists them) ---- */
const MCOS=[
 {trail:['mossmote','MOSS MOTES',{ts:'flutter',gc:'#7fe07a',cols:['#b8f0a0','#5ab84a','#2a5a2a'],ring:'#b8f0a0',d:'MOSSGROVE REMEMBERS WHO WALKED IT.'}],
  lantern:['mossjar','MOSS JAR',{k:'crystal',fr:'#6a9a4a',fr2:'#2a4a20',gl:'#a8f080',fl:['#f0ffe0','#8ad060'],lt:[160,240,120],d:'SOMETHING GREEN GROWS INSIDE. IT HUMS.'}],
  outfit:['grovekeeper','GROVEKEEPER',{pal:{cloak:'#3a6a2a',scarf:'#d8c070',hood:'#2a4a20',hat:'antlers',hc:'#8a6a3a'},d:'THE TREES NOD WHEN YOU PASS.'}],
  prestige:['mossking','MOSS SOVEREIGN',{pal:{cloak:'#1e3a18',scarf:'#ffd84a',hair:'#e8f0c0',tunic:'#2a4a20',hat:'antlers',hc:'#e8d080',long:1,stars:1},d:'MOSSGROVE MASTERED. EVERY ROOT KNOWS YOUR NAME.'}]},
 {trail:['glimmerwake','GLIMMERWAKE',{ts:'sparkle',gc:'#9af0ff',cols:['#e8ffff','#9af0ff','#3a7a9a'],ring:'#e8ffff',d:'THE DEEP SPARKLES BEHIND YOU.'}],
  lantern:['geode','GEODE LAMP',{k:'crystal',fr:'#5a4aa0',fr2:'#2a2050',gl:'#9af0ff',fl:['#ffffff','#9af0ff'],lt:[150,230,255],d:'CRACKED OPEN AT THE BOTTOM OF THE WORLD.'}],
  outfit:['delver','DEEP DELVER',{pal:{cloak:'#2a3a5a',scarf:'#9af0ff',hat:'goggles',hc:'#8a7a5a',hc2:'#9af0ff'},d:'GOGGLES ON. LIGHTS LOW. DOWN.'}],
  prestige:['glimmersage','GLIMMER SAGE',{pal:{cloak:'#141e3a',scarf:'#e8ffff',hair:'#e8ffff',tunic:'#2a3a5a',hat:'halo',hc2:'#9af0ff',long:1,stars:1},d:'GLIMMERDEEP MASTERED. THE CRYSTALS SING BACK.'}]},
 {trail:['briartrail','BRIAR TRAIL',{ts:'fall',gc:'#c83a3a',cols:['#ff7a7a','#8a2a2a','#3a5a2a'],ring:'#ff9a9a',d:'PETALS AND THORNS, IN THAT ORDER.'}],
  lantern:['thornlamp','THORN LAMP',{k:'heart',fr:'#5a1a2a',fr2:'#2a0a14',gl:'#ff4a6a',fl:['#ffe0e8','#ff4a6a'],lt:[255,90,120],d:'IT BEATS. YOU TRY NOT TO THINK ABOUT IT.'}],
  outfit:['thornknight','THORN KNIGHT',{pal:{cloak:'#5a1a2a',scarf:'#c8c8d0',hat:'helm',hc:'#8a8a9a',hc2:'#ff4a6a'},d:'ARMOUR GROWN, NOT FORGED.'}],
  prestige:['briarlord','BRIAR SOVEREIGN',{pal:{cloak:'#2a0a14',scarf:'#ff4a6a',hair:'#1a0a0a',tunic:'#5a1a2a',hat:'hoodhorns',hc:'#3a1a1a',long:1},d:'THORNSPIRE MASTERED. THE BRIARS BOW.'}]},
 {trail:['brinewake','BRINE WAKE',{ts:'drip',gc:'#4ab0c0',cols:['#c8f8ff','#4ab0c0','#1a4a5a'],ring:'#c8f8ff',d:'YOU NEVER QUITE DRY OFF.'}],
  lantern:['captlamp',"CAPTAIN'S LAMP",{k:'bottle',fr:'#c8a050',fr2:'#5a3a1a',gl:'#4ae0d0',fl:['#e8fff8','#4ae0d0'],lt:[90,230,210],d:'THE CAPTAIN LEFT IT LIT. YOU KEPT IT THAT WAY.'}],
  outfit:['tidecaller','TIDECALLER',{pal:{cloak:'#1a4a5a',scarf:'#f0d8b0',hat:'tricorn',hc:'#1a2a3a',hc2:'#e0b050'},d:'THE SEA ANSWERS. RUDELY, BUT IT ANSWERS.'}],
  prestige:['drowned','THE DROWNED',{pal:{cloak:'#0e2a34',scarf:'#7affd0',hair:'#c8f8ff',tunic:'#1a4a5a',hat:'divehelm',hc:'#8a7a4a',long:1},d:'SUNKEN SHORE MASTERED. THE TIDE IS YOURS.'}]},
 {trail:['arcwake','ARC WAKE',{ts:'streak',gc:'#ffe070',cols:['#ffffff','#ffe070','#4a8aff'],ring:'#ffffff',d:'THE AIR SMELLS LIKE A STORM FOR AN HOUR.'}],
  lantern:['stormglass','STORMGLASS',{k:'potion',fr:'#8a9ab0',fr2:'#3a4250',gl:'#ffe070',fl:['#ffffff','#7ab0ff'],lt:[200,220,255],d:'A THUNDERHEAD IN A JAR. KEEP THE LID ON.'}],
  outfit:['stormrider','STORMRIDER',{pal:{cloak:'#2a3a5a',scarf:'#ffe070',hat:'goggles',hc:'#5a5a6a',hc2:'#ffe070'},d:'BUILT FOR WIND THAT WANTS YOU GONE.'}],
  prestige:['enginebreaker','ENGINEBREAKER',{pal:{cloak:'#14182a',scarf:'#ffe070',hair:'#ffffff',tunic:'#2a3a5a',hat:'paladin',hc:'#c8c8d0',hc2:'#ffe070',long:1,stars:1},d:'THE STORMWORKS MASTERED. THE ENGINE IS QUIET NOW.'}]}];
const MCOS_LV={2:['trail',3],5:['lantern',3],8:['outfit',4],10:['prestige',5]};
MCOS.forEach(set=>{for(const k in set){const[id,n,o]=set[k],slot=k==='prestige'?'outfit':k,r={trail:3,lantern:3,outfit:4,prestige:5}[k];add(slot,id,n,r,Object.assign({mast:1},o))}});
function mCosAt(li,l){const e=MCOS_LV[l];return e&&MCOS[li]?MCOS[li][e[0]][0]:null}
{const o=mReward;mReward=function(li,l){const r=o(li,l);const c=mCosAt(li,l);if(c)r.cos=c;if(l===7)r.trophy=li;return r}}
{const o=grant;grant=function(r,why){o(r,why);if(!r)return;if(r.cos&&IT[r.cos]&&!META.owned[r.cos]){META.owned[r.cos]=1;saveMeta();RTQ.push(['COSMETIC: '+IT[r.cos].n,'#ff9ad0'])}
 if(r.trophy!=null){progMeta();if(!META.trophies)META.trophies={};if(!META.trophies[r.trophy]){META.trophies[r.trophy]=1;saveMeta();RTQ.push(['TROPHY FOR THE CAMP','#ffd84a'])}}}}
/* older saves past those levels get their pieces */
setTimeout(()=>{progMeta();if(!META.trophies)META.trophies={};let ch=false;for(let li=0;li<5;li++){const lv=mLevel(META.mastery[li].xp);for(const l in MCOS_LV)if(lv>=+l){const c=mCosAt(li,+l);if(c&&!META.owned[c]){META.owned[c]=1;ch=true}}if(lv>=7&&!META.trophies[li]){META.trophies[li]=1;ch=true}}if(ch)saveMeta()},0);
Object.assign(MREWARD_NOTE,{2:'TRAIL',5:'LAMP',7:'TROPHY',8:'OUTFIT',10:'PRESTIGE'});

/* ---- trial lanterns ---- */
const TRIAL={on:false,t:0,gi:0,li:null,gates:[],start:null,par:[0,0],found:false};
function trialSetup(){TRIAL.on=false;TRIAL.start=null;TRIAL.gates=[];if(!WD||typeof WD.li!=='number')return;const li=WD.li,b=WD.boss,lim=b?b.gateC*16:1e9;
 const cs=WD.checks.filter(c=>c.x<lim).sort((a,b)=>a.x-b.x);let pts=cs.slice(1,4).map(c=>({x:c.x,y:c.y}));
 if(cs.length<1)return;if(pts.length<2&&WD.exit&&WD.exit.x<lim)pts.push({x:WD.exit.x,y:WD.exit.y});let st={x:cs[0].x+28,y:cs[0].y};
 if(pts.length<2&&cs.length>=2&&WD.start){st={x:WD.start.x+40,y:WD.start.y};pts=cs.slice(0,3).map(c=>({x:c.x,y:c.y}))}if(pts.length<2)return;
 TRIAL.li=li;TRIAL.start=st;TRIAL.gates=pts;let d=0,p=TRIAL.start;for(const g of pts){d+=Math.abs(g.x-p.x)+Math.abs(g.y-p.y)*.6;p=g}
 TRIAL.par=[Math.ceil(d/78+3),Math.ceil(d/100+1.5)]}
{const o=loadLevel;loadLevel=function(i){o(i);trialSetup()}}
{const o=mDefs;mDefs=function(li){const D=o(li);D.push({id:'trial',t:1,n:'TRIAL RUNNER',d:'Find the hidden trial lantern. Beat silver.'},{id:'trialG',t:2,n:'GHOST PACE',d:'Beat the trial lantern at gold pace.'});return D}}
{const o=step;step=function(dt){o(dt);if(!WD||mode!=='play'||!TRIAL.start||WD.li!==TRIAL.li)return;const p=PL,near=(q,rx,ry)=>Math.abs(p.wx-q.x)<(rx||14)&&Math.abs(p.wy-q.y)<(ry||28);
 if(!TRIAL.on){if(!p.dead&&near(TRIAL.start)&&!TRIAL.cool){TRIAL.on=true;TRIAL.t=0;TRIAL.gi=0;sfx('portal');ringFx(TRIAL.start.x,TRIAL.start.y-10,'#9af0ff',30,.5,2);toast('TRIAL  -  SILVER '+fmtT(TRIAL.par[0])+'   GOLD '+fmtT(TRIAL.par[1]),'#9af0ff',2.6)}
  if(TRIAL.cool&&!near(TRIAL.start,40,40))TRIAL.cool=false;return}
 TRIAL.t+=dt;if(p.dead||TRIAL.t>TRIAL.par[0]*2.5){TRIAL.on=false;TRIAL.cool=true;toast('TRIAL FAILED','#c88a8a',1.4);return}
 const g=TRIAL.gates[TRIAL.gi];if(near(g,16,34)){TRIAL.gi++;sfx('select');ringFx(g.x,g.y-12,'#9af0ff',20,.35,1);
  if(TRIAL.gi>=TRIAL.gates.length){TRIAL.on=false;TRIAL.cool=true;const t=TRIAL.t,M=progMeta().mastery[TRIAL.li];M.trial=M.trial?Math.min(M.trial,t):t;saveMeta();
   toast('TRIAL  '+fmtT(t)+(t<=TRIAL.par[1]?'  -  GOLD':t<=TRIAL.par[0]?'  -  SILVER':'  -  TOO SLOW'),t<=TRIAL.par[0]?'#ffd84a':'#c8a0a0',2.6);
   if(t<=TRIAL.par[0])mComplete(TRIAL.li,'trial');if(t<=TRIAL.par[1])mComplete(TRIAL.li,'trialG')}}}}
{const o=drawCamp;drawCamp=function(){o();if(!WD)return;
 if(WD.li==='K'){/* trophy shelf */const x=25*16-6,y=15*16-14,T=META.trophies||{};rc(ctx,x,y,40,2,'#6a4a2a');rc(ctx,x+1,y+2,2,12,'#4a3020');rc(ctx,x+37,y+2,2,12,'#4a3020');
  for(let i=0;i<5;i++){const X=x+2+i*8,Y=y-8;if(!T[i]){rc(ctx,X+1,Y+6,5,2,'#2a2132');continue}
   if(i===0){rc(ctx,X+2,Y+1,3,5,'#7fe07a');rc(ctx,X+1,Y+2,5,2,'#5ab84a');rc(ctx,X+1,Y+6,5,2,'#8a6a3a')}
   else if(i===1){rc(ctx,X+3,Y,1,2,'#e8ffff');rc(ctx,X+2,Y+2,3,4,'#9af0ff');rc(ctx,X+1,Y+6,5,2,'#5a4aa0')}
   else if(i===2){rc(ctx,X+1,Y+3,5,3,'#ff4a6a');rc(ctx,X+1,Y+1,1,2,'#ff4a6a');rc(ctx,X+3,Y,1,3,'#ff4a6a');rc(ctx,X+5,Y+1,1,2,'#ff4a6a');rc(ctx,X+1,Y+6,5,2,'#5a1a2a')}
   else if(i===3){rc(ctx,X+3,Y,1,6,'#c8a050');rc(ctx,X+2,Y+1,3,1,'#c8a050');rc(ctx,X+1,Y+4,1,2,'#c8a050');rc(ctx,X+5,Y+4,1,2,'#c8a050');rc(ctx,X+1,Y+6,5,2,'#1a4a5a')}
   else{rc(ctx,X+1,Y+1,5,5,'#ffe070');rc(ctx,X+2,Y+2,3,3,'#3a4250');rc(ctx,X+3,Y,1,1,'#ffe070');rc(ctx,X+3,Y+6,1,1,'#ffe070');rc(ctx,X+1,Y+6,5,2,'#3a4250')}}
  return}
 if(!TRIAL.start||WD.li!==TRIAL.li)return;const s=TRIAL.start,p=PL,d=Math.hypot(p.wx-s.x,p.wy-s.y);
 if(!TRIAL.on&&d<110){ctx.globalAlpha=Math.min(1,(110-d)/50);const y=s.y-14+Math.round(Math.sin(GT*2)*1.5);rc(ctx,s.x-1,y-6,2,3,'#7a8aa0');rc(ctx,s.x-3,y-3,6,8,'#3a4a60');rc(ctx,s.x-2,y-2,4,6,Math.floor(GT*6)%2?'#9af0ff':'#e8ffff');ctx.globalAlpha=1}
 if(TRIAL.on)TRIAL.gates.forEach((g,i)=>{if(i<TRIAL.gi)return;const nx=i===TRIAL.gi;ctx.globalAlpha=nx?.55+.3*Math.sin(GT*8):.22;for(let k=0;k<16;k++){const a=k/16*6.283;rc(ctx,Math.round(g.x+Math.cos(a)*9),Math.round(g.y-14+Math.sin(a)*12),2,2,'#9af0ff')}ctx.globalAlpha=1})}}
{const o=gatherLights;gatherLights=function(){const L=o();if(WD&&TRIAL.start&&WD.li===TRIAL.li){if(!TRIAL.on&&PL&&Math.hypot(PL.wx-TRIAL.start.x,PL.wy-TRIAL.start.y)<110)L.push({x:TRIAL.start.x,y:TRIAL.start.y-12,r:26,c:'rgba(154,240,255,.2)'});
 if(TRIAL.on){const g=TRIAL.gates[TRIAL.gi];if(g)L.push({x:g.x,y:g.y-14,r:34,c:'rgba(154,240,255,.22)'})}}return L}}
{const o=drawHUD;drawHUD=function(){o();if(!TRIAL.on||mode!=='play')return;const t=TRIAL.t,c=t<=TRIAL.par[1]?'#ffd84a':t<=TRIAL.par[0]?'#cfd8e8':'#c88a8a';rc(ctx,W/2-34,18,68,11,'rgba(10,7,16,.75)');txsC(ctx,'TRIAL '+fmtT(t)+'  '+(TRIAL.gi)+'/'+TRIAL.gates.length,W/2,21,c)}}
"""


def apply(rep):
    # shop never lists mastery cosmetics
    rep("const solo=ITEMS.filter(i=>!i.b&&i.r>=0),hi=sh(ITEMS.filter(i=>i.r>=3))", "const solo=ITEMS.filter(i=>!i.b&&i.r>=0&&!i.mast),hi=sh(ITEMS.filter(i=>i.r>=3&&!i.mast))", 'mastery2: rotation skips mastery items')
    rep("const list=ITEMS.filter(it=>it.s===SLOTS[catSlot].k&&it.r>=0).sort((a,b)=>a.r-b.r||a.p-b.p),per=10", "const list=ITEMS.filter(it=>it.s===SLOTS[catSlot].k&&it.r>=0&&!it.mast).sort((a,b)=>a.r-b.r||a.p-b.p),per=10", 'mastery2: catalog A')
    rep("const list=ITEMS.filter(it=>it.s===SLOTS[catSlot].k&&it.r>=0).sort((a,b)=>a.r-b.r||a.p-b.p),per=8", "const list=ITEMS.filter(it=>it.s===SLOTS[catSlot].k&&it.r>=0&&!it.mast).sort((a,b)=>a.r-b.r||a.p-b.p),per=8", 'mastery2: catalog B')
    # mastery board: 14 rows fit
    rep("D.forEach((c,i)=>{const y=Y+24+i*13,", "D.forEach((c,i)=>{const y=Y+24+i*(D.length>12?11:13),", 'mastery2: board rows')
    rep("const RY=Y+24+D.length*13+5;", "const RY=Y+24+D.length*(D.length>12?11:13)+5;", 'mastery2: board rewards y')
    rep("({RELIC:'RELIC',TITLE:'TITLE',STARSILVER:'STAR'})", "({RELIC:'RELIC',TITLE:'TITLE',STARSILVER:'STAR',TRAIL:'TRAIL',LAMP:'LAMP',TROPHY:'CUP',OUTFIT:'GARB',PRESTIGE:'CREST'})", 'mastery2: ladder notes')
    # chapter card: a gold crest when mastered
    rep("txs(ctx,ml>=10?'MASTERED':'MASTERY '+ml,x+6,y+170+yo,ml>=10?'#ffd84a':'#9af0ff');",
        "txs(ctx,ml>=10?'MASTERED':'MASTERY '+ml,x+6,y+170+yo,ml>=10?'#ffd84a':'#9af0ff');if(ml>=10){const cx=x+w-16,cy=y+6+yo;rc(ctx,cx,cy,10,9,'#ffd84a');rc(ctx,cx+1,cy+9,8,2,'#ffd84a');rc(ctx,cx+3,cy+11,4,2,'#ffd84a');rc(ctx,cx+2,cy+2,6,5,'#8a5a10');rc(ctx,cx+4,cy+3,2,3,'#fff2c8')}", 'mastery2: crest')
    rep("\nlet hudTok=0;", "\n" + JS + "\nlet hudTok=0;", 'mastery2 block')
