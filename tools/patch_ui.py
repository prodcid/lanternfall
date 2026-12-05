# Clean shop + locker layout: smaller 3x5 UI font, more spacing, calmer colour.
# Works by appending later function declarations (the last declaration of a name wins in JS),
# so the original UI code stays intact and other patch modules are untouched.

UI_JS = r"""
/* ============================== CLEAN UI (tools/patch_ui.py) ============================== */
const F3={A:[2,5,7,5,5],B:[6,5,6,5,6],C:[3,4,4,4,3],D:[6,5,5,5,6],E:[7,4,6,4,7],F:[7,4,6,4,4],G:[3,4,5,5,3],H:[5,5,7,5,5],I:[7,2,2,2,7],J:[1,1,1,5,2],K:[5,5,6,5,5],L:[4,4,4,4,7],M:[5,7,7,5,5],N:[6,5,5,5,5],O:[2,5,5,5,2],P:[6,5,6,4,4],Q:[2,5,5,6,3],R:[6,5,6,5,5],S:[3,4,2,1,6],T:[7,2,2,2,2],U:[5,5,5,5,7],V:[5,5,5,5,2],W:[5,5,7,7,5],X:[5,5,2,5,5],Y:[5,5,2,2,2],Z:[7,1,2,4,7],
 '0':[7,5,5,5,7],'1':[2,6,2,2,7],'2':[6,1,2,4,7],'3':[6,1,2,1,6],'4':[5,5,7,1,1],'5':[7,4,6,1,6],'6':[3,4,7,5,7],'7':[7,1,2,2,2],'8':[7,5,7,5,7],'9':[7,5,7,1,6],
 '.':[0,0,0,0,2],',':[0,0,0,2,4],'!':[2,2,2,0,2],'?':[6,1,2,0,2],'-':[0,0,7,0,0],':':[0,2,0,2,0],"'":[2,2,0,0,0],'/':[1,1,2,4,4],'+':[0,2,7,2,0],'(':[1,2,2,2,1],')':[4,2,2,2,4],'>':[4,2,1,2,4],'<':[1,2,4,2,1],'%':[5,1,2,4,5],'&':[2,5,2,5,3]};
function txs(g,s,x,y,c,sh){s=String(s).toUpperCase();if(sh)txs(g,s,x+1,y+1,sh);g.fillStyle=c;let cx=Math.round(x);y=Math.round(y);for(const ch of s){const gl=F3[ch];if(gl)for(let r=0;r<5;r++){const row=gl[r];for(let b=0;b<3;b++)if(row&(4>>b))g.fillRect(cx+b,y+r,1,1)}cx+=4}}
const tws=s=>Math.max(0,String(s).length*4-1);
const txsC=(g,s,x,y,c,sh)=>txs(g,s,Math.round(x-tws(s)/2),y,c,sh);
const fitS=(s,px)=>{s=String(s);const n=Math.floor((px+1)/4);return s.length<=n?s:s.slice(0,Math.max(1,n-1))+'.'};
const UIC={bg:'#120d18',panel:'#17111e',panel2:'#1e1727',edge:'#2a2132',edgeH:'#5e4e62',text:'#e8dcc8',dim:'#857786',gold:'#d8b070'};
function panel(x,y,w,h,bg,edge){rc(ctx,x,y,w,h,edge||UIC.edge);rc(ctx,x+1,y+1,w-2,h-2,bg||UIC.panel)}
/* small flat button: label in the 3x5 font */
function sbtn(id,x,y,w,h,label,o={}){const st=btn(id,x,y,w,h),hv=st.hov&&!o.off,col=o.col||UIC.gold;
 panel(x,y,w,h,o.off?'#141018':hv?shd(col,.28):o.on?shd(col,.2):UIC.panel,o.off?'#221c28':hv?col:o.on?shd(col,.8):UIC.edge);
 txsC(ctx,label,x+w/2,y+Math.round(h/2)-2,o.off?'#4a4050':hv?'#ffffff':o.on?lit(col,.3):'#cfc2b8');
 if(st.hit){if(o.off)sfx('deny');else sfx(o.snd||'click')}return st.hit&&!o.off}
/* text tab: no box, underline when active */
function stab(id,x,y,w,label,on,col=UIC.gold){const st=btn(id,x,y-3,w,11),hv=st.hov;txsC(ctx,label,x+w/2,y,on?lit(col,.25):hv?'#e8dcc8':UIC.dim);if(on)rc(ctx,x+w/2-tws(label)/2-1,y+7,tws(label)+2,1,col);if(st.hit&&!on)sfx('tab');return st.hit}

/* ---- calmer shared pieces (also used by the chapter select and the modals) ---- */
function rarBg(x,y,w,h,R_,hov,col){rc(ctx,x,y,w,h,hov?'#1c1524':'#16111c');const c=R_?R_.c:col;if(!c)return;const top=C(c),n=Math.min(24,h>>1);
 for(let i=0;i<n;i+=2){const k=1-i/n;rc(ctx,x,y+i,w,2,hx2(mixc(top,[22,17,28],1-k*.16)))}
 if(R_&&R_===RAR[RAR.length-1]||(R_&&RAR.indexOf(R_)>=4)){ctx.save();ctx.globalCompositeOperation='lighter';const gr=ctx.createRadialGradient(x+w/2,y+h*.38,0,x+w/2,y+h*.38,w*.6);gr.addColorStop(0,`rgba(${top.join(',')},${(.07+.03*Math.sin(GT*1.6)).toFixed(3)})`);gr.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=gr;ctx.fillRect(x,y,w,h);ctx.restore()}}
function cardEdge(x,y,w,h,c,hov){const e=hov?lit(c,.15):UIC.edge;rc(ctx,x-1,y-1,w+2,1,e);rc(ctx,x-1,y+h,w+2,1,e);rc(ctx,x-1,y,1,h,e);rc(ctx,x+w,y,1,h,e);rc(ctx,x,y,w,1,hov?lit(c,.2):c)}
function tokenBox(x,y,w=96){panel(x,y,w,15,'#16101c','#3a2c2a');drawTokenIcon(ctx,x+4,y+4);const s=META.tokens.toLocaleString('en-US');txt(ctx,s,x+w-5-tw(s),y+5,'#ffe070');txs(ctx,META.pass?'PASS':'TOKENS',x+14,y+5,META.pass?'#7affd0':'#8a7458')}
function header(title,canBack=true){rc(ctx,0,0,W,20,'rgba(14,10,20,.96)');rc(ctx,0,20,W,1,UIC.edge);
 if(sbtn('hdr-back',5,3,20,14,'<',{snd:'back'}))return true;if(canBack&&UI.back){sfx('back');return true}txt(ctx,title,32,8,'#fff2c8');tokenBox(W-101,3);return false}
function pager(id,n,pg,y){if(n<=1)return pg;const s=(pg+1)+' / '+n;if(sbtn(id+'L',W/2-34,y,14,11,'<',{off:pg<=0,snd:'tab'}))pg--;txsC(ctx,s,W/2,y+3,UIC.dim);if(sbtn(id+'R',W/2+20,y,14,11,'>',{off:pg>=n-1,snd:'tab'}))pg++;
 if(UI.wheel&&!modal){const np=clamp(pg+UI.wheel,0,n-1);if(np!==pg){pg=np;sfx('tab')}}return pg}
function priceTag(x,y,p,w,owned,right){let s,c;if(owned){s='OWNED';c='#7fcf6a'}else if(META.pass){s='FREE';c='#7affd0'}if(s){txs(ctx,s,right?x+w-tws(s):x,y,c);return}
 s=p.toLocaleString('en-US');const tx=right?x+w-tws(s):x+9;drawTokenIcon(ctx,tx-9,y-2);txs(ctx,s,tx,y,META.tokens>=p?'#ffe070':'#a0786a')}

/* ---- item card: flat, rarity shown as a strip + label ---- */
function itemCard(id,x,y,w,h,it,s=2){const st=btn(id,x,y,w,h),R_=RAR[Math.max(0,it.r)],own=owns(it.id),hov=st.hov;y+=hov?-1:0;
 rarBg(x,y,w,h,R_,hov);const ph=h-26;pvArea(id+'|'+it.id,lookWith(EQL,it),it.s,x+2,y+3,w-4,ph-4,s);
 rc(ctx,x+1,y+h-25,w-2,24,'#110d16');
 txs(ctx,SLOTN[it.s],x+5,y+5,UIC.dim);
 const nm=tw(it.n)<=w-10?it.n:null;if(nm)txt(ctx,nm,x+5,y+h-21,'#f4ead8');else txs(ctx,fitS(it.n,w-10),x+5,y+h-21,'#f4ead8');
 txs(ctx,R_.n,x+5,y+h-10,R_.c);priceTag(x+5,y+h-10,it.p,w-10,own,true);
 if(own){rc(ctx,x+w-8,y+4,4,4,'#7fcf6a')}
 cardEdge(x,y,w,h,R_.c,hov);return st.hit}

/* ---- bundle card ---- */
function bundleCard(id,x,y,w,h,b,s=3){const st=btn(id,x,y,w,h),hov=st.hov,p=bundlePrice(b),own=!p;y+=hov?-1:0;
 rarBg(x,y,w,h,null,hov,b.col);
 const tg=b.id==='corsair'?'STARTER DEAL':b.tier||(b.price>=4800?'PREMIUM':'BUNDLE');txs(ctx,tg,x+6,y+6,tg==='PREMIUM'?'#e8b050':tg==='STARTER DEAL'||tg==='VALUE PACK'?'#7fcf6a':lit(b.col,.2));
 const nl=wrap(b.n,Math.floor((w-10)/6)).slice(0,2);nl.forEach((l,i)=>txt(ctx,l,x+6,y+16+i*9,'#fff2c8'));
 const py=y+20+nl.length*9,pH=h-(py-y)-50;pvArea(id+'|b|'+b.id,bundleLook(b),'set',x+2,py,w-4,pH,s);
 rc(ctx,x+1,y+h-49,w-2,48,'#110d16');
 wrap(b.tag,Math.floor((w-10)/4)).slice(0,2).forEach((l,i)=>txs(ctx,l,x+6,y+h-45+i*7,'#a8988c'));
 for(let i=0;i<b.items.length;i++){const it=IT[b.items[i]],c=RAR[it.r].c;rc(ctx,x+6+i*6,y+h-29,4,4,owns(it.id)?c:shd(c,.35))}
 const ni=b.items.length+' ITEMS';txs(ctx,ni,x+w-6-tws(ni),y+h-29,UIC.dim);
 if(own)txs(ctx,'OWNED',x+6,y+h-14,'#7fcf6a');else{const vs=b.value.toLocaleString('en-US');txs(ctx,vs,x+6,y+h-17,'#6a5c66');rc(ctx,x+5,y+h-15,tws(vs)+2,1,'#a84a4a');const sv='SAVE '+b.save+'%';txs(ctx,sv,x+6,y+h-9,'#7fcf6a');priceTag(x+6,y+h-12,p,w-12,false,true)}
 cardEdge(x,y,w,h,b.col,hov);return st.hit}

/* ---- shop ---- */
function shopBG(){drawBG('deep',GT*5,0,GT);rc(ctx,0,0,W,H,'rgba(10,7,16,.74)')}
function renderShop(){shopBG();UI.block=false;uiBegin();const blocking=!!modal;UI.block=blocking;
 if(header('ITEM SHOP',!blocking)){uiExit()}
 const tabs=['FEATURED','DAILY','BUNDLES','CATALOG'];for(let i=0;i<4;i++)if(stab('tab'+i,118+i*56,8,52,tabs[i],shopTab===i,'#f0b030')){shopTab=i;shopPage=0}
 if(UI.tab&&!blocking){shopTab=(shopTab+UI.tab+4)%4;shopPage=0;sfx('tab')}
 const rot=rotation(),reset='NEW IN '+fmtHMS(msToReset());
 const sub=(a)=>{txs(ctx,a,10,28,UIC.gold);txs(ctx,reset,W-10-tws(reset),28,UIC.dim)};
 if(shopTab===0){sub("TODAY'S FEATURED");
  rot.fb.forEach((b,i)=>{if(bundleCard('fb'+i,10+i*156,40,146,222,b))openModal('bundle',b)});
  rot.feat.forEach((it,i)=>{if(itemCard('ft'+i,322,40+i*116,148,106,it,2))openModal('item',it)})}
 else if(shopTab===1){sub('DAILY ITEMS');
  rot.daily.forEach((it,i)=>{if(itemCard('dl'+i,10+(i%3)*156,40+Math.floor(i/3)*114,148,104,it,2))openModal('item',it)})}
 else if(shopTab===2){sub(BUNDLES.length+' BUNDLES');const per=3,n=Math.ceil(BUNDLES.length/per);shopPage=clamp(shopPage,0,n-1);
  BUNDLES.slice(shopPage*per,shopPage*per+per).forEach((b,i)=>{if(bundleCard('bd'+i,10+i*156,40,148,208,b))openModal('bundle',b)});shopPage=pager('bdp',n,shopPage,255)}
 else{const sw=(W-20)/SLOTS.length;for(let i=0;i<SLOTS.length;i++)if(stab('cs'+i,10+i*sw,29,sw,SLOTS[i].n,catSlot===i,'#9af0ff')){catSlot=i;shopPage=0}
  const list=ITEMS.filter(it=>it.s===SLOTS[catSlot].k&&it.r>=0).sort((a,b)=>a.r-b.r||a.p-b.p),per=8,n=Math.max(1,Math.ceil(list.length/per));shopPage=clamp(shopPage,0,n-1);
  list.slice(shopPage*per,shopPage*per+per).forEach((it,i)=>{if(itemCard('ct'+i,10+(i%4)*116,44+Math.floor(i/4)*104,108,96,it,2))openModal('item',it)});shopPage=pager('ctp',n,shopPage,255);
  const ow=list.filter(i=>owns(i.id)).length;txs(ctx,ow+' / '+list.length+' OWNED',10,258,UIC.dim)}
 UI.block=false;if(modal)drawModal();
 ctx.save();ctx.globalCompositeOperation='lighter';drawParts(true);ctx.restore();drawParts(false);uiEnd()}

/* ---- locker ---- */
let lockLooks=false,lookFlash=null;
function lockerBG(){drawBG('spire',GT*4,0,GT);rc(ctx,0,0,W,H,'rgba(9,6,15,.72)')}
function renderLocker(){lockerBG();UI.block=false;uiBegin();UI.block=lockLooks;if(header('LOCKER',!lockLooks)){uiExit()}
 const sk=SLOTS[lockSlot].k;
 /* slot list */
 for(let i=0;i<SLOTS.length;i++){const s=SLOTS[i],it=EQL[s.k],x=8,y=28+i*26,w=94,h=23,st=btn('ls'+i,x,y,w,h),on=i===lockSlot,hv=st.hov;
  if(on||hv)rc(ctx,x,y,w,h,on?'#231a2c':'#1a1422');if(on)rc(ctx,x,y,2,h,'#ffd27a');
  txs(ctx,s.n,x+8,y+4,on?UIC.gold:UIC.dim);txs(ctx,fitS(it.n,w-20),x+8,y+13,on?'#f4ead8':'#b4a6ae');rc(ctx,x+w-7,y+14,3,3,it.r<0?'#4a4250':RAR[it.r].c);
  if(st.hit&&!on){lockSlot=i;lockPage=0;lockAnim=null;sfx('tab')}}
 if(UI.tab&&!lockLooks){lockSlot=(lockSlot+UI.tab+8)%8;lockPage=0;lockAnim=null;sfx('tab')}
 if(sbtn('looks',8,242,94,16,'SAVED LOOKS',{col:'#d8b070'}))lockLooks=true;
 /* stage */
 const sx=110,sy=28,sw=140,sh=158;panel(sx,sy,sw,sh,'rgba(8,6,14,.55)','#211a29');
 ctx.save();ctx.globalCompositeOperation='lighter';const gr=ctx.createRadialGradient(sx+sw/2,sy+sh-12,4,sx+sw/2,sy+sh-12,80);gr.addColorStop(0,'rgba(255,210,140,.08)');gr.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=gr;ctx.fillRect(sx,sy,sw,sh);ctx.restore();
 ell(ctx,sx+sw/2,sy+sh-9,34,4,'#0e0a14');ell(ctx,sx+sw/2,sy+sh-10,30,3,'#2c2236');
 const look=lockTry?lookWith(EQL,lockTry):EQL,amode=lockAnim||({outfit:'outfit',melee:'melee',lantern:'outfit',back:'back',trail:'trail',spell:'spell',hit:'hit',pose:'pose'}[sk]);
 const v=pvArea('stage',look,amode,sx+1,sy+2,sw-2,sh-6,3);if(lockFx>0)lockFx-=UDT;
 /* info under the stage */
 const info=lockTry||EQL[sk],rn=info.r<0?'STOCK':RAR[info.r].n,rcol=info.r<0?'#8a8090':RAR[info.r].c;
 if(tw(info.n)<=sw)txt(ctx,info.n,sx,sy+sh+7,'#fff2c8');else txs(ctx,fitS(info.n,sw),sx,sy+sh+7,'#fff2c8');
 txs(ctx,rn,sx,sy+sh+17,rcol);if(lockTry)txs(ctx,'PREVIEW',sx+sw-tws('PREVIEW'),sy+sh+17,'#7a9ab0');
 wrap(info.d||'',Math.floor((sw+1)/4)).slice(0,2).forEach((l,i)=>txs(ctx,l,sx,sy+sh+26+i*7,'#968896'));
 const an=[['IDLE','idle'],['RUN','run'],['STRIKE','melee'],['CAST','cast'],['DASH','trail'],['POSE','pose']];
 for(let i=0;i<6;i++){const[a,k]=an[i];if(sbtn('an'+i,sx+(i%3)*47,sy+sh+44+Math.floor(i/3)*14,46,12,a,{on:amode===k&&!!lockAnim,col:'#9af0ff',snd:'tab'}))lockAnim=lockAnim===k?null:k}
 /* item grid: 3 x 3 with room to breathe */
 const gx=260,owned=ITEMS.filter(it=>it.s===sk&&owns(it.id)).sort((a,b)=>a.r-b.r||a.n.localeCompare(b.n)),total=ITEMS.filter(it=>it.s===sk).length,more=owned.length<total;
 const per=9,n=Math.max(1,Math.ceil(owned.length/per));lockPage=clamp(lockPage,0,n-1);
 txs(ctx,SLOTS[lockSlot].n,gx,28,UIC.gold);txs(ctx,owned.length+' OF '+total+' OWNED',gx+tws(SLOTS[lockSlot].n)+8,28,UIC.dim);
 if(n>1){txsC(ctx,(lockPage+1)+'/'+n,W-29,28,UIC.dim);if(sbtn('lpL',W-50,25,12,11,'<',{off:lockPage<=0,snd:'tab'}))lockPage--;if(sbtn('lpR',W-20,25,12,11,'>',{off:lockPage>=n-1,snd:'tab'}))lockPage++;if(UI.wheel&&!lockLooks){lockPage=clamp(lockPage+UI.wheel,0,n-1)}}
 let hovered=null;owned.slice(lockPage*per,lockPage*per+per).forEach((it,i)=>{const cw=64,ch=62,cx=gx+(i%3)*(cw+8),cy=40+Math.floor(i/3)*(ch+8);
  const st=btn('li'+it.id,cx,cy,cw,ch),R_=RAR[Math.max(0,it.r)],eqd=META.eq[sk]===it.id,hv=st.hov;
  rc(ctx,cx,cy,cw,ch,hv?'#1c1524':'#15101b');pvArea('lk|'+it.id,lookWith(EQL,it),hv?amode:'idle',cx+1,cy+1,cw-2,ch-13,1);
  rc(ctx,cx,cy+ch-12,cw,12,'#100c15');txs(ctx,fitS(it.n,cw-12),cx+4,cy+ch-9,eqd?'#ffe6a8':'#cfc2b8');rc(ctx,cx+cw-6,cy+ch-8,3,3,it.r<0?'#4a4250':R_.c);
  const e=eqd?'#ffd27a':hv?UIC.edgeH:UIC.edge;rc(ctx,cx-1,cy-1,cw+2,1,e);rc(ctx,cx-1,cy+ch,cw+2,1,e);rc(ctx,cx-1,cy,1,ch,e);rc(ctx,cx+cw,cy,1,ch,e);
  if(eqd)txs(ctx,'ON',cx+cw-11,cy+4,'#ffd27a');if(hv)hovered=it;
  if(st.hit&&!eqd){equip(it.id);sfx('eq_'+sk);lockFx=.6;const sv=parts;parts=v.parts;for(let k=0;k<10;k++){const a=R()*6.283,s=rr(30,70);part({k:'gl',gl:'star',x:v.p.wx,y:v.p.wy-10,vx:Math.cos(a)*s,vy:Math.sin(a)*s,drag:2,life:.6,c:pick([R_.c,'#ffffff']),add:true})}v.parts=parts;parts=sv}});
 lockTry=hovered&&hovered.id!==META.eq[sk]?hovered:null;
 if(more){const s='GET MORE IN THE SHOP  >',x=gx,y=252,st=btn('lmore',x-2,y-3,tws(s)+4,11);txs(ctx,s,x,y,st.hov?'#ffe6a8':'#c89a50');if(st.hov)rc(ctx,x,y+7,tws(s),1,'#c89a50');if(st.hit){catSlot=lockSlot;openShop(3);sfx('click')}}
 UI.block=false;
 /* saved looks: one calm panel, a live card per look. click a card to wear it */
 if(lockLooks){rc(ctx,0,0,W,H,'rgba(6,4,12,.76)');const pw=300,ph=168,px0=(W-pw)>>1,py0=(H-ph)>>1;panel(px0,py0,pw,ph,'#17111e','#4a3a4e');
  txt(ctx,'SAVED LOOKS',px0+12,py0+10,'#fff2c8');txs(ctx,'CLICK A LOOK TO WEAR IT',px0+12,py0+21,UIC.dim);
  const cw=64,chh=96,gap=(pw-24-cw*4)/3;
  for(let i=0;i<4;i++){const L=META.loads[i],cx=Math.round(px0+12+i*(cw+gap)),cy=py0+32,st=btn('lcard'+i,cx,cy,cw,chh-18),hv=st.hov&&!!L,cur=L&&SLOTS.every(s=>META.eq[s.k]===L[s.k]);
   rc(ctx,cx,cy,cw,chh-18,hv?'#221a2c':'#1b1524');
   if(L)pvArea('look|'+i,mkLook(L),hv?'set':'idle',cx+1,cy+1,cw-2,chh-32,1);else{txsC(ctx,'EMPTY',cx+cw/2,cy+30,'#4e4252');txsC(ctx,'SAVE YOUR',cx+cw/2,cy+42,'#3e3444');txsC(ctx,'LOOK HERE',cx+cw/2,cy+49,'#3e3444')}
   rc(ctx,cx,cy+chh-31,cw,13,'#120e18');txsC(ctx,cur?'WEARING':'LOOK '+(i+1),cx+cw/2,cy+chh-27,cur?'#ffd27a':L?'#d8ccc0':'#5a4e5c');
   const e=cur?'#ffd27a':hv?'#9af0ff':UIC.edge;rc(ctx,cx-1,cy-1,cw+2,1,e);rc(ctx,cx-1,cy+chh-18,cw+2,1,e);rc(ctx,cx-1,cy,1,chh-18,e);rc(ctx,cx+cw,cy,1,chh-18,e);
   if(st.hit&&L&&!cur){for(const s of SLOTS)if(owns(L[s.k]))META.eq[s.k]=L[s.k];EQL=mkLook(META.eq);saveMeta();sfx('eq_outfit');setTimeout(()=>sfx('eq_pose'),110)}
   const fl=lookFlash&&lookFlash.i===i&&GT-lookFlash.t<1.2;
   if(sbtn('lsv'+i,cx,cy+chh-13,cw,13,fl?'SAVED':L?'SAVE OVER':'SAVE',{col:fl?'#7fcf6a':'#d8b070',on:fl,snd:'none'})){META.loads[i]=Object.assign({},META.eq);saveMeta();sfx('save');lookFlash={i,t:GT}}}
  if(sbtn('lclose',px0+pw-58,py0+ph-20,46,13,'DONE',{snd:'back'})||UI.back){if(UI.back)sfx('back');lockLooks=false}}
 ctx.save();ctx.globalCompositeOperation='lighter';drawParts(true);ctx.restore();drawParts(false);uiEnd()}

"""


def apply(rep):
    rep("\nlet hudTok=0;", UI_JS + "\nlet hudTok=0;", 'clean ui block')
    # opening the locker always starts with the looks panel closed
    rep("function openLocker(){mode='locker';lockPage=0;lockAnim=null;", "function openLocker(){mode='locker';lockPage=0;lockAnim=null;lockLooks=false;", 'locker open resets looks')
