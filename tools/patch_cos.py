# New cosmetics: MOTHLIGHT + STORMBREAKER bundles, a standalone drop across all 8 slots,
# and the renderer cases they need. Applied by patch16.py after patch_gh.
def apply(rep):
    # ---------------- particle glyphs ----------------
    rep("bone:['#..#','.##.','#..#']};",
        "bone:['#..#','.##.','#..#'],moth:['##.##','.###.','##.##'],bolt:['..#','.#.','###','.#.','#..']};", 'cos glyphs')

    # ---------------- hats: moth, kasa, plume ----------------
    rep("default:hood();face();fringe();hoodEdge();eyes();blush()}}",
        r"""case'moth':{hood();face();fringe();hoodEdge();eyes();blush();const sw=Math.round(Math.sin(p.t*3)*.6);
  ln(g,hx-2,hy-5,hx-1,hy-9,pc.hcD,1);ln(g,hx-1,hy-9,hx+1+sw,hy-11,pc.hcD,1);px(g,hx-2,hy-8,pc.hcD);px(g,hx,hy-10,pc.hcD);
  ln(g,hx,hy-5,hx+2,hy-9,pc.hc2,1);ln(g,hx+2,hy-9,hx+4+sw,hy-10,pc.hc2,1);px(g,hx+1,hy-8,pc.hc2);px(g,hx+3,hy-10,pc.hc2);px(g,hx+3,hy-8,pc.hc2);px(g,hx+4+sw,hy-10,pc.hc3);
  rc(g,hx-4,hy+2,8,2,pc.hc);for(const xo of[-4,-2,0,2])px(g,hx+xo,hy+4,pc.hc);px(g,hx-3,hy+2,pc.hcL);px(g,hx+1,hy+2,pc.hcL);px(g,hx+3,hy+3,pc.hcD);break}
 case'kasa':{bare();eyes();blush();for(let j=0;j<5;j++){const w=Math.round(7-j*1.6);rc(g,hx-w,hy-4-j,w*2+1,1,j%2?pc.hcD:pc.hc);if(w>1)px(g,hx+w,hy-4-j,pc.hcL)}
  rc(g,hx-7,hy-4,15,1,pc.hc);rc(g,hx-6,hy-3,3,1,pc.hcD);px(g,hx,hy-9,pc.hc2);px(g,hx,hy-10,pc.hc2);px(g,hx-8,hy-3,pc.hc3);px(g,hx-8,hy-2,pc.hc3);if(Math.sin(GT*2.5)>.85)px(g,hx+3,hy-6,'#ffffff');break}
 case'plume':{bare();eyes();blush();const sw=Math.round(Math.sin(p.t*2.6));rc(g,hx-6,hy-5,12,1,pc.hc);px(g,hx+5,hy-6,pc.hc);px(g,hx+6,hy-7,pc.hc);rc(g,hx-3,hy-8,7,3,pc.hc);rc(g,hx-3,hy-6,7,1,pc.hc2);rc(g,hx-2,hy-8,5,1,pc.hcL);
  ln(g,hx-2,hy-8,hx-5,hy-11,pc.hc3,2);ln(g,hx-5,hy-11,hx-9,hy-10+sw,pc.hc3,1);px(g,hx-4,hy-11,lit(pc.hc3,.5));px(g,hx-7,hy-11+sw,shd(pc.hc3,.7));px(g,hx-8,hy-9+sw,shd(pc.hc3,.7));break}
 default:hood();face();fringe();hoodEdge();eyes();blush()}}""", 'cos hats')

    # ---------------- melee: lamphook, hammer, rapier ----------------
    rep("default:pole(-8,13)}}",
        r"""case'lamphook':{pole(-9,14);L(10,-1,10,1,c[2],1);L(14,0,15,1.5,c[2]);L(15,1.5,14.5,3,c[2]);D(13.5,3.5,c[2]);const a=P(13.5,4.5);ln(g,a[0],a[1]-1,a[0],a[1],c[1]);drawFlame(g,a[0],a[1]+3,2,[c[2],c[3],'#ffffff']);break}
 case'hammer':{L(-3,0,8,0,c[1],2);D(-4,0,c[2]);for(let k=8;k<=11;k++)L(k,-3.5,k,3.5,c[0],1);L(9.5,-3.5,9.5,3.5,c[2]);L(11,-3,11,3,c[3]);D(8,-3.5,shd(c[0],.7));D(8,3.5,shd(c[0],.7));
  if(m.zap&&Math.sin(t*13)>.2){const s=Math.sin(t*31)>0?1:-1;D(12.5,-2*s,c[2]);D(13.5,-1*s,c[3]);D(12.5,0,c[2]);D(13.5,1*s,c[3]);D(12.5,2.5*s,c[2])}break}
 case'rapier':{L(-2,0,.5,0,c[1],2);D(-3,0,c[2]);L(1,-2,1,2,c[2]);L(1,2,-1.5,2.5,c[2]);L(-1.5,2.5,-2,1,c[2]);L(1.5,0,17,0,c[0],1);D(17.5,0,c[3]);if(Math.sin(t*4)>.7)D(9,-1,'#ffffff');break}
 default:pole(-8,13)}}""", 'cos melee')

    # ---------------- lanterns: cocoon, bottle ----------------
    rep("default:rc(g,x-2,y-2,5,6,L.fr2);rc(g,x-1,y-1,3,4,f)}}",
        r"""case'cocoon':{const sm=Math.sin(t*2.2)>0?L.gl:f;px(g,x,y-4,L.fr2);px(g,x,y-3,L.fr2);ell(g,x,y+1,2,3,L.fr);rc(g,x-2,y,5,1,sm);rc(g,x-1,y+2,3,1,sm);px(g,x,y-1,sm);px(g,x-1,y-2,'#ffffff');px(g,x+2,y+2,L.fr2);px(g,x,y+4,L.fr2);break}
 case'bottle':{rc(g,x-1,y-4,3,1,L.fr2);rc(g,x-1,y-3,3,1,L.fr);rc(g,x-2,y-2,5,6,L.fr);rc(g,x-1,y-1,3,4,L.gl);px(g,x-2,y-1,'#ffffff');
  if(L.zap){if(Math.floor(t*12)%3){px(g,x+1,y-1,f);px(g,x,y,f);px(g,x+1,y+1,f);px(g,x,y+2,f)}}else for(let i=0;i<3;i++)px(g,x-1+i,y+2-((Math.floor(t*4)+i*2)%4),f);break}
 default:rc(g,x-2,y-2,5,6,L.fr2);rc(g,x-1,y-1,3,4,f)}}""", 'cos lanterns')

    # ---------------- back: drums, balloon ----------------
    rep("case'orbit':{const a=t*3,",
        r"""case'drums':{if(ph)return;const cx=S[0]-3,cy=S[1]-4,r=9,w=Math.sin(t*1.5)*.08;for(let a=1.9;a<=4.4;a+=.12)px(g,cx+Math.cos(a+w)*r,cy+Math.sin(a+w)*r,c[2]);
  for(let i=0;i<5;i++){const a=1.95+i*.6+w,dx=Math.round(cx+Math.cos(a)*r),dy=Math.round(cy+Math.sin(a)*r);disc(g,dx,dy,2,c[0]);px(g,dx,dy,c[1]);px(g,dx-1,dy-1,lit(c[0],.35));px(g,dx+1,dy+2,c[2])}return}
 case'balloon':{if(ph)return;const bx=Math.round(S[0]-7+Math.sin(t*1.7)*1.5),by=Math.round(S[1]-18+Math.sin(t*2.3));ln(g,S[0]-2,S[1]+1,bx-1,S[1]-8,'#e8e0d0');ln(g,bx-1,S[1]-8,bx,by+5,'#e8e0d0');
  ell(g,bx,by,3,4,c[0]);rc(g,bx-1,by+3,3,1,c[1]);px(g,bx+2,by+1,c[1]);px(g,bx+2,by+2,c[1]);px(g,bx-1,by-2,c[2]);px(g,bx-2,by-1,c[2]);px(g,bx,by+5,c[1]);return}
 case'orbit':{const a=t*3,""", 'cos back')

    # ---------------- spells: moth, zap ----------------
    rep("default:disc(g,x,y,3,c[2]);disc(g,x,y,1,c[0])}}",
        r"""case'moth':{const yy=y+Math.round(Math.sin(t*20));if(f){rc(g,x-2,yy-3,4,3,c[1]);px(g,x-1,yy-2,c[0])}else{rc(g,x-2,yy+1,4,2,c[1]);px(g,x-1,yy+1,c[0])}
  px(g,x-dir,yy,c[2]);px(g,x,yy,c[2]);px(g,x+dir,yy,c[2]);px(g,x+dir*2,yy,c[0]);px(g,x+dir*3,yy-1,c[1]);break}
 case'zap':{const s=f?1:-1,pts=[[x-dir*8,y+s],[x-dir*5,y-2*s],[x-dir*2,y+2*s],[x+dir,y-s],[x+dir*3,y]];for(let i=1;i<pts.length;i++)ln(g,pts[i-1][0],pts[i-1][1],pts[i][0],pts[i][1],c[2],2);
  for(let i=1;i<pts.length;i++)ln(g,pts[i-1][0],pts[i-1][1],pts[i][0],pts[i][1],c[1],1);disc(g,x+dir*3,y,1,c[0]);px(g,x+dir*4,y,c[0]);break}
 default:disc(g,x,y,3,c[2]);disc(g,x,y,1,c[0])}}""", 'cos spells')

    # ---------------- poses: drawn, stomp, meditate, shrug, cheer ----------------
    rep(" bow(P,t,p){",
        r""" drawn(P,t,p){const k=Math.min(1,t/.6);p.voy=-(2+Math.sin(t*2.4)*1.5)*k;P.hF=[4,-15];P.hB=[-3,-11];P.st=-.15;P.fF=[2,0];P.fB=[-2,1]},
 stomp(P,t,p){const c=t%2.2;if(c<.45){const k=c/.45;P.fF=[3,-Math.round(6*k)];P.fB=[-3,0];P.hF=[6,-12];P.hB=[-6,-12];P.st=.3;P.lean=-1}else if(c<.6){P.crouch=3;P.fF=[4,0];P.fB=[-3,0];P.hF=[7,-6];P.hB=[-6,-6];P.st=.9;P.lean=1}else{P.fF=[4,0];P.fB=[-3,0];P.hF=[6,-9];P.hB=[-5,-8];P.st=.4;P.crouch=c<.8?1:0}},
 meditate(P,t,p){const k=Math.min(1,t/.7);p.voy=-(3+Math.sin(t*2)*1.5)*k;P.crouch=3;P.fF=[3,-3];P.fB=[-2,-3];P.hF=[3,-8];P.hB=[1,-8];P.st=.1},
 shrug(P,t,p){const c=t%1.6,u=c>.3&&c<1.1;P.hF=u?[6,-11]:[4,-7];P.hB=u?[-6,-11]:[-4,-7];P.st=.5;P.bob=u?-1:0;P.fF=[2,0];P.fB=[-2,0]},
 cheer(P,t,p){const b=Math.floor(t*3)%2;P.hF=b?[3,-17]:[5,-8];P.hB=b?[-3,-9]:[-2,-17];P.st=b?0:.6;p.voy=b?-3:0;P.fF=[3,0];P.fB=[-3,0]},
 bow(P,t,p){""", 'cos poses')
    rep("default:if(at(.35))glb(8,60)}}",
        r"""case'drawn':if(R()<.25)part({k:'gl',gl:gl||'moth',x:X+rr(-14,14),y:Y-12+rr(-8,8),vx:rr(-20,20),vy:rr(-20,10),drag:1,life:.8,c:pick(c),add:true});if(at(.3))glb(8,60);break;
 case'stomp':if(t1>.45&&Math.floor((t0-.45)/2.2)!==Math.floor((t1-.45)/2.2)){ringFx(X,p.wy,c[0],30,.45,2);glb(14,100,p.wy);flash(c[1],.1)}break;
 case'meditate':if(R()<.15)part({k:gl?'gl':'px',gl,x:X+rr(-8,8),y:Y+rr(-4,6),vx:rr(-5,5),vy:rr(-25,-10),life:.9,c:pick(c),add:true});if(at(.5))ringFx(X,Y,c[0],18,.5,1);break;
 case'shrug':if(at(.35))glb(3,30);break;
 case'cheer':if(Math.floor(t0*3)!==Math.floor(t1*3))glb(3,50);break;
 default:if(at(.35))glb(8,60)}}""", 'cos posefx')

    # ---------------- hit sounds ----------------
    rep("wood(){noise({ft:'bandpass',f:500,d:.06,v:.2,q:2});tone({type:'triangle',f:200,f2:150,d:.07,v:.08})}};",
        "wood(){noise({ft:'bandpass',f:500,d:.06,v:.2,q:2});tone({type:'triangle',f:200,f2:150,d:.07,v:.08})},\n"
        " chime(){[1319,1760].forEach((f,i)=>tone({type:'sine',f,d:.25,v:.05,at:i*.05,rev:.6}))},\n"
        " thunder(){noise({ft:'lowpass',f:500,f2:60,d:.35,v:.35});noise({ft:'highpass',f:3000,d:.05,v:.2});tone({type:'sawtooth',f:90,f2:40,d:.2,v:.06,lp:400})}};", 'cos hitsnd')

    # ---------------- the items ----------------
    rep("for(const b of BUNDLES){b.value=", ITEMS_JS + "for(const b of BUNDLES){b.value=", 'cos items')
    drop3(rep)
    drop4(rep)


# ======================= DROP 4: phoenix, circus, scarecrow + three value packs =======================
def drop4(rep):
    # hats: phoenix crest, jester cap, chef's toque
    rep("default:hood();face();fringe();hoodEdge();eyes();blush()}}",
        r"""case'crest':{bare();eyes();blush();const f=Math.sin(GT*10)>0;rc(g,hx-3,hy-5,7,1,pc.hc2);px(g,hx+2,hy-5,pc.hc3);ln(g,hx,hy-6,hx-2,hy-11,pc.hc,2);ln(g,hx-2,hy-6,hx-6,hy-10,pc.hc2,2);ln(g,hx-3,hy-5,hx-8,hy-7,pc.hc,1);
  px(g,hx-2,hy-12+(f?0:1),pc.hc3);px(g,hx-7,hy-11+(f?1:0),pc.hc3);px(g,hx-9,hy-7,pc.hc3);break}
 case'jester':{bare();eyes();blush();const sw=Math.round(Math.sin(p.t*5));rc(g,hx-4,hy-6,8,2,pc.hc);rc(g,hx-4,hy-5,8,1,pc.hc3);ln(g,hx-3,hy-7,hx-7,hy-10+sw,pc.hc2,2);ln(g,hx+1,hy-7,hx+4,hy-11-sw,pc.hc,2);
  disc(g,hx-8,hy-10+sw,1,pc.hc3);disc(g,hx+5,hy-12-sw,1,pc.hc3);px(g,hx-2,hy-6,pc.hcL);break}
 case'chefhat':{bare();eyes();blush();disc(g,hx-2,hy-9,2,pc.hc);disc(g,hx+1,hy-9,2,pc.hc);disc(g,hx-1,hy-11,2,pc.hc);rc(g,hx-3,hy-8,6,3,pc.hc);rc(g,hx-3,hy-5,6,1,pc.hcD);px(g,hx+2,hy-8,pc.hcD);px(g,hx-2,hy-11,'#ffffff');break}
 default:hood();face();fringe();hoodEdge();eyes();blush()}}""", 'd4 hats')

    # melee: striped showman's cane
    rep("default:pole(-8,13)}}",
        r"""case'cane':{L(-4,0,9,0,c[0],2);for(let k=-3;k<=8;k+=2){D(k,0,c[1]);D(k+.5,.6,c[1])}Dc(11,0,2,c[2]);D(10.5,-1,c[3]);D(-5,0,c[2]);break}
 default:pole(-8,13)}}""", 'd4 melee')

    # back: ring of fire
    rep("case'orbit':{const a=t*3,",
        r"""case'hoop':{if(ph)return;const cx=S[0]-3,cy=S[1]+1;ringPx(g,cx,cy,10,c[1]);ringPx(g,cx,cy,9,shd(c[1],.7));for(let i=0;i<12;i++){const a=i*.5236+t*1.2,x=Math.round(cx+Math.cos(a)*10),y=Math.round(cy+Math.sin(a)*10);px(g,x,y-1,c[0]);if(Math.sin(t*14+i*2)>0)px(g,x,y-2,c[2])}return}
 case'orbit':{const a=t*3,""", 'd4 back')

    # spells: firebird, playing card
    rep("default:disc(g,x,y,3,c[2]);disc(g,x,y,1,c[0])}}",
        r"""case'firebird':{const wy=f?-3:1;ln(g,x-dir*6,y+1,x-dir*2,y,c[2],2);px(g,x-dir*7,y+(f?2:0),c[1]);ln(g,x-dir,y,x+dir*2,y,c[1],2);px(g,x+dir*3,y,c[0]);px(g,x+dir*2,y-1,c[0]);ln(g,x,y,x-dir*2,y+wy,c[1],2);ln(g,x-dir*2,y+wy,x-dir*4,y+wy+(f?-1:1),c[0],1);break}
 case'card':{const w=[3,2,1,2][Math.floor(t*16)%4];rc(g,x-w,y-3,w*2+1,7,c[2]);if(w>1){rc(g,x-w+1,y-2,w*2-1,5,c[0]);px(g,x,y-1,c[1]);rc(g,x-1,y,3,1,c[1]);px(g,x,y+1,c[1])}else px(g,x,y,c[0]);break}
 default:disc(g,x,y,3,c[2]);disc(g,x,y,1,c[0])}}""", 'd4 spells')

    # pose: rebirth
    rep(" bow(P,t,p){",
        r""" rebirth(P,t,p){const c=t%2.6;if(c<.6){P.crouch=4;P.hF=[3,-4];P.hB=[-2,-4];P.st=.4;P.lean=1}else{const k=Math.min(1,(c-.6)/.4);p.voy=-easeOut(k)*9-Math.sin(t*3)*1.5*k;P.hF=[7,-14];P.hB=[-7,-14];P.st=0;P.fF=[1,1];P.fB=[-2,2]}},
 bow(P,t,p){""", 'd4 pose')
    rep("default:if(at(.35))glb(8,60)}}",
        r"""case'rebirth':if((t1%2.6)<.6&&R()<.3)part({x:X+rr(-4,4),y:p.wy-2,vx:rr(-8,8),vy:rr(-40,-15),life:.4,c:pick(c),add:true});if(t1>.6&&Math.floor((t0-.6)/2.6)!==Math.floor((t1-.6)/2.6)){ringFx(X,Y,c[0],28,.5,2);glb(18,110);flash(c[1],.12)}break;
 default:if(at(.35))glb(8,60)}}""", 'd4 posefx')

    rep("for(const b of BUNDLES){b.value=", DROP4_JS + "for(const b of BUNDLES){b.value=", 'd4 items')


DROP4_JS = r"""/* ---- drop 4: phoenix, circus, scarecrow + value packs (tools/patch_cos.py) ---- */
bundle('phoenix','PHOENIX ASCENDANT','FROM THE ASH, AGAIN',5600,'#ff7a1a',[
 ['outfit','phoenix','PHOENIX',5,{pal:{cloak:'#d8401a',scarf:'#ffd040',hair:'#ff8a2a',tunic:'#ffe0a0',legs:'#8a2a14',boot:'#5a1a10',hat:'crest',hc:'#ff5a1a',hc2:'#ffd040',hc3:'#fff6c8',long:1},d:'BURNED OUT ONCE. CAME BACK BRIGHTER.'}],
 ['melee','sunglaive','SUNFLARE GLAIVE',4,{k:'glaive',c:['#ffe0a0','#8a2a14','#ff8a2a','#ffffff'],arc:['#a02a10','#ff7a1a','#ffd040','#fff6c8'],snd:'fire',d:'A SLICE OF SUNRISE ON A STICK.'}],
 ['lantern','emberheart','EMBERHEART',4,{k:'heart',fr:'#ff5a1a',fr2:'#8a2a14',gl:'#ff9a3a',fl:['#fff6c8','#ffb040'],lt:[255,140,50],lr:1.15,d:'STILL BEATING. STILL WARM.'}],
 ['back','phoenixwings','PHOENIX WINGS',5,{k:'wings',st:'feather',c:['#ff7a1a','#ffd040','#fff6c8'],d:'EVERY FEATHER A SMALL FIRE.'}],
 ['trail','ashfall','ASHFALL',3,{gc:'#ff7a1a',cols:['#ffd040','#ff7a1a','#5a4a48'],ring:'#ffb060',gl:'feather',d:'WHAT IS LEFT AFTER THE FLAME.'}],
 ['spell','firebird','FIREBIRD',5,{k:'firebird',cols:['#fff6c8','#ffd040','#ff5a1a'],tr:['#ffd040','#ff7a1a','#c03a10'],lt:[255,150,60],gl:'flame',d:'A LITTLE ONE. IT HUNTS ON ITS OWN.'}],
 ['hit','flareup','FLARE-UP',3,{cols:['#fff6c8','#ff9a3a','#ffd040'],gl:'feather',ring:'#ff9a3a',d:'A PUFF OF BURNING FEATHERS.'}],
 ['pose','rebirth','REBIRTH',4,{k:'rebirth',cols:['#ffd040','#ff7a1a'],gl:'flame',d:'CURL INTO ASH. RISE ON FIRE.'}]],{tier:'PREMIUM'});
bundle('circus','MIDNIGHT CIRCUS','THE SHOW STARTS AT DUSK',5000,'#c83aff',[
 ['outfit','harlequin','HARLEQUIN',5,{pal:{cloak:'#5a1a8a',scarf:'#f0f0f0',hair:'#1a1424',tunic:'#f0c040',legs:'#a01a3a',boot:'#1a1018',hat:'jester',hc:'#a01a3a',hc2:'#5a1a8a',hc3:'#f0c040'},d:'THE JOKE IS ON THE THORNS.'}],
 ['melee','ringcane','SHOWSTOPPER',4,{k:'cane',short:1,c:['#ffffff','#e02a4a','#f0c040','#ffffff'],arc:['#5a1a8a','#c83aff','#f0c0ff','#ffffff'],snd:'star',d:'POINT, TWIRL, BONK. THE CLASSIC.'}],
 ['lantern','crystalball','FORTUNE ORB',4,{k:'orb',fr:'#c8a040',fr2:'#3a1a5a',gl:'#c83aff',fl:['#ffffff','#e0a0ff'],lt:[210,110,255],lr:1.1,d:'IT SEES YOUR FUTURE. ITS RUDE ABOUT IT.'}],
 ['back','firehoop','RING OF FIRE',5,{k:'hoop',c:['#ffd040','#8a8a90','#ff5a1a'],d:'JUMP THROUGH IT. OR WEAR IT.'}],
 ['trail','confettitrail','CONFETTI TRAIL',3,{gc:'#c83aff',cols:['#ff5f5f','#5fd0ff','#ffe05f'],ring:'#ffffff',gl:'petal',d:'EVERY DASH, A STANDING OVATION.'}],
 ['spell','acecard','ACE OF EMBERS',4,{k:'card',cols:['#ffffff','#e02a4a','#3a1a5a'],tr:['#ffffff','#c83aff','#f0c040'],lt:[220,140,255],gl:'star',d:'PICK A CARD. ANY CARD. DUCK.'}],
 ['hit','tada','TA-DA',3,{cols:['#ffe05f','#c83aff','#ffffff'],gl:'star',ring:'#c83aff',word:'TA-DA',d:'HOLD FOR APPLAUSE.'}],
 ['pose','grandbow','GRAND BOW',4,{k:'bow',cols:['#f0c040','#c83aff'],gl:'star',d:'THANK YOU, YOU ARE TOO KIND.'}]],{tier:'PREMIUM'});
bundle('scarecrow','SCARECROW','STANDING GUARD SINCE SPRING',2000,'#d8a040',[
 ['outfit','scarecrow','SCARECROW',3,{pal:{cloak:'#6a5a3a',scarf:'#c83a2a',hair:'#e8c860',tunic:'#a8784a',legs:'#4a5a7a',boot:'#3a2a1a',hat:'witch',hc:'#8a6a3a',hc2:'#c83a2a'},d:'STUFFED WITH STRAW AND STUBBORNNESS.'}],
 ['melee','pitchfork','PITCHFORK',2,{k:'trident',c:['#a8a8b0','#7a5a30','#c8c8d0','#ffffff'],arc:['#5a4a3a','#a8a8b0','#e8e8f0','#ffffff'],snd:'wood',d:'FOR HAY. MOSTLY.'}],
 ['lantern','gourd','HARVEST GOURD',2,{k:'pumpkin',fr:'#d8901a',fr2:'#7a4a10',gl:'#ffd040',fl:['#fff0a0','#ffc040'],lt:[255,180,70],d:'CARVED WITH A SMILE. A NERVOUS ONE.'}],
 ['back','crowfriend','CROW FRIEND',3,{k:'bird',v:'crow',c:['#2a2430','#141018','#e0a040','#4a4050'],d:'SUPPOSED TO SCARE IT. MADE A FRIEND.'}],
 ['trail','chaff','CHAFF',1,{gc:'#e8c860',cols:['#f0e0a0','#e8c860','#a88a40'],ring:'#f0e0a0',gl:'feather',d:'LOOSE STRAW ON THE BREEZE.'}],
 ['spell','cornshot','CORN COB',2,{k:'leaf',cols:['#fff0a0','#f0c040','#6a8a2a'],tr:['#fff0a0','#f0c040'],lt:[255,220,110],d:'FRESH FROM THE FIELD. AT SPEED.'}],
 ['hit','strawpuff','STRAW PUFF',1,{cols:['#f0e0a0','#e8c860','#a88a40'],gl:'feather',d:'A LITTLE STUFFING COMES LOOSE.'}],
 ['pose','scarejig','SCARECROW JIG',2,{k:'dance',cols:['#e8c860','#c83a2a'],gl:'leaf',d:'LOOSE LIMBS. NO RHYTHM. JOY.'}]]);
bundle('snowday','SNOW DAY','SCHOOL IS CANCELLED',1400,'#9ad8ff',[
 ['outfit','snowday','SNOW DAY',2,{pal:{cloak:'#3a6ac8',scarf:'#e03a3a',hair:'#6a3a20',tunic:'#e8f0f8',legs:'#2a3a5a',boot:'#5a3a2a',hat:'beanie',hc:'#e03a3a',hc3:'#ffffff'},d:'THREE LAYERS. STILL COLD. WORTH IT.'}],
 ['melee','snowshovel','SNOW SHOVEL',2,{k:'oar',c:['#8a6a4a','#5a3a20','#c83a3a','#ffffff'],arc:['#3a7ad0','#9fe8ff','#e8fbff','#ffffff'],snd:'frost',d:'CLEARS PATHS. AND THORNS.'}],
 ['lantern','woolenlamp','KNITTED LAMP',1,{k:'box',fr:'#e03a3a',fr2:'#8a1a1a',gl:'#ffe0c0',fl:['#fff6c8','#ffd27a'],lt:[255,200,150],d:'GRANDMA MADE IT A SWEATER.'}],
 ['back','snowflag','SNOWFORT FLAG',2,{k:'banner',c:['#e03a3a','#7a5a30','#ffffff'],d:'THIS FORT IS CLAIMED.'}],
 ['trail','freshsnow','FRESH SNOW',1,{gc:'#e8f4ff',cols:['#ffffff','#e0f0ff','#a8c8e8'],ring:'#ffffff',gl:'snow',d:'FIRST FOOTPRINTS OF THE MORNING.'}],
 ['spell','iceball','SLUSHBALL',1,{k:'snow',cols:['#ffffff','#c8e8ff','#7aa8d0'],tr:['#ffffff','#c8e8ff'],lt:[200,230,255],gl:'snow',d:'MOSTLY SNOW. PARTLY REVENGE.'}],
 ['hit','powder','POWDER',1,{cols:['#ffffff','#e0f0ff','#bfe8ff'],gl:'snow',ring:'#ffffff',d:'A SOFT, COLD THWUMP.'}],
 ['pose','snowangel','SNOW TWIRL',2,{k:'spin',cols:['#ffffff','#9ad8ff'],gl:'snow',d:'ARMS OUT. TONGUE OUT.'}]],{tier:'VALUE PACK'});
bundle('rainy','RAINY DAY','PUDDLES ARE FOR JUMPING',800,'#f0d020',[
 ['outfit','raincoat','RAINCOAT',1,{pal:{cloak:'#f0d020',scarf:'#3a8ac8',hair:'#8a4a2a',tunic:'#f0e8a0',legs:'#3a4a6a',boot:'#3a8ac8'},d:'WATERPROOF. THORNPROOF, LESS SO.'}],
 ['melee','brolly','BROLLY',1,{k:'umbrella',c:['#3a3a44','#3a8ac8','#7ac0f0','#ffffff'],arc:['#1a4a8a','#3a8ac8','#c0e8ff','#ffffff'],snd:'splash',d:'OPENS AT THE WORST MOMENTS.'}],
 ['lantern','raindrop','RAINDROP LAMP',1,{k:'orb',fr:'#3a8ac8',fr2:'#1a3a6a',gl:'#7ac0f0',fl:['#ffffff','#a0e0ff'],lt:[120,200,255],d:'THE SOUND OF RAIN, BUT GLOWING.'}],
 ['back','ducky','RUBBER DUCKLING',1,{k:'bird',v:'parrot',c:['#f0d020','#e0a010','#ff8a1a','#f0d020'],d:'SQUEAKS. ONLY WHEN IT MATTERS.'}],
 ['trail','puddles','PUDDLES',0,{gc:'#7ac0f0',cols:['#e0f4ff','#7ac0f0','#3a8ac8'],ring:'#c0e8ff',gl:'drop',d:'SPLASH ON EVERY STEP.'}],
 ['spell','droplet','DROPLET',0,{k:'bubble',cols:['#ffffff','#7ac0f0','#3a8ac8'],tr:['#e0f4ff','#7ac0f0'],lt:[140,210,255],gl:'drop',d:'ONE DROP OF A VERY BIG STORM.'}],
 ['hit','splosh','SPLOSH',1,{cols:['#e0f4ff','#7ac0f0','#ffffff'],gl:'drop',ring:'#7ac0f0',word:'SPLOSH',d:'BOOTS FIRST, ALWAYS.'}],
 ['pose','puddlehop','PUDDLE HOP',0,{k:'hop',cols:['#7ac0f0','#ffffff'],gl:'drop',d:'EVERY PUDDLE. NO EXCEPTIONS.'}]],{tier:'VALUE PACK'});
bundle('chef','LITTLE CHEF','YES, CHEF',1100,'#ff9a5a',[
 ['outfit','littlechef','LITTLE CHEF',2,{pal:{cloak:'#f4f4f8',scarf:'#e03a3a',hair:'#3a2418',tunic:'#ffffff',legs:'#2a2a3a',boot:'#1a1a22',hat:'chefhat',hc:'#f4f4f8'},d:'ONE STAR. WORKING ON THE SECOND.'}],
 ['melee','ladle','BIG LADLE',1,{k:'pan',short:1,c:['#c8c8d0','#8a8a90','#5a5a62','#ffffff'],arc:['#5a5a62','#c8c8d0','#f0f0f4','#ffffff'],snd:'metal',d:'STIRS SOUP. STIRS TROUBLE.'}],
 ['lantern','spicejar','SPICE JAR',1,{k:'potion',fr:'#c8a060',fr2:'#6a4a2a',gl:'#ff7a3a',fl:['#fff0d0','#ff9a50'],lt:[255,140,80],d:'A PINCH OF SOMETHING HOT.'}],
 ['back','lunchbox','LUNCHBOX',0,{k:'pack',c:['#e03a3a','#a02020','#f0f0f0'],d:'PACKED WITH LOVE AND LEFTOVERS.'}],
 ['trail','steam','STEAM',1,{gc:'#e8e8f0',cols:['#ffffff','#e8e8f0','#b8b8c8'],ring:'#ffffff',gl:'puff',d:'FRESH OUT OF THE OVEN.'}],
 ['spell','meatball','MEATBALL',1,{k:'orb',cols:['#e0a080','#a0502a','#5a2a14'],tr:['#e03a3a','#a0502a'],lt:[255,150,100],d:'SAUCED AND SENT.'}],
 ['hit','seasoning','SEASONING',0,{cols:['#ffffff','#5a5a62','#e03a3a'],gl:'spark',d:'SALT, PEPPER, FURY.'}],
 ['pose','chefkiss','CHEFS KISS',2,{k:'bow',cols:['#e03a3a','#ffffff'],gl:'heart',d:'PERFECTION. TAKE A BOW.'}]],{tier:'VALUE PACK'});
"""


# ======================= DROP 3: premium bundles + value packs =======================
def drop3(rep):
    rep("function bundle(id,n,tag,price,col,items){const b={id,n,tag,price,col,items:",
        "function bundle(id,n,tag,price,col,items,ex){const b={id,n,tag,price,col,tier:ex&&ex.tier,items:", 'd3 bundle tier arg')
    # bundle tier label: STARTER DEAL / PREMIUM (gold) / VALUE PACK (green) / BUNDLE
    rep("txt(ctx,b.id==='corsair'?'STARTER DEAL':'BUNDLE',x+4,y+3,b.id==='corsair'?'#6fdc5a':b.col);",
        "{const tg=b.id==='corsair'?'STARTER DEAL':b.tier||(b.price>=4800?'PREMIUM':'BUNDLE');txt(ctx,tg,x+4,y+3,tg==='STARTER DEAL'||tg==='VALUE PACK'?'#6fdc5a':tg==='PREMIUM'?'#ffb431':b.col)}", 'd3 tier label')
    rep("BUNDLES.length+' PREMIUM BUNDLES.  EACH A FULL THEMED SET.'",
        "BUNDLES.length+' BUNDLES.  PREMIUM SETS AND VALUE PACKS.'", 'd3 bundle header')

    # hats: dragon mask, crystal crown
    rep("default:hood();face();fringe();hoodEdge();eyes();blush()}}",
        r"""case'dragon':{const sw=Math.round(Math.sin(p.t*4));ln(g,hx-4,hy-3,hd[1][0],hd[1][1],pc.hc2,2);ln(g,hd[1][0],hd[1][1],hd[2][0],hd[2][1],pc.hc3,1);
  rc(g,hx-4,hy-6,8,7,pc.hc);rc(g,hx-3,hy-7,6,1,pc.hc);rc(g,hx-3,hy-6,5,1,pc.hcL);rc(g,hx+3,hy-3,4,3,pc.hc);rc(g,hx+3,hy-3,4,1,pc.hcL);px(g,hx+6,hy-3,pc.hcD);rc(g,hx+2,hy,5,1,pc.hc2);px(g,hx+5,hy+1,pc.hc3);px(g,hx+3,hy+1,pc.hc3);
  rc(g,hx,hy-5,3,1,pc.hc2);px(g,hx+1,hy-4,pc.hc3);px(g,hx+2,hy-4,'#140c18');ln(g,hx-2,hy-7,hx-4,hy-10,pc.hc2,1);ln(g,hx,hy-7,hx-1,hy-11,pc.hc2,1);px(g,hx-4,hy-10,pc.hc3);px(g,hx-1,hy-11,pc.hc3);
  ln(g,hx+6,hy-1,hx+9,hy-2+sw,pc.hc2,1);px(g,hx-4,hy,pc.hc2);px(g,hx-5,hy-1,pc.hc2);px(g,hx-5,hy-4,pc.hc2);break}
 case'crystal':{bare();eyes();blush();const sp=[[-4,3,pc.hc],[-2,5,pc.hc2],[0,4,pc.hc],[2,2,pc.hc2]];rc(g,hx-4,hy-6,8,1,pc.hcD);
  for(const[o,h,c]of sp){rc(g,hx+o,hy-6-h,2,h,c);px(g,hx+o,hy-7-h,c);px(g,hx+o,hy-6-h,lit(c,.55))}const tw=Math.floor(GT*3)%4;px(g,hx+sp[tw][0],hy-7-sp[tw][1],'#ffffff');break}
 default:hood();face();fringe();hoodEdge();eyes();blush()}}""", 'd3 hats')

    # melee: ribbon pole, crystal greatblade, baguette
    rep("default:pole(-8,13)}}",
        r"""case'ribbonpole':{pole(-8,12);L(11,-1.5,11,1.5,c[2],1);Dc(14,0,2,c[2]);D(13.5,-1,c[3]);let pv=P(13,1);for(let i=1;i<=9;i++){const q=P(13-i*1.3,2+i*.5+Math.sin(t*8-i*.8)*1.6);ln(g,pv[0],pv[1],q[0],q[1],i<5?c[0]:shd(c[0],.75),i<6?2:1);pv=q}break}
 case'crystalblade':{L(-3,0,1,0,c[1],2);D(-4,0,c[2]);L(1.5,-3,1.5,3,c[2]);D(1.5,-3.5,c[3]);D(1.5,3.5,c[3]);L(2,0,14,0,c[0],3);L(2,-1,13,-1,lit(c[0],.4));for(let k=4;k<=13;k+=3)D(k,1,c[2]);L(14,0,17,0,c[0],1);D(2+Math.floor((t*14)%14),-1,'#ffffff');break}
 case'baguette':{L(-3,0,9,0,c[1],3);L(-2,0,9,0,c[0],2);for(const k of[0,3,6])D(k,-1,c[2]);D(10,0,c[1]);D(-4,0,c[1]);break}
 default:pole(-8,13)}}""", 'd3 melee')

    # back: parade serpent, orbiting shards
    rep("case'orbit':{const a=t*3,",
        r"""case'serpent':{if(ph)return;for(let i=9;i>=0;i--){const x=S[0]-4-i*2.2,y=S[1]-3-Math.sin(t*4-i*.7)*2.5-i*.5,r=Math.max(1,Math.round(3-i*.22));disc(g,x,y,r,c[0]);px(g,x,y-r,c[1]);if(r>1)px(g,x,y+r-1,c[2])}
  const tx=S[0]-4-10*2.2,ty=S[1]-3-Math.sin(t*4-7)*2.5-5;px(g,tx,ty,c[1]);px(g,tx-1,ty-1,c[1]);px(g,tx-1,ty+1,c[1]);return}
 case'shards':{for(let i=0;i<3;i++){const a=t*2+i*2.094,front=Math.sin(a)>0;if((ph===1)!==front)continue;const ox=Math.round(S[0]+Math.cos(a)*10),oy=Math.round(S[1]-3+Math.sin(t*3+i)*2),col=i%2?c[1]:c[0];
  px(g,ox,oy-2,col);rc(g,ox-1,oy-1,3,2,col);px(g,ox,oy+1,col);px(g,ox,oy+2,shd(col,.7));px(g,ox-1,oy-1,c[2])}return}
 case'orbit':{const a=t*3,""", 'd3 back')

    # spell: skyrocket
    rep("default:disc(g,x,y,3,c[2]);disc(g,x,y,1,c[0])}}",
        r"""case'rocket':{ln(g,x-dir*4,y,x,y,c[2],3);px(g,x+dir,y,c[0]);px(g,x+dir*2,y,c[0]);px(g,x+dir,y-1,c[1]);px(g,x+dir,y+1,c[1]);px(g,x-dir*2,y-1,c[1]);px(g,x-dir*5,y-2,c[1]);px(g,x-dir*5,y+2,c[1]);px(g,x-dir*6,y+(f?1:-1),c[0]);px(g,x-dir*7,y+(f?-1:1),c[1]);break}
 default:disc(g,x,y,3,c[2]);disc(g,x,y,1,c[0])}}""", 'd3 spell')

    # pose: dragon dance
    rep(" bow(P,t,p){",
        r""" dragondance(P,t,p){const c=t%1.2,b=c<.6,k=Math.round(Math.sin(t*5.2));P.hF=[6,-15+k];P.hB=[2,-15+k];P.st=-.3+k*.15;P.lean=b?1:-1;P.crouch=b?2:0;P.fF=b?[4,0]:[3,-2];P.fB=b?[-2,-2]:[-4,0];p.voy=b?0:-2},
 bow(P,t,p){""", 'd3 pose')
    rep("default:if(at(.35))glb(8,60)}}",
        r"""case'dragondance':if(Math.floor(t0/.6)!==Math.floor(t1/.6))glb(4,60);if(R()<.08)part({k:'gl',gl:'coin',x:X+rr(-10,10),y:Y-20,vx:rr(-15,15),vy:rr(-10,10),g:120,life:.9,c:'#f0c040'});break;
 default:if(at(.35))glb(8,60)}}""", 'd3 posefx')

    # hit sound: gong
    rep("lp:400})}};", "lp:400})},\n gong(){tone({type:'sine',f:180,f2:170,d:.6,v:.12,rev:.7});tone({type:'triangle',f:361,d:.4,v:.04,rev:.6});noise({ft:'bandpass',f:900,d:.05,v:.15,q:2})}};", 'd3 hitsnd')

    rep("for(const b of BUNDLES){b.value=", DROP3_JS + "for(const b of BUNDLES){b.value=", 'd3 items')


DROP3_JS = r"""/* ---- drop 3: premium bundles + value packs (tools/patch_cos.py) ---- */
bundle('dragon','FESTIVAL DRAGON','LANTERNS UP. DRAGON OUT.',5400,'#ff4a3a',[
 ['outfit','lanterndragon','DRAGON DANCER',5,{pal:{cloak:'#c8202a',scarf:'#f0c040',hair:'#1a1014',tunic:'#f0c040',legs:'#8a1a20',boot:'#3a1a14',hat:'dragon',hc:'#e02a2a',hc2:'#f0c040',hc3:'#ffffff'},d:'THE PARADE STARTS WHERE SHE STANDS.'}],
 ['melee','dragonpole','PEARL POLE',4,{k:'ribbonpole',c:['#e02a2a','#5a2a1a','#f0c040','#ffffff'],arc:['#8a1010','#e02a2a','#ffd040','#ffffff'],snd:'gong',d:'THE DRAGON CHASES THE PEARL. ALWAYS.'}],
 ['lantern','festlamp','FESTIVAL LANTERN',4,{k:'paper',fr:'#f0c040',fr2:'#8a5a10',gl:'#e02a2a',fl:['#fff6c8','#ffb040'],lt:[255,110,80],lr:1.2,d:'HUNG ON EVERY DOOR IN THE OLD TOWN.'}],
 ['back','paradedragon','PARADE DRAGON',5,{k:'serpent',c:['#e02a2a','#f0c040','#ffe0a0'],d:'TWELVE DANCERS LONG. ONE WREN WIDE.'}],
 ['trail','firecrackers','FIRECRACKERS',3,{gc:'#ff4a3a',cols:['#fff6c8','#ffd040','#ff4a3a'],ring:'#ffd040',gl:'spark',d:'POP, POP, POP. GOOD LUCK.'}],
 ['spell','skyrocket','SKYROCKET',4,{k:'rocket',cols:['#fff6c8','#ffd040','#e02a2a'],tr:['#fff6c8','#ffd040','#ff4a3a','#8a8a90'],lt:[255,160,90],gl:'star',d:'LIGHT THE END. POINT AWAY.'}],
 ['hit','bangbang','FIRECRACKER',3,{cols:['#fff6c8','#ffd040','#ff4a3a'],gl:'spark',ring:'#ffd040',word:'BANG',d:'LOUD, BRIGHT AND VERY LUCKY.'}],
 ['pose','dragondance','DRAGON DANCE',4,{k:'dragondance',cols:['#f0c040','#ff4a3a'],gl:'coin',d:'HEAD HIGH. FEET QUICK. COINS FLY.'}]],{tier:'PREMIUM'});
bundle('crystal','CRYSTAL VANGUARD','CUT FROM THE MOUNTAIN',5800,'#ff8ae0',[
 ['outfit','crystalknight','CRYSTAL VANGUARD',5,{pal:{cloak:'#3a2a6a',scarf:'#7af0ff',hair:'#e8e0ff',tunic:'#c8c0e8',legs:'#2a2050',boot:'#4a3a8a',hat:'crystal',hc:'#9af0ff',hc2:'#ff8ae0',hc3:'#ffffff'},d:'THE MOUNTAIN SENT ITS BEST.'}],
 ['melee','prismblade','PRISM GREATBLADE',5,{k:'crystalblade',c:['#c8f8ff','#3a2a6a','#ff8ae0','#ffffff'],arc:['#6a3ad0','#ff8ae0','#e0fbff','#ffffff'],snd:'star',d:'IT RINGS LIKE A BELL. THEN IT CUTS.'}],
 ['lantern','geode','GEODE',4,{k:'crystal',fr:'#6a4a8a',fr2:'#3a2a5a',gl:'#ff8ae0',fl:['#ffffff','#ffb0f0'],lt:[255,150,230],lr:1.15,d:'PLAIN ROCK OUTSIDE. NOT INSIDE.'}],
 ['back','shardorbit','SHARD ORBIT',5,{k:'shards',c:['#9af0ff','#ff8ae0','#ffffff'],d:'THREE PIECES OF THE MOUNTAIN, LOYAL.'}],
 ['trail','shardfall','SHARDFALL',3,{gc:'#9af0ff',cols:['#ffffff','#9af0ff','#ff8ae0'],ring:'#e0fbff',gl:'shard',d:'GLITTER, BUT SHARP.'}],
 ['spell','crystallance','CRYSTAL LANCE',4,{k:'shard',cols:['#ffffff','#ff8ae0','#6a3ad0'],tr:['#ffffff','#9af0ff','#ff8ae0'],lt:[230,170,255],gl:'shard',d:'GROWN, NOT FORGED. THROWN ANYWAY.'}],
 ['hit','shatter','SHATTER',4,{cols:['#ffffff','#9af0ff','#ff8ae0'],gl:'shard',ring:'#ffffff',d:'A CLEAN BREAK, EVERY TIME.'}],
 ['pose','crystallize','CRYSTALLIZE',4,{k:'ascend',cols:['#9af0ff','#ff8ae0'],gl:'shard',d:'RISE, AND CATCH THE LIGHT.'}]],{tier:'PREMIUM'});
bundle('scout','CAMPFIRE SCOUT','BADGES FOR EVERYTHING',800,'#c8a050',[
 ['outfit','scout','CAMP SCOUT',1,{pal:{cloak:'#5a6a3a',scarf:'#e0a040',tunic:'#d8c8a0',legs:'#4a4a3a',hat:'bandana',hc:'#e0a040',hc3:'#ffffff'},d:'HAS A BADGE FOR KNOTS. AND FOR THIS.'}],
 ['melee','hatchet','CAMP HATCHET',1,{k:'axe',short:1,c:['#c8d0d8','#8a5a30','#5a4a3a','#ffffff'],arc:['#5a4a3a','#c8d0d8','#f0f4f8','#ffffff'],snd:'wood',d:'FOR KINDLING. AND THORNS.'}],
 ['lantern','tinlamp','TIN LANTERN',0,{k:'box',fr:'#a8a8b0',fr2:'#5a5a62',gl:'#ffd27a',fl:['#fff6c8','#ffb040'],lt:[255,180,100],d:'DENTED. DEPENDABLE.'}],
 ['back','bedroll','BEDROLL PACK',1,{k:'pack',c:['#5a6a3a','#8a3a2a','#e0b050'],d:'SLEEPS ANYWHERE. USUALLY DOES.'}],
 ['trail','campsmoke','CAMPSMOKE',0,{gc:'#a8a090',cols:['#d8d0c0','#a8a090','#6a6458'],ring:'#d8d0c0',gl:'puff',d:'SMELLS LIKE A GOOD NIGHT OUT.'}],
 ['spell','marshmallow','MARSHMALLOW',1,{k:'orb',cols:['#ffffff','#f4e8d0','#c8904a'],tr:['#ffd27a','#ff8a3a','#8a5a30'],lt:[255,200,140],d:'TOASTED ON THE WAY THERE.'}],
 ['hit','kindling','KINDLING',0,{cols:['#ffd27a','#ff8a3a','#fff6c8'],gl:'flame',d:'A LITTLE SPARK OF CAMPFIRE.'}],
 ['pose','scoutsalute','SCOUTS HONOR',1,{k:'salute',cols:['#e0a040','#ffffff'],gl:'star',d:'TWO FINGERS. STRAIGHT FACE.'}]],{tier:'VALUE PACK'});
bundle('bee','BUMBLEBEE','BUSY, BUSY, BUSY',1400,'#f0c020',[
 ['outfit','bumblebee','BUMBLEBEE',2,{pal:{cloak:'#2a2228',scarf:'#f0c020',hair:'#3a2a20',tunic:'#f0c020',legs:'#2a2228',boot:'#1a1418',hat:'moth',hc:'#f0c020',hc2:'#2a2228',hc3:'#f0c020',noScarf:1},d:'FUZZY. FRIENDLY. ARMED.'}],
 ['melee','honeydipper','HONEY DIPPER',1,{k:'staff',c:['#e0b050','#8a5a20','#ffd040'],arc:['#8a5a20','#e0b050','#fff0a0','#ffffff'],snd:'wood',d:'STICKY ON BOTH ENDS.'}],
 ['lantern','honeyjar','HONEY JAR',2,{k:'jar',fr:'#c89040',fr2:'#6a4a20',gl:'#ffc030',fl:['#fff6c8','#ffd040'],lt:[255,200,80],d:'GLOWS LIKE A SUMMER AFTERNOON.'}],
 ['back','beewings','BEE WINGS',2,{k:'wings',st:'lobe',c:['#e8f8ff','#a8c8d8','#ffffff'],d:'TOO SMALL TO FLY. SHE FLIES ANYWAY.'}],
 ['trail','pollen','POLLEN',1,{gc:'#f0d040',cols:['#fff6a0','#f0d040','#c8a020'],ring:'#fff6a0',gl:'petal',d:'SPRING, IN A HURRY.'}],
 ['spell','beeline','BEELINE',2,{k:'moth',cols:['#fff6a0','#f0c020','#2a2228'],tr:['#fff6a0','#f0c020'],lt:[255,220,90],gl:'petal',d:'THE SHORTEST PATH TO TROUBLE.'}],
 ['hit','sting','STING',1,{cols:['#f0c020','#2a2228','#ffffff'],gl:'spark',ring:'#f0c020',d:'SMALL. POINTED. PERSONAL.'}],
 ['pose','buzz','BUZZ',1,{k:'hop',cols:['#f0c020','#ffffff'],gl:'petal',d:'CANNOT STAND STILL. WILL NOT.'}]],{tier:'VALUE PACK'});
bundle('picnic','PICNIC DAY','BRING A BLANKET',900,'#ff7a8a',[
 ['outfit','picnic','PICNIC DAY',1,{pal:{cloak:'#e05a6a',scarf:'#ffffff',hair:'#c87a3a',tunic:'#fff4e0',legs:'#5a7aa0',hat:'flower',hc:'#ffd040',hc2:'#ffffff'},d:'SUNSHINE, SANDWICHES, SWORDPLAY.'}],
 ['melee','baguette','BAGUETTE',2,{k:'baguette',short:1,c:['#d8a050','#a06a30','#f0d090','#ffffff'],arc:['#a06a30','#d8a050','#f8e8c0','#ffffff'],snd:'wood',d:'STALE ENOUGH TO COUNT AS A CLUB.'}],
 ['lantern','teacup','TEACUP LAMP',1,{k:'candle',fr:'#f4f0ec',fr2:'#c84a5a',gl:'#fff0d0',fl:['#fff6c8','#ffb040'],lt:[255,190,120],lr:.95,d:'STILL WARM. STILL HALF FULL.'}],
 ['back','basket','PICNIC BASKET',1,{k:'pack',c:['#c89a5a','#8a5a30','#e05a6a'],d:'LUNCH FOR TWO. OR ONE, HUNGRY.'}],
 ['trail','bubblegum','BUBBLEGUM',0,{gc:'#ff9ac8',cols:['#ffe0f0','#ff9ac8','#d05a90'],ring:'#ffd0e8',gl:'bubble',d:'POP.'}],
 ['spell','jellybean','JELLYBEAN',1,{k:'orb',cols:['#ffffff','#ff7a8a','#c83a5a'],tr:['#ffd0e0','#ff7a8a','#9af0ff'],lt:[255,140,170],d:'CHERRY FLAVOUR. PROBABLY.'}],
 ['hit','crumbs','CRUMBS',0,{cols:['#f0d090','#d8a050','#a06a30'],gl:'puff',d:'SOMEBODY WAS EATING THAT.'}],
 ['pose','sunnywave','SUNNY WAVE',0,{k:'wave',cols:['#ffd040','#ff7a8a'],gl:'heart',d:'HELLO FROM THE BLANKET.'}]],{tier:'VALUE PACK'});
"""


ITEMS_JS = r"""/* ---- drop 2: MOTHLIGHT + STORMBREAKER bundles and a standalone run (tools/patch_cos.py) ---- */
bundle('moth','MOTHLIGHT','DRAWN TO THE FLAME',3400,'#e8c890',[
 ['outfit','mothkeeper','MOTH KEEPER',4,{pal:{cloak:'#8a7a68',scarf:'#f4ecd8',hair:'#d8c8a8',tunic:'#e8dcc0',legs:'#4a4038',boot:'#3a3028',hat:'moth',hc:'#efe4cc',hc2:'#6a5a48',hc3:'#ffe9a8',noScarf:1},d:'FOLLOWS THE LIGHT. CARRIES IT TOO.'}],
 ['melee','lamphook','LAMPLIGHTER POLE',3,{k:'lamphook',c:['#d8c8a8','#5a4a3a','#e0b050','#fff6c8'],arc:['#8a6a30','#e0b050','#fff6c8','#ffffff'],snd:'chime',d:'LIT EVERY STREETLAMP IN MOSSGROVE.'}],
 ['lantern','cocoon','SILK COCOON',3,{k:'cocoon',fr:'#f0e8d8',fr2:'#a89878',gl:'#ffe9a8',fl:['#fffbe0','#ffd27a'],lt:[255,225,160],d:'SOMETHING INSIDE IS ALMOST READY.'}],
 ['back','lunawings','LUNA WINGS',4,{k:'wings',st:'lobe',c:['#c8e8b0','#6a8a5a','#ffe070'],d:'SOFT AS ASH. QUIET AS IT, TOO.'}],
 ['trail','wingdust','WING DUST',2,{gc:'#e8d8b0',cols:['#fffbe0','#e8d8b0','#a89878'],ring:'#fff6c8',gl:'moth',d:'A FINE POWDER WHERE YOU WERE.'}],
 ['spell','mothbolt','MOTHBOLT',3,{k:'moth',cols:['#fffbe0','#e8d8b0','#8a7a68'],tr:['#fff6c8','#ffd27a','#e8d8b0'],lt:[255,225,160],gl:'moth',d:'IT FINDS THE WARMEST THING NEARBY.'}],
 ['hit','flutter','FLUTTER',2,{cols:['#fffbe0','#e8d8b0','#ffd27a'],gl:'moth',ring:'#fff6c8',d:'A BURST OF STARTLED WINGS.'}],
 ['pose','drawn','DRAWN TO LIGHT',3,{k:'drawn',cols:['#fff6c8','#e8d8b0'],gl:'moth',d:'LANTERN HIGH. COMPANY ARRIVES.'}]]);
bundle('storm','STORMBREAKER','THE SKY ANSWERS BACK',3900,'#7ab8ff',[
 ['outfit','stormmonk','STORM MONK',4,{pal:{cloak:'#2a3a5a',scarf:'#f0e040',hair:'#1a1a24',tunic:'#e8e4d8',legs:'#3a4460',boot:'#2a2a34',hat:'kasa',hc:'#d8b870',hc2:'#8a6a3a',hc3:'#f0e040'},d:'WALKS INTO STORMS ON PURPOSE.'}],
 ['melee','thunderclap','THUNDERCLAP',4,{k:'hammer',short:1,zap:1,c:['#8a90a0','#4a3a2a','#f0e040','#ffffff'],arc:['#2a4aa0','#7ab8ff','#e0f0ff','#ffffff'],snd:'thunder',d:'EVERY SWING IS A WEATHER EVENT.'}],
 ['lantern','stormjar','BOTTLED STORM',3,{k:'bottle',zap:1,fr:'#c8d8e8',fr2:'#5a6a8a',gl:'#3a4a7a',fl:['#ffffff','#f0e040'],lt:[180,210,255],lr:1.1,d:'CORKED BEFORE IT COULD STRIKE.'}],
 ['back','drumring','THUNDER DRUMS',4,{k:'drums',c:['#c83a3a','#f0d060','#3a2a2a'],d:'SOMEONE UP THERE KEEPS THE BEAT.'}],
 ['trail','static','STATIC',2,{gc:'#7ab8ff',cols:['#ffffff','#7ab8ff','#2a4aa0'],ring:'#c0e0ff',gl:'bolt',d:'YOUR HAIR STANDS UP. SO DOES THEIRS.'}],
 ['spell','forkbolt','FORKED BOLT',3,{k:'zap',cols:['#ffffff','#f0e040','#7ab8ff'],tr:['#ffffff','#f0e040','#7ab8ff'],lt:[200,220,255],gl:'bolt',d:'NEVER STRIKES THE SAME THORN TWICE.'}],
 ['hit','krakoom','KRAKOOM',3,{cols:['#ffffff','#f0e040','#7ab8ff'],gl:'bolt',ring:'#c0e0ff',word:'KRAK',d:'LOUD ENOUGH TO SEE.'}],
 ['pose','stomp','THUNDERSTEP',3,{k:'stomp',cols:['#c0e0ff','#f0e040'],gl:'bolt',d:'ONE STEP. THE GROUND APOLOGISES.'}]]);
add('outfit','tidepool','TIDEPOOL',0,{pal:{cloak:'#3a8a9a',scarf:'#f0d8b0'},d:'SALT-FADED AND COMFORTABLE.'});
add('outfit','harvest','HARVEST HAND',2,{pal:{cloak:'#c86a2a',scarf:'#5a3a22',hair:'#e0b050',hat:'kasa',hc:'#e8c870',hc2:'#8a5a2a',hc3:'#c83a3a'},d:'THE FIELDS WILL KEEP. THE THORNS WONT.'});
add('outfit','duelist','DUELIST',3,{pal:{cloak:'#5a1a3a',scarf:'#f0f0f0',hair:'#2a1a14',tunic:'#f4ecd8',hat:'plume',hc:'#2a1a2a',hc2:'#e0b050',hc3:'#ff5a7a'},d:'EN GARDE, MOSTLY FOR SHOW.'});
add('outfit','eclipse','ECLIPSE',4,{pal:{cloak:'#14101e',scarf:'#ff9a2a',hair:'#ffe0a0',tunic:'#2a2238',legs:'#14101e',boot:'#0e0a14',hat:'halo',hc2:'#ff9a2a',long:1},d:'THE SUN, BRIEFLY, IN SOMEONE ELSES WAY.'});
add('melee','bamboo','BAMBOO POLE',0,{k:'staff',c:['#a8c860','#5a7a30','#e0f0a0'],arc:['#3a5a20','#a8c860','#e0f0a0','#ffffff'],snd:'wood',d:'HOLLOW, LIGHT, SURPRISINGLY RUDE.'});
add('melee','smithy','SMITHY HAMMER',1,{k:'hammer',short:1,c:['#7a7a82','#6a4a2a','#a8a8b0','#ffffff'],arc:['#4a4a52','#a8a8b0','#e8e8f0','#ffffff'],snd:'metal',d:'FORGED A THOUSAND HORSESHOES.'});
add('melee','rapier','LONG RAPIER',3,{k:'rapier',short:1,c:['#e8eef4','#3a2a3a','#e0b050','#ffffff'],arc:['#8a6a30','#e0b050','#fff8d0','#ffffff'],snd:'metal',d:'THIN ENOUGH TO SLIP A SECRET.'});
add('melee','lanternpole','STREET POLE',2,{k:'lamphook',c:['#5a5a62','#2a2a32','#c8a050','#ffd27a'],arc:['#6a4a20','#c8a050','#fff0c0','#ffffff'],snd:'chime',d:'THE CITY KIND. IRON, NOT ASH.'});
add('lantern','copperlamp','COPPER LAMP',0,{k:'box',fr:'#c87a4a',fr2:'#6a3a20',gl:'#ffb070',fl:['#fff0d0','#ff9a50'],lt:[255,150,90],d:'GOES GREEN IF YOU LEAVE IT OUT.'});
add('lantern','hivelamp','HIVE LAMP',2,{k:'cocoon',fr:'#e0b040',fr2:'#8a5a20',gl:'#ffd040',fl:['#fff6c8','#ffb020'],lt:[255,200,80],d:'WARM, STICKY, FAINTLY BUZZING.'});
add('lantern','tidebottle','TIDE BOTTLE',2,{k:'bottle',fr:'#d0f0e8',fr2:'#4a7a70',gl:'#2a8aa0',fl:['#e8ffff','#8af0f0'],lt:[110,230,230],d:'A MESSAGE WAS IN HERE ONCE.'});
add('back','satchel','SATCHEL',0,{k:'pack',c:['#5a6a3a','#3a4a2a','#e0b050'],d:'SNACKS, MOSTLY.'});
add('back','balloon','RED BALLOON',1,{k:'balloon',c:['#ff5a6a','#b02a3a','#ffffff'],d:'YOU WON IT. YOU ARE NOT LETTING GO.'});
add('back','duskwings','DUSK MOTH WINGS',3,{k:'wings',st:'lobe',c:['#8a6a9a','#3a2a4a','#ffd27a'],d:'THEY OPEN WHEN THE LAMPS COME ON.'});
add('back','goldballoon','GOLD BALLOON',3,{k:'balloon',c:['#f0c040','#a07010','#fff8d0'],d:'FILLED WITH SOMETHING EXPENSIVE.'});
add('trail','inkwash','INKWASH',0,{gc:'#4a4a6a',cols:['#8a8aa8','#4a4a6a','#2a2a3a'],ring:'#8a8aa8',gl:'drop',d:'BRUSHSTROKES ON THE AIR.'});
add('trail','fireflies','FIREFLIES',1,{gc:'#d0f060',cols:['#f0ffa0','#c8f060','#6a8a2a'],ring:'#e0ff90',gl:'spark',d:'A FEW FRIENDS TAG ALONG.'});
add('trail','northlight','NORTHLIGHT',4,{gc:'#3ad0a0',cols:['#a0ffd8','#3ad0a0','#c06bff'],ring:'#e0fff8',gl:'star',d:'THE SKY, FOLLOWING YOU HOME.'});
add('spell','pebble','PEBBLE',0,{k:'orb',cols:['#e8e0d0','#a8a090','#5a5048'],tr:['#c8c0b0','#8a8070'],lt:[220,210,190],d:'A ROCK. THROWN WITH FEELING.'});
add('spell','lanternfly','LANTERNFLY',2,{k:'moth',cols:['#ffe0d0','#e04a3a','#3a2a2a'],tr:['#ffb0a0','#e04a3a','#8a8a8a'],lt:[255,120,100],gl:'moth',d:'PRETTY. ALSO A PEST.'});
add('spell','solarfork','SOLAR FORK',4,{k:'zap',cols:['#ffffff','#ffd040','#ff7a2a'],tr:['#fff6c8','#ffd040','#ff7a2a'],lt:[255,200,90],gl:'spark',d:'LIGHTNING, BUT IT CAME FROM THE SUN.'});
add('hit','chalk','CHALK DUST',0,{cols:['#ffffff','#e8e4dc','#c8c0b8'],gl:'puff',d:'A CLEAN LITTLE CLAP.'});
add('hit','bonk','BONK',2,{cols:['#ffffff','#ffd040','#4fb0ff'],gl:'star',word:'BONK',ring:'#ffd040',d:'THE FUNNIEST POSSIBLE SOUND.'});
add('hit','corona','CORONA',4,{cols:['#ffffff','#ff9a2a','#ffd27a'],gl:'star',ring:'#ff9a2a',d:'A RING OF FIRE AROUND THE HIT.'});
add('pose','shrug','SHRUG',0,{k:'shrug',cols:['#fff6c8','#ffd27a'],d:'WELL. THAT HAPPENED.'});
add('pose','cheer','CHEER',1,{k:'cheer',cols:['#ffd27a','#ffffff'],gl:'star',d:'FISTS UP. NO NOTES.'});
add('pose','meditate','MEDITATE',2,{k:'meditate',cols:['#c0e0ff','#ffffff'],gl:'spark',d:'BREATHE IN. FLOAT A LITTLE.'});
"""
