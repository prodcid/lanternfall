# The camp update: a walkable Keeper's camp hub, lantern charms, and the Endless Lantern daily run.
# Levels 'K' (camp) and 'E' (endless floor) are synthetic: parseLevel reads them from XLV instead of LV.

CAMP_JS = r"""
/* ============================== CAMP UPDATE (tools/patch_camp.py) ============================== */
const XLV={};let CAMP_RET=false,CAMP_AT=null,END=null,charmMsg=null;

/* ---------------- charms ---------------- */
const CHARMS=[
 {id:'springheel',n:'SPRINGHEEL',d:'YOUR DOUBLE JUMP GOES HIGHER.',p:600,c:'#9af0ff',g:'wing'},
 {id:'emberheart',n:'EMBER HEART',d:'ONE EXTRA HEART.',p:900,c:'#ff6070',g:'heart'},
 {id:'swiftwick',n:'SWIFT WICK',d:'DASH FURTHER AND RECHARGE FASTER.',p:700,c:'#ffd27a',g:'bolt'},
 {id:'pogomend',n:'POGO MENDER',d:'EVERY FOURTH POGO HEALS A HEART.',p:1100,c:'#7fe07a',g:'leaf'},
 {id:'brightblade',n:'BRIGHT BLADE',d:'STRIKES HIT 50% HARDER.',p:1200,c:'#e8e8ff',g:'blade'},
 {id:'quickcast',n:'QUICK CAST',d:'MANA REFILLS TWICE AS FAST.',p:800,c:'#c07aff',g:'drop'},
 {id:'thornskin',n:'THORNSKIN',d:'YOUR FIRST SPIKE HIT EACH LIFE IS FREE.',p:750,c:'#9a7a5a',g:'thorn'},
 {id:'magnet',n:'EMBER MAGNET',d:'EMBERS DRIFT TO YOU FROM FAR AWAY.',p:600,c:'#ff9a40',g:'gem'},
 {id:'longchain',n:'LONG CHAIN',d:'THE HOOK REACHES 40% FURTHER.',p:700,c:'#e8d080',g:'ring',req:'hook'},
 {id:'deepflare',n:'DEEP FLARE',d:'FLARES BURN BIGGER AND LONGER.',p:700,c:'#ff7a3a',g:'flame',req:'flare'},
 {id:'secondwind',n:'SECOND WIND',d:'ONCE PER RUN, CHEAT DEATH WITH ONE HEART.',p:0,c:'#fff2c8',g:'star',earn:5},
 {id:'tokenluck',n:'LUCKY TOKEN',d:'15% MORE TOKENS FROM EVERYTHING.',p:0,c:'#f0b030',g:'coin',earn:10}];
const CHM={};for(const c of CHARMS)CHM[c.id]=c;
function cmeta(){if(!META.charmOwn)META.charmOwn={};if(!META.charms)META.charms=[];if(!META.charmSlots)META.charmSlots=2;return META}
function hasC(id){const m=META;return !!(m&&m.charms&&m.charms.indexOf(id)>=0)}
function applyCharms(p){cmeta();p.maxHp=5+(hasC('emberheart')?1:0);p.thornUsed=0;p.pogoN=0}
function drawCharmIcon(x,y,ch,dim){const c=dim?shd(ch.c,.45):ch.c,d=shd(c,.55),l=lit(c,.45);x=Math.round(x);y=Math.round(y);
 rc(ctx,x+2,y,6,10,'#140c18');rc(ctx,x,y+2,10,6,'#140c18');rc(ctx,x+1,y+1,8,8,'#140c18');rc(ctx,x+2,y+1,6,8,d);rc(ctx,x+1,y+2,8,6,d);rc(ctx,x+2,y+2,6,6,c);
 const P=(a,b,k)=>px(ctx,x+a,y+b,k||l);
 switch(ch.g){case'wing':P(3,5);P(4,4);P(5,4);P(6,3);P(4,6,d);break;case'heart':P(3,3);P(6,3);P(3,4);P(4,4);P(5,4);P(6,4);P(4,5);P(5,5);break;
  case'bolt':P(5,2);P(4,3);P(4,4);P(5,4);P(5,5);P(4,6);break;case'leaf':P(3,6);P(4,5);P(5,4);P(6,3);P(5,5,d);break;
  case'blade':P(6,2);P(5,3);P(4,4);P(3,5);P(3,6,d);break;case'drop':P(4,3);P(4,4);P(5,4);P(3,5);P(4,5);P(5,5);break;
  case'thorn':P(3,3);P(6,3);P(4,4);P(5,5);P(3,6);P(6,6);break;case'gem':P(4,3);P(5,3);P(3,4);P(6,4);P(4,5);P(5,5);P(4,6,d);break;
  case'ring':P(4,3);P(5,3);P(3,4);P(6,4);P(3,5);P(6,5);P(4,6);P(5,6);break;case'flame':P(4,3);P(5,4);P(4,5);P(5,5);P(4,6);P(3,5,d);break;
  case'star':P(4,2);P(4,3);P(2,4);P(3,4);P(4,4);P(5,4);P(6,4);P(3,6);P(5,6);break;case'coin':P(4,3);P(5,3);P(3,4);P(3,5);P(4,6);P(5,6);P(6,4,d);break}
 if(!dim)px(ctx,x+2,y+2,'#ffffff')}
function charmState(ch){const m=cmeta(),own=!!m.charmOwn[ch.id],eq=hasC(ch.id),lockReq=ch.req&&!powers()[ch.req];return{own,eq,lockReq,earnOnly:!!ch.earn}}
function charmClick(ch){const m=cmeta(),S=charmState(ch);
 if(S.eq){m.charms=m.charms.filter(i=>i!==ch.id);saveMeta();sfx('back');charmMsg=[ch.n+' TAKEN OFF',GT];return}
 if(S.own){if(m.charms.length>=m.charmSlots){sfx('deny');charmMsg=['ALL SLOTS FULL. TAKE ONE OFF FIRST.',GT];return}m.charms.push(ch.id);saveMeta();sfx('eq_lantern');charmMsg=[ch.n+' EQUIPPED',GT];return}
 if(S.earnOnly){sfx('deny');charmMsg=['REACH DEPTH '+ch.earn+' IN THE ENDLESS LANTERN',GT];return}
 if(S.lockReq){sfx('deny');charmMsg=['NEEDS THE '+ch.req.toUpperCase()+' FROM THE SUNKEN SHORE',GT];return}
 if(META.tokens<ch.p){sfx('deny');charmMsg=['NEED '+(ch.p-META.tokens).toLocaleString('en-US')+' MORE TOKENS',GT];return}
 META.tokens-=ch.p;m.charmOwn[ch.id]=1;if(m.charms.length<m.charmSlots)m.charms.push(ch.id);saveMeta();sfx('buy');charmMsg=[ch.n+' FORGED',GT]}
function grantCharm(id){const m=cmeta();if(m.charmOwn[id])return;m.charmOwn[id]=1;saveMeta();toast('CHARM FOUND: '+CHM[id].n,'#ffd27a',3.4);sfx('reveal')}

function renderCharms(){drawBG('spire',GT*4,0,GT);rc(ctx,0,0,W,H,'rgba(9,6,15,.74)');uiBegin();if(header('CHARMS')){uiExit();uiEnd();return}
 const m=cmeta();txs(ctx,'SLOTS',10,28,UIC.gold);txs(ctx,'CLICK A CHARM TO FORGE OR EQUIP IT. CLICK A SLOT TO TAKE IT OFF.',40,28,UIC.dim);
 for(let i=0;i<3;i++){const x=10+i*118,y=38,w=112,h=20,open=i<m.charmSlots,id=m.charms[i],ch=id&&CHM[id];
  if(!open){if(i===m.charmSlots){if(sbtn('cslot'+i,x,y,w,h,'UNLOCK SLOT  1,500',{col:'#f0b030',off:META.tokens<1500})){META.tokens-=1500;m.charmSlots++;saveMeta();sfx('buy');charmMsg=['THIRD SLOT UNLOCKED',GT]}}else panel(x,y,w,h,'#141018','#221c28');continue}
  const st=btn('cslot'+i,x,y,w,h),hv=st.hov&&!!ch;panel(x,y,w,h,hv?'#241b2c':'#1a1422',ch?shd(ch.c,.7):UIC.edge);
  if(ch){drawCharmIcon(x+5,y+5,ch);txs(ctx,ch.n,x+20,y+8,'#f4ead8');if(hv)txs(ctx,'OFF',x+w-16,y+8,'#c88a8a')}else txsC(ctx,'EMPTY',x+w/2,y+8,'#4e4252');
  if(st.hit&&ch)charmClick(ch)}
 let hov=null;CHARMS.forEach((ch,i)=>{const x=10+(i%4)*118,y=68+Math.floor(i/4)*60,w=112,h=54,S=charmState(ch),st=btn('ch_'+ch.id,x,y,w,h),hv=st.hov;
  rc(ctx,x,y,w,h,hv?'#1d1626':'#16111c');rc(ctx,x,y,w,1,S.eq?'#ffd27a':S.own?shd(ch.c,.8):UIC.edge);
  const e=S.eq?'#ffd27a':hv?UIC.edgeH:UIC.edge;rc(ctx,x-1,y-1,w+2,1,e);rc(ctx,x-1,y+h,w+2,1,e);rc(ctx,x-1,y,1,h,e);rc(ctx,x+w,y,1,h,e);
  drawCharmIcon(x+6,y+6,ch,!S.own);txt(ctx,ch.n,x+21,y+8,S.own?'#fff2c8':'#b4a6ae');
  wrap(ch.d,26).slice(0,2).forEach((l,k)=>txs(ctx,l,x+6,y+21+k*7,'#968896'));
  let s,c;if(S.eq){s='EQUIPPED';c='#ffd27a'}else if(S.own){s='OWNED';c='#7fcf6a'}else if(S.earnOnly){s='ENDLESS DEPTH '+ch.earn;c='#9a8cc8'}else if(S.lockReq){s='NEEDS THE '+ch.req.toUpperCase();c='#8a7c86'}
  if(s)txs(ctx,s,x+6,y+h-10,c);else{const p=ch.p.toLocaleString('en-US');drawTokenIcon(ctx,x+6,y+h-12);txs(ctx,p,x+16,y+h-10,META.tokens>=ch.p?'#ffe070':'#a0786a');txs(ctx,'FORGE',x+w-26,y+h-10,hv?'#ffe6a8':UIC.dim)}
  if(hv)hov=ch;if(st.hit)charmClick(ch)});
 if(charmMsg&&GT-charmMsg[1]<2.6)txsC(ctx,charmMsg[0],W/2,256,'#ffe6a8');else txsC(ctx,m.charms.length+' OF '+m.charmSlots+' SLOTS IN USE',W/2,256,UIC.dim);
 uiEnd()}

/* ---------------- endless lantern ---------------- */
function chunkRows(s){const ls=s.trim().split('\n').map(x=>x.trim());while(ls.length<18)ls.unshift('');const w=Math.max(...ls.map(x=>x.length));return ls.map(x=>x.padEnd(w,'.'))}
function edgeSurf(rows,c){if(rows[17][c]!=='#')return -1;let r=17;while(r>0&&rows[r][c]==='#')r--;if(r<3)return -1;if(rows[r][c]!=='.'&&rows[r][c]!=='t'&&rows[r][c]!=='o')return -1;if(rows[r-1][c]==='#'||rows[r-2][c]==='#')return -1;return r}
function endlessPool(){const P=powers(),pool=[];LV.forEach((L,li)=>{const n=L.chunks.length,hi=li>=2?n-3:n-2;for(let k=1;k<=hi;k++){const raw=L.chunks[k];if(/[BD]/.test(raw))continue;if(raw.indexOf('~')>=0&&!P.flare)continue;if(/r/.test(raw)&&!P.hook)continue;
  const rows=chunkRows(raw).map(x=>x.replace(/[PEFGCi]/g,'.'));const w=rows[0].length,a=edgeSurf(rows,0),b=edgeSurf(rows,w-1);if(a<0||b<0)continue;pool.push({rows,a,b,li})}});return pool}
function flatRows(w,surf,marks){const rows=[];for(let r=0;r<18;r++){let s='';for(let c=0;c<w;c++)s+=r>surf?'#':(marks&&marks[r+','+c])||'.';rows.push(s)}return rows}
function connRows(a,b){const cols=[a];let s=a;while(s!==b){s+=Math.sign(b-s)*Math.min(2,Math.abs(b-s));cols.push(s)}cols.push(b);
 const rows=[];for(let r=0;r<18;r++){let t='';for(const sc of cols)t+=r>sc?'#':'.';rows.push(t)}return{rows,cols}}
function buildFloor(){const f=END.floor,rng=mulberry(dayNum()*131+f*7919),pool=endlessPool(),n=Math.min(2+f,7),parts=[],chests=[];let acc=0;
 const start=pool.length?pool[Math.floor(rng()*pool.length)].a:14;let cur=start;const add=rows=>{parts.push(rows.join('\n'));acc+=rows[0].length};
 add(flatRows(8,cur,{[cur+',2']:'P',[cur+',5']:'t'}));
 for(let i=0;i<n&&pool.length;i++){const ch=pool[Math.floor(rng()*pool.length)],cn=connRows(cur,ch.a);if(rng()<.55||i===n-1){const mid=Math.floor(cn.cols.length/2);chests.push([acc+mid,cn.cols[mid],f>=4&&rng()<.35?1:0])}add(cn.rows);add(ch.rows);cur=ch.b}
 add(connRows(cur,cur).rows);add(flatRows(9,cur,{[cur+',5']:'E',[cur+',2']:'t'}));
 const th=['grove','deep','spire','shore'][(f-1)%4];XLV.E={name:'THE ENDLESS LANTERN',sub:'DEPTH '+f,theme:th,hints:[],chunks:parts};CHESTS.E=chests}
function startEndless(){cmeta();END={floor:1,tok:0,swUsed:false,over:null,best0:META.endBest||0};buildFloor();stats={embers:0,total:0,deaths:0,time:0};loadLevel('E');endlessSetup(99)}
function endlessSetup(hp){const f=END.floor;PL.hp=Math.min(PL.maxHp,hp);PL.swUsed=END.swUsed;for(const e of WD.enemies){e.hp*=1+.12*(f-1);e.max=e.hp}
 if(f>(META.endBest||0))META.endBest=f;const dn=dayNum();if(!META.endDay||META.endDay.dn!==dn)META.endDay={dn,best:0};META.endDay.best=Math.max(META.endDay.best,f);
 for(const ch of CHARMS)if(ch.earn&&f>=ch.earn)grantCharm(ch.id);saveMeta()}
function endlessClear(){if(WD.cleared)return;WD.cleared=1;const f=END.floor,tok=Math.round((25+f*20+WD.got*2)*(hasC('tokenluck')?1.15:1));gainTokens(tok/(hasC('tokenluck')?1.15:1));END.tok+=tok;
 toast('DEPTH '+f+' CLEARED  +'+tok,'#ffd27a',2.4);sfx('portal');ringFx(PL.wx,PL.wy-14,'#bff7ff',40,.6,2);END.swUsed=!!PL.swUsed;const hp=PL.hp;
 transition(()=>{END.floor++;buildFloor();loadLevel('E');endlessSetup(hp+1)})}
function endlessDeadTick(p,dt){if(!END)return;if(p.deadT>1.3&&!END.over){END.over={t:0,depth:END.floor,best:END.floor>END.best0};saveMeta();sfx('fanfare')}
 if(END.over){END.over.t+=dt;if(END.over.t>1&&(actP('start')||actP('attack'))&&!fadeCb){sfx('select');transition(()=>{END=null;goCamp()})}}}
function renderEndless(){drawBG('deep',GT*5,0,GT);rc(ctx,0,0,W,H,'rgba(8,8,18,.7)');uiBegin();if(header('THE ENDLESS LANTERN')){uiExit();uiEnd();return}
 cmeta();const x=40,w=W-80;panel(x,30,w,206,'#15111d','#2e2840');
 txt(ctx,'A DESCENT THAT NEVER ENDS',x+12,40,'#bff7ff');
 wrap('EVERY CHAPTER, REMIXED INTO ONE LONG FALL. ONE LIFE. HEARTS CARRY OVER AND EACH DEPTH HEALS ONE. THE DEEPER YOU GET, THE MORE IT PAYS.',Math.floor((w-24)/4)).forEach((l,i)=>txs(ctx,l,x+12,52+i*8,'#a89aa8'));
 const dn=dayNum(),today=META.endDay&&META.endDay.dn===dn?META.endDay.best:0;
 const stat=(lab,v,yy,c)=>{txs(ctx,lab,x+12,yy,UIC.dim);txt(ctx,v,x+120,yy-1,c||'#fff2c8')};
 stat("TODAY'S DESCENT",'SEED '+(dn%10000),84);stat('BEST TODAY',today?'DEPTH '+today:'-',96);stat('BEST EVER',META.endBest?'DEPTH '+META.endBest:'-',108);
 txs(ctx,'REWARDS',x+12,124,UIC.gold);
 const rw=[['EACH DEPTH','25 + 20 PER DEPTH TOKENS'],['DEPTH 5','SECOND WIND CHARM'],['DEPTH 10','LUCKY TOKEN CHARM']];rw.forEach(([a,b],i)=>{txs(ctx,a,x+12,134+i*9,'#cfc2b8');txs(ctx,b,x+70,134+i*9,(i&&META.charmOwn[['','secondwind','tokenluck'][i]])?'#7fcf6a':'#968896')});
 txs(ctx,'CHARMS WORN',x+w/2+20,124,UIC.gold);if(!META.charms.length)txs(ctx,'NONE. VISIT THE SMITH.',x+w/2+20,134,'#6a5e6c');META.charms.forEach((id,i)=>{const ch=CHM[id];drawCharmIcon(x+w/2+20,132+i*13,ch);txs(ctx,ch.n,x+w/2+34,135+i*13,'#cfc2b8')});
 if(!powers().flare||!powers().hook)txs(ctx,'POWER-GATED ROOMS STAY OUT UNTIL YOU HAVE THE FLARE AND HOOK.',x+12,176,'#6a5e6c');
 if(sbtn('endgo',x+w/2-60,196,120,20,'BEGIN THE DESCENT',{col:'#9af0ff'})){sfx('select');auInit();transition(()=>startEndless())}
 uiEnd()}

/* ---------------- the keeper's camp ---------------- */
const CAMP_ST=[
 {k:'gate',c:4,n:'THE CHAPTERS',go:()=>{mode='chapters';chFocus=Math.min(savedCh(),LV.length-1);playSong('title')}},
 {k:'smith',c:12,n:'CHARM SMITH',go:()=>{mode='charms';charmMsg=null;playSong('locker')}},
 {k:'stall',c:28,n:'ITEM SHOP',go:()=>openShop()},
 {k:'mirror',c:34,n:'LOCKER',go:()=>openLocker()},
 {k:'well',c:39,n:'ENDLESS LANTERN',go:()=>{mode='endless';playSong('shop')}}];
function campLevel(){if(XLV.K)return;const rows=[];for(let r=0;r<18;r++){let s='';for(let c=0;c<44;c++){let ch='.';if(c===0||c===43)ch=r<15?'#':'#';else if(r>=15)ch='#';else if(r===14&&(c===9||c===25||c===31))ch='t';else if(r===14&&c===21)ch='P';s+=ch}rows.push(s)}XLV.K={name:"THE KEEPER'S CAMP",sub:'REST',theme:'grove',hints:[],chunks:[rows.join('\n')]};CHESTS.K=[]}
function npcLook(re){const it=ITEMS.find(i=>i.s==='outfit'&&re.test(i.id));return mkLook(Object.assign({},STOCK,it?{outfit:it.id}:{}))}
function goCamp(){campLevel();stats={embers:0,total:0,deaths:0,time:0};loadLevel('K');cardT=0;playSong('title');CAMP_RET=true;
 if(CAMP_AT){placePlayer(CAMP_AT,15*16);snapCam()}
 WD.npcs=[{c:13.6,re:/chef|smith|forge|paladin/},{c:29.6,re:/corsair|pirate|circus/},{c:40.6,re:/reaper|shadow|druid/}].map(n=>{const p=mkPlayer(n.c*16,240);p.look=npcLook(n.re);p.face=-1;return p});WD.fireT=0}
function uiExit(){if(CAMP_RET){transition(()=>goCamp())}else{mode='title';playSong('title')}}
function campNear(){if(!WD||WD.li!=='K'||PL.dead)return null;let best=null;for(const s of CAMP_ST){const x=s.c*16+8,d=Math.abs(PL.wx-x);if(d<20&&(!best||d<best.d))best={s,d,x}}return best}
function campUpdate(dt){if(!WD||WD.li!=='K')return;WD.fireT+=dt;for(const n of WD.npcs){n.face=PL.wx<n.wx?-1:1;n.anim='idle';n.x=n.wx-4;n.y=n.wy-18;rigUpdate(n,dt)}
 if(R()<dt*14)part({x:21*16+rr(-4,4),y:236,vx:rr(-8,8),vy:-rr(30,60),life:rr(.5,1.1),c:pick(['#ffd27a','#ff9a40','#ff6030']),add:true});
 const nr=campNear();if(nr&&actP('attack')&&!fadeCb){CAMP_AT=nr.x;sfx('select');const s=nr.s;transition(()=>{s.go()})}}
function campLights(L){if(!WD||WD.li!=='K')return;const fl=Math.sin(GT*9)*3+Math.sin(GT*23)*2;L.push({x:21*16+8,y:228,r:96+fl,c:'rgba(255,150,70,.24)'});
 L.push({x:4*16+8,y:212,r:46,c:'rgba(170,120,255,.2)'});L.push({x:12*16+8,y:226,r:40,c:'rgba(255,120,50,.18)'});L.push({x:39*16+8,y:222,r:52,c:'rgba(120,220,255,.2)'});L.push({x:28*16+8,y:214,r:36,c:'rgba(255,210,120,.14)'})}
function drawCamp(){if(!WD||WD.li!=='K')return;const fy=240,t=GT;
 /* gate: stone arch with a turning glow */
 {const x=4*16+8;rc(ctx,x-18,fy-46,8,46,'#3a3446');rc(ctx,x+10,fy-46,8,46,'#3a3446');rc(ctx,x-18,fy-50,36,8,'#4a4458');rc(ctx,x-18,fy-50,36,1,'#6a6478');rc(ctx,x-17,fy-46,1,46,'#4e4860');rc(ctx,x+11,fy-46,1,46,'#4e4860');
  for(let i=0;i<14;i++){const a=t*1.6+i*.45,rr2=4+(i%4)*3;px(ctx,x+Math.cos(a)*rr2,fy-24+Math.sin(a)*rr2*1.4,i%3?'#a07aff':'#e0d0ff')}rc(ctx,x-10,fy-42,20,1,'#2a2436')}
 /* smith: anvil and a rack of charms */
 {const x=12*16+8;rc(ctx,x-9,fy-9,18,3,'#4a4a56');rc(ctx,x-6,fy-6,12,2,'#3a3a44');rc(ctx,x-3,fy-4,6,4,'#2e2e38');rc(ctx,x-9,fy-9,18,1,'#7a7a88');rc(ctx,x+9,fy-8,3,2,'#4a4a56');
  rc(ctx,x-14,fy-34,28,2,'#5a3a22');rc(ctx,x-14,fy-34,2,34,'#4a2e1a');for(let i=0;i<4;i++){const ch=CHARMS[i*3],sw=Math.sin(t*2+i)*1;ln(ctx,x-8+i*6,fy-32,x-8+i*6+sw,fy-26,'#8a7a60');drawCharmIcon(x-12+i*6+sw,fy-27,ch)}
  rc(ctx,x-24,fy-8,8,8,'#2a1a14');rc(ctx,x-23,fy-6,6,4,Math.sin(t*7)>0?'#ff7a30':'#ffb050')}
 /* campfire */
 {const x=21*16+8;rc(ctx,x-9,fy-3,18,3,'#4a2e1a');rc(ctx,x-7,fy-5,14,2,'#6a4026');for(const[a,b]of[[-11,-2],[9,-2],[-6,-1],[5,-1]])rc(ctx,x+a,fy+b,3,2,'#5a5a66');
  for(let i=0;i<5;i++){const h=10+Math.sin(t*9+i*1.7)*3+(i===2?5:0),xx=x-5+i*2.5;for(let k=0;k<h;k++){const q=k/h;rc(ctx,Math.round(xx+Math.sin(t*11+k*.6+i)*q*1.5),fy-5-k,2,1,q<.3?'#fff2c8':q<.6?'#ffb040':'#ff5a20')}}}
 /* item stall: awning, crates, a token sign */
 {const x=28*16+8;rc(ctx,x-20,fy-38,40,2,'#3a2416');for(let i=0;i<5;i++){rc(ctx,x-20+i*8,fy-36,8,7,i%2?'#e8dcc8':'#c84a4a');rc(ctx,x-20+i*8,fy-30,8,1,shd(i%2?'#e8dcc8':'#c84a4a',.7))}
  rc(ctx,x-19,fy-36,2,36,'#4a2e1a');rc(ctx,x+17,fy-36,2,36,'#4a2e1a');rc(ctx,x-14,fy-12,28,12,'#6a4026');rc(ctx,x-14,fy-12,28,1,'#8a5a34');drawTokenIcon(ctx,x-4,fy-9);drawTokenIcon(ctx,x+3,fy-9)}
 /* locker: a tall wardrobe with a mirror */
 {const x=34*16+8;rc(ctx,x-12,fy-40,24,40,'#3a2416');rc(ctx,x-11,fy-39,22,38,'#5a3a22');rc(ctx,x-11,fy-39,22,1,'#7a5232');rc(ctx,x,fy-38,1,36,'#3a2416');rc(ctx,x-8,fy-34,6,14,'#9ab8c8');rc(ctx,x-8,fy-34,6,1,'#d8f0ff');px(ctx,x-6,fy-30,'#ffffff');px(ctx,x-2,fy-18,'#d8b070');px(ctx,x+2,fy-18,'#d8b070')}
 /* well: stone ring with a cold light rising */
 {const x=39*16+8;rc(ctx,x-12,fy-12,24,12,'#4a4a5a');rc(ctx,x-12,fy-12,24,1,'#7a7a8e');for(let i=0;i<3;i++)rc(ctx,x-12+i*8,fy-7,7,1,'#3a3a48');rc(ctx,x-10,fy-30,2,18,'#4a2e1a');rc(ctx,x+8,fy-30,2,18,'#4a2e1a');rc(ctx,x-11,fy-31,22,2,'#5a3a22');
  ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<10;i++){const k=(t*.5+i/10)%1;ctx.globalAlpha=(1-k)*.6;px(ctx,x-6+(i*5)%12,fy-12-k*34,'#9af0ff')}ctx.restore();ctx.globalAlpha=1}
 for(const n of WD.npcs)drawPlayer(n);
 const nr=campNear();for(const s of CAMP_ST){const x=s.c*16+8,near=nr&&nr.s===s;txsC(ctx,s.n,x,fy-62,near?'#fff2c8':'rgba(220,200,180,.42)');
  if(near){const b=Math.round(Math.sin(t*5));txsC(ctx,'X / CLICK',x,fy-54+b,'#ffd27a')}}}
function campHUD(){tokenBox(W-101,4);txs(ctx,'THE KEEPER\'S CAMP',8,8,'#d8b070');txs(ctx,'WALK TO A STATION.  X OR CLICK TO USE IT.',8,H-10,'rgba(220,200,180,.55)')}
function xHUD(){if(!WD||WD.li!=='E'||!END)return;const s='DEPTH '+END.floor;txtC(ctx,s,W/2,7,'#bff7ff',1,'#140c18');
 if(END.over){const o=END.over,a=Math.min(1,o.t*3);ctx.globalAlpha=a;const bw=220,bx=(W-bw)>>1,by=70;panel(bx,by,bw,104,'rgba(12,9,20,.94)','#3a3450');
  txtC(ctx,'THE LANTERN GUTTERS',W/2,by+10,'#fff2c8');txsC(ctx,'YOU FELL AT DEPTH '+o.depth,W/2,by+26,'#bff7ff');txsC(ctx,'TOKENS EARNED  +'+END.tok.toLocaleString('en-US'),W/2,by+40,'#ffe070');
  txsC(ctx,o.best?'A NEW DEEPEST DESCENT':'BEST  DEPTH '+(META.endBest||0),W/2,by+54,o.best?'#7fcf6a':UIC.dim);if(o.t>1)txsC(ctx,'Z OR CLICK TO RETURN TO CAMP',W/2,by+80,Math.sin(GT*4)>0?'#ffd27a':'#a08050');ctx.globalAlpha=1}}
"""


def apply(rep):
    rep("\nlet hudTok=0;", "\n" + CAMP_JS + "\nlet hudTok=0;", 'camp block')
    # synthetic levels
    rep("function parseLevel(li){\n const L=LV[li];", "function parseLevel(li){\n const L=typeof li==='string'?XLV[li]:LV[li];", 'parse synthetic levels')
    # charms into the player
    rep("PL=mkPlayer(WD.start.x,WD.start.y);PL.hp=PL.maxHp;", "PL=mkPlayer(WD.start.x,WD.start.y);applyCharms(PL);PL.hp=PL.maxHp;", 'charms on load')
    rep("else if(p.air>0){p.air--;p.vy=-DJUMP;", "else if(p.air>0){p.air--;p.vy=-DJUMP*(hasC('springheel')?1.17:1);", 'springheel')
    rep("p.dashT=DASHT;p.canDash=false;p.dashCD=.32;", "p.dashT=DASHT*(hasC('swiftwick')?1.3:1);p.canDash=false;p.dashCD=hasC('swiftwick')?.18:.32;", 'swiftwick')
    rep("p.mana=Math.min(p.maxMana,p.mana+dt*.16);", "p.mana=Math.min(p.maxMana,p.mana+dt*(hasC('quickcast')?.32:.16));", 'quickcast')
    rep("damageEnemy(e,p.combo===3?2:1,p.combo===4?0:kx,1)", "damageEnemy(e,(p.combo===3?2:1)*(hasC('brightblade')?1.5:1),p.combo===4?0:kx,1)", 'brightblade enemies')
    rep("p.hitSet.add(bo);damageBoss(p.combo===3?2:1)", "p.hitSet.add(bo);damageBoss((p.combo===3?2:1)*(hasC('brightblade')?1.5:1))", 'brightblade boss')
    rep("function pogo(){const p=PL;", "function pogo(){const p=PL;if(hasC('pogomend')){p.pogoN=(p.pogoN||0)+1;if(p.pogoN%4===0&&p.hp<p.maxHp){p.hp++;p.hpBump=.45;sparks(p.wx,p.y+6,8,'#7fe07a')}}", 'pogomend')
    rep("if(it.k==='ember'){if(d<40&&!p.dead)it.mag=true;", "if(it.k==='ember'){if(d<(hasC('magnet')?120:40)&&!p.dead)it.mag=true;", 'magnet')
    rep("if(d>HOOK_R||d<10||dy>30)continue;", "if(d>HOOK_R*(hasC('longchain')?1.4:1)||d<10||dy>30)continue;", 'longchain')
    rep("function flareR(q){return FLARE_R*", "function flareR(q){return (hasC('deepflare')?1.35:1)*FLARE_R*", 'deepflare radius')
    rep("function gainTokens(n){n=Math.round(n);", "function gainTokens(n){n=Math.round(n*(hasC('tokenluck')?1.15:1));", 'tokenluck')
    rep(" p.hp-=d;p.hpBump=.45;p.inv=1.1;", " if(reset&&hasC('thornskin')&&!p.thornUsed){p.thornUsed=1;d=0;toast('THORNSKIN','#c8b090',1.4)}p.hp-=d;p.hpBump=.45;p.inv=1.1;", 'thornskin')
    rep(" if(p.hp<=0){die();return}\n if(reset){p.warp=.55;",
        " if(p.hp<=0){if(hasC('secondwind')&&!p.swUsed){p.swUsed=true;p.hp=1;p.inv=2;flash('#ffd27a',.45);toast('SECOND WIND','#ffd27a',2.2)}else{die();return}}\n if(reset){p.warp=.55;", 'secondwind')
    rep("function respawn(){const p=PL,cp=WD.cp||WD.start;", "function respawn(){const p=PL,cp=WD.cp||WD.start;p.thornUsed=0;", 'thornskin resets per life')
    # endless: exit, death, hud
    rep("function startWin(){const p=PL;if(WD.win)return;", "function startWin(){const p=PL;if(WD.win)return;if(WD.li==='E'){endlessClear();return}", 'endless exit')
    rep("if(p.dead){p.deadT+=dt;if(p.deadT>1.5&&!fadeCb)transition(respawn);return}", "if(p.dead){p.deadT+=dt;if(WD.li==='E'){endlessDeadTick(p,dt);return}if(p.deadT>1.5&&!fadeCb)transition(respawn);return}", 'endless death')
    rep("function drawHUD(){const p=PL;", "function drawHUD(){const p=PL;if(WD.li==='K'){campHUD();return}", 'camp hud')
    rep("drawPowersHUD();const bm=", "drawPowersHUD();xHUD();const bm=", 'endless hud')
    # camp world hooks
    rep("updatePlayer(sdt);ch4Update(sdt);", "updatePlayer(sdt);ch4Update(sdt);campUpdate(sdt);", 'camp update')
    rep("ch4Lights(L);for(const f of flies)", "ch4Lights(L);campLights(L);for(const f of flies)", 'camp lights')
    rep("drawRelics();drawChests();", "drawRelics();drawCamp();drawChests();", 'camp draw')
    # screens
    rep("if(mode==='shop'||mode==='locker'){if(!fadeCb)uiStep();", "if(mode==='shop'||mode==='locker'||mode==='charms'||mode==='endless'){if(!fadeCb)uiStep();", 'ui modes step')
    rep(" if(mode==='locker'){renderLocker();drawFade();return}", " if(mode==='locker'){renderLocker();drawFade();return}\n if(mode==='charms'){renderCharms();drawFade();return}\n if(mode==='endless'){renderEndless();drawFade();return}", 'ui modes render')
    # menu routing: PLAY goes to camp; back buttons return there
    rep("if(i===0){mode='chapters';chFocus=Math.min(savedCh(),LV.length-1)}else if(i===1)openShop();else openLocker()",
        "if(i===0){auInit();transition(()=>{CAMP_AT=null;goCamp()})}else{CAMP_RET=false;if(i===1)openShop();else openLocker()}", 'menu play to camp')
    rep("if(pbtn('chback',W/2-40,236,80,16,'BACK',{snd:'back'})||UI.back){if(UI.back)sfx('back');mode='title'}",
        "if(pbtn('chback',W/2-40,236,80,16,'BACK',{snd:'back'})||UI.back){if(UI.back)sfx('back');uiExit()}", 'chapters back')
    # after a chapter clear, return to camp (first clear of Thornspire still shows the ending)
    rep("transition(()=>{if(WD.li+1<LV.length&&WD.li!==2)loadLevel(WD.li+1);else{mode='end';endT=0;TP=null;playSong('title')}})",
        "transition(()=>{if(WD.li===2&&META.clear[2]===1){mode='end';endT=0;TP=null;playSong('title')}else{CAMP_AT=4*16+8;goCamp()}})", 'win returns to camp')
