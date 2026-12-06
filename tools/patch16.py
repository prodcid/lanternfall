# 16-bit look pass. Source: lanternfall.backup-pre-16bit.html -> lanternfall.html
# usage: python tools/patch16.py lanternfall.backup-pre-16bit.html lanternfall.html
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()

def rep(a, b, label):
    global s
    n = s.count(a)
    if n != 1:
        print(f'ANCHOR {label}: found {n}x'); sys.exit(1)
    s = s.replace(a, b)

# ---------- A. actor volume shading: top light, under-shade, lantern-side rim ----------
rep("const SC=mk(128,112),SL=mk(128,112),",
    "const SC=mk(128,112),SL=mk(128,112),SR=mk(128,112),", 'SR canvas')
rep("function blit(w,h,pvx,pvy,fn,X,Y,o={}){const g=SC.x;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h);g.save();fn(g);g.restore();",
    """function vol(w,h,rim){const r=SR.x,g=SC.x;
 const pass=(dx,dy,col,a)=>{r.globalCompositeOperation='source-over';r.clearRect(0,0,w,h);r.drawImage(SC,0,0,w,h,0,0,w,h);r.globalCompositeOperation='source-in';r.fillStyle=col;r.fillRect(0,0,w,h);
  r.globalCompositeOperation='destination-out';r.drawImage(SC,0,0,w,h,dx,dy,w,h);g.globalAlpha=a;g.globalCompositeOperation='source-atop';g.drawImage(SR,0,0,w,h,0,0,w,h);g.globalAlpha=1;g.globalCompositeOperation='source-over'};
 pass(0,1,'#fff2d8',.24);pass(0,-1,'#08040e',.34);pass(1,0,'#08040e',.14);if(rim)pass(-1,0,rim,.55)}
function blit(w,h,pvx,pvy,fn,X,Y,o={}){const g=SC.x;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h);g.save();fn(g);g.restore();if(!o.flat)vol(w,h,o.rim);""", 'blit vol')
rep("{gc:ghostCol(p),flip:p.face<0,rot,",
    "{gc:ghostCol(p),rim:`rgb(${lookOf(p).lantern.lt.join(',')})`,flip:p.face<0,rot,", 'player rim')

# ---------- B. terrain bevel: light from upper-left, dithered depth falloff ----------
rep("const col=sh(X,Y,dT,dL,dR,dB),o=(Y*wd.pw+X)*4;",
    "const col=bev(sh(X,Y,dT,dL,dR,dB),dT,dL,dR,dB,X,Y),o=(Y*wd.pw+X)*4;", 'bake bev')
rep("function bakeTerrain(wd){",
    """function bev(c,dT,dL,dR,dB,X,Y){const m=Math.min(dL,dR,dB);if(m===0||c===OUTL)return c;let f=1;
 if(dL<=3)f*=[1,1.3,1.16,1.07][dL];
 if(dR<=3)f*=[1,.7,.82,.92][dR];
 if(dB<=4)f*=[1,.58,.7,.82,.92][dB];
 if(dT>=1&&dT<=2&&dL>3&&dR>3)f*=dT===1?1.12:1.05;
 const ao=Math.min(m,dT);if(ao>8){const k=Math.min(3,Math.floor((ao-8)/10+bay(X,Y)));f*=1-k*.07}
 return f===1?c:mul(c,f)}
function bakeTerrain(wd){""", 'bev fn')

# ---------- C. backgrounds: drifting dithered mist banks + a far layer for the caves ----------
rep("function drawBG(id,cx,cy,tt){const B=getBG(id);ctx.drawImage(B.sky,0,0);skyFx(id,tt);\n for(const L of B.layers){const lw=L.c.width;let ox=-(((cx*L.sp+(L.drift||0)*tt)%lw+lw)%lw);const oy=Math.round(-6-cy*L.sp*.4);ctx.drawImage(L.c,Math.round(ox),oy);ctx.drawImage(L.c,Math.round(ox)+lw,oy)}}",
    """const FOG={grove:[['#9a4f7a',150,215,.55,.12],['#5a3466',196,252,.6,.26]],deep:[['#16304e',120,250,.5,.1],['#0e2238',170,262,.62,.26]],spire:[['#4a3a80',120,205,.5,.08],['#2a2456',170,250,.6,.22]]};
const FOGC={};
function fogLayer(col,y0,y1,mx,seed){const k=col+y0+seed;if(FOGC[k])return FOGC[k];const LW=960,c=mk(LW,H+12),g=c.x,img=g.createImageData(LW,H+12),d=img.data,cc=C(col);
 for(let y=0;y<H+12;y++){const v=clamp((y-y0)/(y1-y0),0,1);if(v<=0)continue;for(let x=0;x<LW;x++){const wob=vnoise(x*.012+seed,y*.03)*.9+vnoise(x*.04+seed*3,y*.08)*.35-.4;const dn=clamp(v*mx+wob*.38*Math.sin(v*Math.PI),0,1);
  const q=Math.floor(dn*5)/5;if(q>0){const o=(y*LW+x)*4;d[o]=cc[0];d[o+1]=cc[1];d[o+2]=cc[2];d[o+3]=q*150}}}
 g.putImageData(img,0,0);return FOGC[k]=c}
function drawBG(id,cx,cy,tt){const B=getBG(id);ctx.drawImage(B.sky,0,0);skyFx(id,tt);const F=FOG[id]||[];
 B.layers.forEach((L,i)=>{const lw=L.c.width;let ox=-(((cx*L.sp+(L.drift||0)*tt)%lw+lw)%lw);const oy=Math.round(-6-cy*L.sp*.4);ctx.drawImage(L.c,Math.round(ox),oy);ctx.drawImage(L.c,Math.round(ox)+lw,oy);
  const f=F[i];if(f&&i<B.layers.length-1){const fc=fogLayer(f[0],f[1],f[2],f[3],i*7+1),sp=L.sp*1.15;let fx=-(((cx*sp+(6+i*5)*tt)%960+960)%960);ctx.globalAlpha=.85;ctx.drawImage(fc,Math.round(fx),oy);ctx.drawImage(fc,Math.round(fx)+960,oy);ctx.globalAlpha=1}})}""", 'drawBG fog')
# caves: a distant layer of huge dim crystal columns + faint falling light shafts
rep("  b={sky,layers:[{c:L0,sp:.14},{c:L1,sp:.34}]}}",
    """  const LF=layer(LW,LH,(g,w)=>{const r=mulberry(23);for(let i=0;i<9;i++){const x=Math.round(r()*w),cw=10+Math.round(r()*16),h=120+r()*130,top=LH-h;for(const o of[0,-w,w]){const X=x+o;for(let j=0;j<h;j++){const ww=Math.round(cw*(.55+.45*Math.min(1,j/30)));rc(g,X-ww,top+j,ww*2,1,j%9===0?'#122038':'#101c32');px(g,X-ww,top+j,'#1c3a5a');if(j%3===0)px(g,X+ww-1,top+j,'#0a1222')}
    for(let k=0;k<4;k++){const yy=top+12+Math.round(r()*(h-30));rc(g,X-2,yy,4,2,'#2a6a8a');px(g,X-1,yy,'#6ad8f0')}tri(g,X,top+2,cw*.55|0,16,'#16284a')}}
   for(let x=0;x<w;x++){const y=Math.round(ridge(x,w,236,[[10,3,.9],[4,11,2.2]]));rc(g,x,y,1,LH-y,'#0c1528');if(hash(x,3)<.35)px(g,x,y,'#1e3a58')}});
  b={sky,layers:[{c:LF,sp:.06},{c:L0,sp:.14},{c:L1,sp:.34}]}}""", 'deep far layer')
rep(" else{for(let i=0;i<12;i++){const x=(hash(i,9)*W)|0,y=(60+hash(i,4)*170)|0,a=.12+Math.sin(tt*1.5+i)*.1;",
    """ else{for(let i=0;i<5;i++){const x=60+i*96+Math.sin(tt*.13+i*2)*18,a=.03+Math.sin(tt*.4+i*1.7)*.014;ctx.fillStyle=`rgba(80,190,255,${Math.max(0,a)})`;for(let y=0;y<H;y+=2){const ww=14+y*.09,xx=x-y*.22;ctx.fillRect(Math.round(xx-ww/2+((y>>1)&1)),y,Math.round(ww),1)}}
  for(let i=0;i<12;i++){const x=(hash(i,9)*W)|0,y=(60+hash(i,4)*170)|0,a=.12+Math.sin(tt*1.5+i)*.1;""", 'deep shafts')

# ---------- D. dithered light falloff (world-anchored Bayer, 6 levels) ----------
rep("const LC=mk(W,H);",
    "const LC=(()=>{const c=document.createElement('canvas');c.width=W;c.height=H;c.x=c.getContext('2d',{willReadFrequently:true});c.x.imageSmoothingEnabled=false;return c})();", 'LC')
rep("gr.addColorStop(0,'rgba(0,0,0,1)');gr.addColorStop(.34,'rgba(0,0,0,1)');gr.addColorStop(.35,'rgba(0,0,0,.72)');gr.addColorStop(.62,'rgba(0,0,0,.72)');gr.addColorStop(.63,'rgba(0,0,0,.36)');gr.addColorStop(1,'rgba(0,0,0,0)');",
    "gr.addColorStop(0,'rgba(0,0,0,1)');gr.addColorStop(.3,'rgba(0,0,0,1)');gr.addColorStop(.62,'rgba(0,0,0,.6)');gr.addColorStop(1,'rgba(0,0,0,0)');", 'light stops')
rep(" g.globalCompositeOperation='source-over';ctx.drawImage(LC,0,0);",
    """ g.globalCompositeOperation='source-over';
 {const id=g.getImageData(0,0,W,H),d=id.data,ox=CX&3,oy=CY&3,LV=6,top=Math.round(dark*255);for(let y=0;y<H;y++){const row=((y+oy)&3)*4;let i=y*W*4+3;for(let x=0;x<W;x++,i+=4){const a0=d[i];if(a0===0||a0===top)continue;const a=a0/top*LV,fl=a|0;d[i]=((a-fl>BAY[row+((x+ox)&3)])?fl+1:fl)*top/LV}}g.putImageData(id,0,0)}
 ctx.drawImage(LC,0,0);""", 'dither light')

# ---------- E. fuller music: stereo doubled lead, wide pad, sub bass ----------
rep("n.connect(g);g.connect(o.dest||AU.sfx);send(g,o);os.start(t)",
    "n.connect(g);let out=g;if(o.pan&&A.createStereoPanner){const p=A.createStereoPanner();p.pan.value=o.pan;g.connect(p);out=p}out.connect(o.dest||AU.sfx);send(g,o);os.start(t)", 'tone pan')
rep(" if(st===0||st===8||(s.kick>1&&(st===6||st===14)))tone({type:'triangle',f:mf(bass),d:sd*3.2,v:.2,dest:M,at,lp:900});",
    " if(st===0||st===8||(s.kick>1&&(st===6||st===14))){tone({type:'triangle',f:mf(bass),d:sd*3.2,v:.17,dest:M,at,lp:900});tone({type:'sine',f:mf(bass-12),d:sd*3.6,a:.01,v:.13,dest:M,at});tone({type:'sawtooth',f:mf(bass),d:sd*1.4,v:.03,dest:M,at,lp:600,q:3})}", 'bass')
rep("tone({type:'square',f:mf(n+12),d:sd*1.5,v:.028,dest:M,at,lp:2300,rev:.35})}",
    "tone({type:'square',f:mf(n+12),d:sd*1.5,v:.024,dest:M,at,lp:2300,rev:.35,pan:((i/s.arp)|0)%2?.45:-.45})}", 'arp pan')
rep("for(const n of[tn[0],tn[1],tn[2]])tone({type:'sawtooth',f:mf(n),d:sd*15,a:sd*4,v:.016,dest:M,at,lp:1100,det:rr(-9,9),rev:.45});",
    "for(const n of[tn[0],tn[1],tn[2]])for(const pn of[-.6,.6])tone({type:'sawtooth',f:mf(n),d:sd*15,a:sd*4,v:.011,dest:M,at,lp:1100,det:pn*12+rr(-4,4),rev:.5,pan:pn});", 'pad wide')
rep("if(n>0){tone({type:'square',f:mf(n),d:sd*1.8,v:.04,dest:M,at,lp:2800,rev:.4});tone({type:'triangle',f:mf(n),d:sd*2.2,v:.06,dest:M,at})}",
    "if(n>0){tone({type:'square',f:mf(n),d:sd*1.8,a:.008,v:.026,dest:M,at,lp:2800,rev:.4,pan:-.25,det:-7});tone({type:'square',f:mf(n),d:sd*1.8,a:.008,v:.026,dest:M,at,lp:2600,rev:.4,pan:.25,det:7});tone({type:'triangle',f:mf(n),d:sd*2.2,v:.055,dest:M,at});tone({type:'sine',f:mf(n+12),d:sd*1.2,v:.012,dest:M,at:at+sd*.5,rev:.6})}", 'lead double')

# ================= F. EFFECT COSMETICS: colour ramps, stepped fades, halos =================
# ramp helper: hot core -> base -> cooled ember, cached per colour; non-hex colours pass through
rep("function drawParts(add){for(const q of parts){if(!!q.add!==add)continue;const k=q.t/q.life;",
    """const RAMP={};function ramp(c){if(RAMP[c])return RAMP[c];if(typeof c!=='string'||c[0]!=='#'||c.length!==7)return RAMP[c]=[c,c,c];return RAMP[c]=[lit(c,.55),c,shd(c,.55)]}
const stepA=a=>a>.8?1:a>.55?.7:a>.3?.45:a>.08?.22:0;
function pcol(q,k,add){const r=ramp(q.c);return add?(k<.18?r[0]:k>.62?r[2]:r[1]):(k>.6?r[2]:r[1])}
function drawParts(add){const fr=Math.floor(GT*60)&1;for(const q of parts){if(!!q.add!==add)continue;const k=q.t/q.life;""", 'parts head')
rep("switch(q.k){case'px':ctx.globalAlpha=add?1-k:Math.min(1,(1-k)*2);ctx.fillStyle=q.c;ctx.fillRect(Math.round(q.x),Math.round(q.y),q.s,q.s);break;",
    """switch(q.k){case'px':{const a=stepA(add?1-k:Math.min(1,(1-k)*2));if(!a||(a<.3&&fr))break;ctx.globalAlpha=a;const X=Math.round(q.x),Y=Math.round(q.y),sz=q.s||1;ctx.fillStyle=pcol(q,k,add);ctx.fillRect(X,Y,sz,sz);
  if(sz>1&&k<.5){ctx.fillStyle=ramp(q.c)[0];ctx.fillRect(X,Y,1,1)}if(add&&k<.35){ctx.globalAlpha=a*.3;ctx.fillStyle=q.c;ctx.fillRect(X-1,Y,sz+2,sz);ctx.fillRect(X,Y-1,sz,sz+2)}break}""", 'px part')
rep("case'dust':ctx.globalAlpha=(1-k)*.6;disc(ctx,q.x,q.y,Math.round(q.s*(.6+k*.8)),q.c);break;",
    "case'dust':{const a=stepA((1-k)*.75);if(!a)break;ctx.globalAlpha=a;const rr_=Math.round(q.s*(.6+k*.8)),r=ramp(q.c);disc(ctx,q.x,q.y,rr_,r[2]);if(rr_>1)disc(ctx,q.x-.6,q.y-.6,rr_-1,q.c);if(rr_>2&&k<.5)px(ctx,Math.round(q.x-rr_/2),Math.round(q.y-rr_/2),r[0]);break}", 'dust part')
rep("case'ring':ctx.globalAlpha=1-k;ringPx(ctx,q.x,q.y,Math.round(q.s+easeOut(k)*q.grow),q.c);break;",
    "case'ring':{const a=stepA(1-k);if(!a)break;const R_=Math.round(q.s+easeOut(k)*q.grow),r=ramp(q.c);ctx.globalAlpha=a;ringPx(ctx,q.x,q.y,R_,k<.25?r[0]:q.c);if(R_>3){ctx.globalAlpha=a*.55;ringPx(ctx,q.x,q.y,R_-1,r[2])}if(R_>6&&k<.5){ctx.globalAlpha=a*.3;ringPx(ctx,q.x,q.y,R_+1,q.c)}break}", 'ring part')
rep("case'spark':ctx.globalAlpha=1-k*.5;ln(ctx,q.x,q.y,q.x-q.vx*.03,q.y-q.vy*.03,q.c,1);break;",
    "case'spark':{const r=ramp(q.c);ctx.globalAlpha=stepA(1-k*.6);ln(ctx,q.x-q.vx*.015,q.y-q.vy*.015,q.x-q.vx*.04,q.y-q.vy*.04,r[2],1);ln(ctx,q.x,q.y,q.x-q.vx*.018,q.y-q.vy*.018,q.c,1);px(ctx,Math.round(q.x),Math.round(q.y),k<.5?r[0]:q.c);break}", 'spark part')
rep("case'gl':ctx.globalAlpha=add?1-k:Math.min(1,(1-k)*2);drawGlyph(ctx,q.gl,q.x,q.y,q.c);break;",
    "case'gl':{const a=stepA(add?1-k:Math.min(1,(1-k)*2));if(!a||(a<.3&&fr))break;const r=ramp(q.c);if(add){ctx.globalAlpha=a*.35;for(const[dx,dy]of OFS)drawGlyph(ctx,q.gl,q.x+dx,q.y+dy,r[2])}ctx.globalAlpha=a;drawGlyph(ctx,q.gl,q.x,q.y,pcol(q,k,add));if(add&&k<.3){ctx.globalAlpha=a*.8;px(ctx,Math.round(q.x),Math.round(q.y),r[0])}break}", 'glyph part')

# bolts: dithered halo + motion afterimage behind every spell skin
rep("function drawBolt(g,q,sp){const x=Math.round(q.x)",
    """function drawBolt(g,q,sp){const c=sp.cols,x=Math.round(q.x),y=Math.round(q.y),dir=Math.sign(q.vx)||1;
 g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.16;disc(g,x,y,6,c[1]);g.globalAlpha=.24;disc(g,x,y,4,c[1]);g.globalAlpha=.3;disc(g,x,y,2,c[0]);g.restore();
 g.save();g.globalAlpha=.22;drawBolt0(g,{x:q.x-dir*5,y:q.y,vx:q.vx,t:q.t-.03},sp);g.globalAlpha=.45;drawBolt0(g,{x:q.x-dir*2.5,y:q.y,vx:q.vx,t:q.t-.015},sp);g.restore();
 drawBolt0(g,q,sp)}
function drawBolt0(g,q,sp){const x=Math.round(q.x)""", 'bolt wrap')

# swing arcs: white-hot leading edge, bright outer rim, dithered tail
rep("for(let r=10;r<=(p.combo===3?22:19)-SH;r++){if(f<.3&&r<16)continue;if(f<.55&&r<13)continue;const col=r>=17-SH?(f>.6?AR[3]:AR[2]):r>=14-SH?AR[1]:AR[0];ctx.fillStyle=col;ctx.fillRect(Math.round(cx+Math.sin(a)*r*p.face),Math.round(cy-Math.cos(a)*r),1,1)}",
    "const rmax=(p.combo===3?22:19)-SH;for(let r=10;r<=rmax;r++){if(f<.3&&r<16)continue;if(f<.55&&r<13)continue;const X=Math.round(cx+Math.sin(a)*r*p.face),Y=Math.round(cy-Math.cos(a)*r);if(f<.42&&bay(X,Y)>f/.42+.08)continue;let col;if(f>.88)col=r>=13-SH?AR[3]:AR[2];else if(r>=rmax)col=f>.35?AR[3]:AR[2];else col=r>=17-SH?(f>.6?AR[2]:AR[1]):r>=14-SH?AR[1]:AR[0];ctx.fillStyle=col;ctx.fillRect(X,Y,1,1)}", 'smear')

# dash afterimages: three-step fade, last step flickers, colour cools as it fades
rep("function drawGhosts(){for(const g of ghosts){ctx.save();ctx.globalAlpha=g.life/g.max*.55;",
    "function drawGhosts(){const fr=Math.floor(GT*60)&1;for(const g of ghosts){const k=g.life/g.max;if(k<.3&&fr)continue;ctx.save();ctx.globalAlpha=k>.66?.6:k>.3?.38:.24;", 'ghost fade')

# pirate doubloons: the 'coin' glyph becomes a shaded, spinning 5px gold coin
rep("function drawGlyph(g,k,x,y,c){const G=GLY[k];if(!G)return;",
    """function drawCoin(g,x,y,c){const r=c[0]==='#'&&c.length===7?[lit(c,.6),c,shd(c,.5)]:[c,c,c],ph=Math.floor((GT*10+x*.37+y*.21)%4),w=[5,3,1,3][ph],X=Math.round(x-w/2),Y=Math.round(y-2.5);
 if(w===1){g.fillStyle=r[2];g.fillRect(X,Y,1,5);g.fillStyle=r[0];g.fillRect(X,Y+1,1,1);return}
 g.fillStyle=r[2];g.fillRect(X,Y+1,w,3);g.fillRect(X+1,Y,w-2,5);
 g.fillStyle=r[1];if(w===5){g.fillRect(X+1,Y+1,3,3)}else g.fillRect(X+1,Y+1,1,3);
 g.fillStyle=r[0];g.fillRect(X+1,Y+1,1,1);if(w===5){g.fillRect(X+2,Y+2,1,1)}}
function drawGlyph(g,k,x,y,c){if(k==='coin'){drawCoin(g,x,y,c);return}const G=GLY[k];if(!G)return;""", 'coin glyph')

# ===== G+H: mouse controls and the Captain's Token (tools/patch_gh.py) =====
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import patch_gh
patch_gh.apply(rep)

# ===== new cosmetics drop (tools/patch_cos.py) =====
import patch_cos
patch_cos.apply(rep)

# ===== chapter IV: the Sunken Shore (tools/patch_ch4.py) =====
import patch_ch4
patch_ch4.apply(rep)
# ===== cosmetics readability overhaul (tools/patch_cosx.py) =====
import patch_cosx
patch_cosx.apply(rep)

# ===== clean shop + locker layout (tools/patch_ui.py) =====
import patch_ui
patch_ui.apply(rep)

# ===== camp hub, charms, endless lantern (tools/patch_camp.py) =====
import patch_camp
patch_camp.apply(rep)

# ===== hi-res cosmetic previews (tools/patch_hires.py) =====
import patch_hires
patch_hires.apply(rep)

# ===== JADE KOI hi-res bundle (tools/patch_koi.py) =====
import patch_koi
patch_koi.apply(rep)

# ===== GALEWORKS stage 1: glide, 8-way dash, wind, planted lantern (tools/patch_gale.py) =====
import patch_gale
patch_gale.apply(rep)

# ===== GALEWORKS stage 2: five foes + gauntlets (tools/patch_gale2.py) =====
import patch_gale2
patch_gale2.apply(rep)

# ===== GALEWORKS stage 3: Chapter V THE STORMWORKS (tools/patch_gale3.py) =====
import patch_gale3
patch_gale3.apply(rep)

# ===== CO-OP lobby, peer to peer (tools/patch_coop.py) =====
import patch_coop
patch_coop.apply(rep)

# ===== ADMIN portal, owner-signed (tools/patch_admin.py) =====
import patch_admin
patch_admin.apply(rep)

# ===== CO-OP shared world: flares, revive, sockets, gauntlets, crumbles (tools/patch_coop2.py) =====
import patch_coop2
patch_coop2.apply(rep)

# ===== EXPANSION step 1-2: progression foundation + world mastery =====
import patch_prog
patch_prog.apply(rep)
import patch_mastery
patch_mastery.apply(rep)
import patch_relic
patch_relic.apply(rep)
import patch_depths
patch_depths.apply(rep)
import patch_depths_net
patch_depths_net.apply(rep)
import patch_depths2
patch_depths2.apply(rep)
import patch_relic2
patch_relic2.apply(rep)
import patch_mastery2
patch_mastery2.apply(rep)
import patch_secrets
patch_secrets.apply(rep)
import patch_range
patch_range.apply(rep)

open(dst, 'w', encoding='utf8').write(s)
print('ok', len(s))
