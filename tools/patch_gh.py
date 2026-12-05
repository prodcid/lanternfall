# Mouse controls + the Drowned Captain's Token. Applied by patch16.py after its own edits.
def apply(rep):
    # ================= G. MOUSE CONTROLS: left click strike, right click cast =================
    rep("attack:['KeyX','KeyJ']", "attack:['KeyX','KeyJ','Mouse0']", 'map lmb')
    rep("cast:['KeyV','KeyK']", "cast:['KeyV','KeyK','Mouse2']", 'map rmb')
    rep("addEventListener('pointerdown',auInit);",
        "addEventListener('pointerdown',auInit);\naddEventListener('mousedown',e=>{const c='Mouse'+e.button;if(!K[c])KP[c]=1;K[c]=1});addEventListener('mouseup',e=>{K['Mouse'+e.button]=0});addEventListener('contextmenu',e=>e.preventDefault());addEventListener('blur',()=>{K.Mouse0=0;K.Mouse2=0});", 'mouse listeners')
    rep("'MOVE ARROWS/WASD   JUMP Z/SPACE   STRIKE X   DASH C   CAST V'",
        "'MOVE ARROWS/WASD  JUMP Z/SPACE  STRIKE X/L-CLICK  DASH C  CAST V/R-CLICK'", 'hint')

    # ================= H. THE DROWNED CAPTAIN'S TOKEN =================
    rep("hold:1.25}];", "hold:1.25},{n:\"DROWNED CAPTAIN'S\",v:[0,0],coins:0,glow:'#7affd0',lt:'120,255,210',hold:2.4}];", 'chest tier 3')
    rep("lock:'#ff4060'}][t];", "lock:'#ff4060'},{b:'#2a4a48',b2:'#16302e',bh:'#4a7a70',band:'#a88a40',bandL:'#e8d080',lock:'#7affd0'}][t];", 'chest pal 3')
    rep("if(t===2){px(bg,5,5,'#fff6c8');px(lg,10,2,'#fff6c8')}return CHS[t]",
        "if(t===2){px(bg,5,5,'#fff6c8');px(lg,10,2,'#fff6c8')}if(t===3){for(const[a,b2]of[[2,7],[5,8],[11,6],[15,7],[16,3]])px(bg,a,b2,'#c8d8c0');for(const[a,b2]of[[5,2],[12,3],[15,2]])px(lg,a,b2,'#c8d8c0');px(bg,8,2,'#16302e');px(bg,9,2,'#16302e');rc(bg,1,8,16,1,'#3a8a70');rc(lg,6,0,6,1,'#5ac0a0')}return CHS[t]", 'chest spr 3')
    rep("wd.chests.push(mkChest(c*16+8,(r+1)*16,t))}}", "wd.chests.push(mkChest(c*16+8,(r+1)*16,t))}captRoll(wd)}", 'capt roll hook')
    rep("function mkChest(x,y,t,boss){", CAPT_JS + "function mkChest(x,y,t,boss){", 'capt fns')
    rep("if(ch.st==='shut'){ch.near=", "if(ch.st==='shut'){if(ch.t===3)captIdle(ch,dt);ch.near=", 'capt idle hook')
    rep("function updateChests(dt){const p=PL;", "function updateChests(dt){const p=PL;if(WD.captFx)captTick(dt);", 'capt tick hook')
    rep("function burstChest(ch){const C2=CHEST[ch.t];", "function burstChest(ch){if(ch.t===3){captBurst(ch);return}const C2=CHEST[ch.t];", 'capt burst hook')
    rep("function drawChests(){", "function drawChests(){if(WD.captFx)drawCaptFx(WD.captFx);", 'capt draw hook')
    rep("c:`rgba(${CHEST[ch.t].lt},${.28*ch.glow})`})}return L}",
        "c:`rgba(${CHEST[ch.t].lt},${.28*ch.glow})`})}if(WD.captFx)L.push({x:WD.captFx.x,y:WD.captFx.y-30,r:100,c:'rgba(120,255,210,.3)'});return L}", 'capt light')
    rep("function sfx(k){if(AU.ctx&&SFX[k])SFX[k]()}", "function sfx(k){if(AU.ctx&&SFX[k])SFX[k]()}\n" + CAPT_SFX, 'capt sfx')
    rep("chests:[0,0,0]}}", "chests:[0,0,0],pass:0}}", 'meta pass')
    rep("function buyItem(it){if(owns(it.id)||META.tokens<it.p)return false;META.tokens-=it.p;",
        "function buyItem(it){const p=META.pass?0:it.p;if(owns(it.id)||META.tokens<p)return false;META.tokens-=p;", 'buy free')
    rep("function buyBundle(b){const p=bundlePrice(b);if(!p||META.tokens<p)return false;META.tokens-=p;",
        "function buyBundle(b){const p0=bundlePrice(b);if(!p0)return false;const p=META.pass?0:p0;if(META.tokens<p)return false;META.tokens-=p;", 'bundle free')
    rep("function priceTag(x,y,p,w,owned,right){if(owned){const s='OWNED';txt(ctx,s,right?x+w-tw(s):x,y,'#6fdc5a',1,'#140c18');return}",
        "function priceTag(x,y,p,w,owned,right){if(owned){const s='OWNED';txt(ctx,s,right?x+w-tw(s):x,y,'#6fdc5a',1,'#140c18');return}if(META.pass){const s='FREE';txt(ctx,s,right?x+w-tw(s):x,y,'#7affd0',1,'#0a2420');return}", 'price free')
    rep("const can=META.tokens>=it.p;", "const can=META.pass||META.tokens>=it.p;", 'can item')
    rep("const can=META.tokens>=p;", "const can=META.pass||META.tokens>=p;", 'can bundle')
    rep("txt(ctx,'TOKENS',x+14,y+6,'#a8885a')}",
        "txt(ctx,META.pass?'PASS':'TOKENS',x+14,y+6,META.pass?'#7affd0':'#a8885a');if(META.pass)rc(ctx,x,y+15,w,1,'#7affd0')}", 'pass badge')

CAPT_JS = r"""/* roughly 1 chapter load in 120 hides the Captain's chest in place of a wooden one. Once found, never again. */
const CAPT_ODDS=1/120;let FORCE_CAPT=false;
function captRoll(wd){wd.capt=false;wd.captSaid=0;wd.captFx=null;if(META.pass&&!FORCE_CAPT)return;if(!(FORCE_CAPT||R()<CAPT_ODDS))return;FORCE_CAPT=false;
 const w=wd.chests.filter(c=>c.t===0),ch=pick(w.length?w:wd.chests);if(!ch)return;ch.t=3;wd.capt=true}
function captIdle(ch,dt){if(!WD.captSaid&&cardT<=0){WD.captSaid=1;toast('A COLD WIND. SOMETHING DROWNED IS NEAR.','#7affd0',3.4);sfx('capbell')}
 if(R()<dt*7)part({x:ch.x+rr(-9,9),y:ch.y-rr(2,14),vx:rr(-4,4),vy:-rr(6,18),life:rr(.8,1.4),c:pick(['#7affd0','#3ac0a0','#c8fff0']),add:true});
 if(R()<dt*.7)part({k:'gl',gl:'skull',x:ch.x+rr(-6,6),y:ch.y-14,vx:rr(-5,5),vy:-14,life:1.4,c:'#7affd0',add:true});
 if(ch.near&&R()<dt*.25)sfx('capbell')}
function captBurst(ch){ch.st='open';ch.lid=0;ch.lv=18;ch.glow=1;META.pass=1;WD.chestsOpened++;saveMeta();
 sfx('capfan');flash('#7affd0',.45);shake(7);hitstop=.14;ringFx(ch.x,ch.y-10,'#7affd0',48,.7,2);ringFx(ch.x,ch.y-10,'#f0d080',30,.5,2);
 burst(ch.x,ch.y-10,40,['#ffffff','#7affd0','#f0d080','#3ac0a0'],160,{add:true});
 for(let i=0;i<14;i++)part({k:'gl',gl:'coin',x:ch.x+rr(-8,8),y:ch.y-12,vx:rr(-80,80),vy:rr(-190,-80),g:240,drag:1.2,life:rr(.9,1.5),c:'#f0d080',add:true});
 WD.captFx={t:0,x:ch.x,y:ch.y-14,said:0};toast("THE DROWNED CAPTAIN'S TOKEN",'#7affd0',3)}
function captTick(dt){const f=WD.captFx;f.t+=dt;if(R()<.5)part({x:f.x+rr(-10,10),y:f.y-30+rr(-10,10),vx:rr(-20,20),vy:rr(-30,-5),life:.6,c:pick(['#7affd0','#f0d080','#ffffff']),add:true});
 if(f.t>2.8&&!f.said){f.said=1;toast('THE ITEM SHOP IS YOURS. EVERYTHING IS FREE.','#f0d080',3.6);sfx('fanfare')}if(f.t>4.6)WD.captFx=null}
function drawCaptFx(f){const t=f.t,rise=easeOut(Math.min(1,t/1.1))*34+(t>3.8?(t-3.8)*(t-3.8)*120:0),x=Math.round(f.x),y=Math.round(f.y-rise+Math.sin(t*3)*1.5),a=t>3.8?Math.max(0,1-(t-3.8)/.8):1;
 ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<10;i++){const an=i/10*6.283+t*.6,L=22+Math.sin(t*4+i)*5;ctx.globalAlpha=a*(i%2?.12:.2);ctx.fillStyle=i%2?'#f0d080':'#7affd0';ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+Math.cos(an-.07)*L,y+Math.sin(an-.07)*L);ctx.lineTo(x+Math.cos(an+.07)*L,y+Math.sin(an+.07)*L);ctx.fill()}
 ctx.globalAlpha=a*.3;disc(ctx,x,y,11,'#7affd0');ctx.globalCompositeOperation='source-over';ctx.globalAlpha=a;
 const sx=Math.cos(t*5),w=Math.max(1,Math.round(Math.abs(sx)*7));ctx.fillStyle='#140c18';ctx.fillRect(x-w-1,y-6,w*2+2,13);ctx.fillRect(x-w,y-7,w*2,15);
 ctx.fillStyle='#8a6a28';ctx.fillRect(x-w,y-6,w*2,13);ctx.fillStyle='#d8a848';ctx.fillRect(x-w+1,y-5,Math.max(1,w*2-2),11);ctx.fillStyle='#f8e098';ctx.fillRect(x-w+1,y-5,Math.max(1,w-1),2);
 if(w>=5){if(sx>0){ctx.fillStyle='#3a2410';ctx.fillRect(x-2,y-3,5,3);ctx.fillRect(x-1,y,3,2);ctx.fillStyle='#7affd0';ctx.fillRect(x-1,y-2,1,1);ctx.fillRect(x+1,y-2,1,1)}
  else{ctx.fillStyle='#3a2410';ctx.fillRect(x,y-4,1,8);ctx.fillRect(x-2,y-3,5,1);ctx.fillRect(x-3,y+2,7,1);ctx.fillRect(x-3,y+1,1,1);ctx.fillRect(x+3,y+1,1,1)}}
 ctx.restore()}
"""

CAPT_SFX = r"""SFX.capbell=()=>{const f=196;for(const[m,v,d]of[[1,.09,2.6],[2.76,.05,1.6],[5.4,.025,.9],[.5,.06,3]])tone({type:'sine',f:f*m,d,a:.004,v,rev:.8,pan:-.2});tone({type:'triangle',f:f*1.003,d:2.2,v:.04,rev:.8,pan:.2});noise({ft:'bandpass',f:420,f2:260,d:2.4,a:.6,v:.05,q:.6,rev:.6})};
SFX.capfan=()=>{SFX.capbell();noise({ft:'lowpass',f:3200,f2:120,d:.6,v:.42});tone({type:'sine',f:82,f2:36,d:.6,v:.36});
 [[57,60,64],[53,57,60],[55,59,62],[57,61,64,69]].forEach((ch,i)=>ch.forEach(n=>{for(const pn of[-.5,.5])tone({type:'sawtooth',f:mf(n),d:i===3?2.2:.5,a:.04,v:.018,at:.25+i*.42,lp:1800,det:pn*10,rev:.7,pan:pn})}));
 [69,72,76,81,88].forEach((n,i)=>tone({type:'square',f:mf(n),d:.5,v:.035,at:1.5+i*.08,lp:3000,rev:.6}))};"""
