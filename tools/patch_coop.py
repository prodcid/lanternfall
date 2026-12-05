# CO-OP LOBBY: peer-to-peer online play for up to 4 (host + 3), no game server.
#  PeerJS's free public broker only introduces the players (lobby code -> peer id); all game traffic is WebRTC P2P.
#  Host-authoritative: the host simulates enemies, bosses and enemy shots and streams snapshots;
#  guests mirror them, send their hits to the host, and follow the host between levels (chapters, endless, gale, camp).
#  Everyone keeps their own loot/chests/tokens. Press O for the lobby panel.

COOP_JS = r"""
/* ============================== CO-OP LOBBY (tools/patch_coop.py) ============================== */
const NET={on:false,role:null,peer:null,conns:[],host:null,code:'',peers:{},sendT:0,snapT:0,nid:1,applying:false,name:'',lib:null};
const PLP={bolt:1,flare:1};
function netLib(){if(window.Peer)return Promise.resolve();if(NET.lib)return NET.lib;
 const srcs=['https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js','https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js'];
 return NET.lib=new Promise((res,rej)=>{let i=0;(function next(){if(i>=srcs.length){NET.lib=null;return rej(new Error('could not load PeerJS'))}const s=document.createElement('script');s.src=srcs[i++];s.onload=()=>res();s.onerror=next;document.head.appendChild(s)})()})}
function netSend(o,except){if(!o.from)o.from=NET.peer&&NET.peer.id;for(const c of NET.conns)if(c.open&&c!==except)try{c.send(o)}catch(e){}}
function prim(o){const r={};for(const k in o){const v=o[k];if(k[0]==='_')continue;const t=typeof v;if(t==='number')r[k]=Math.round(v*100)/100;else if(t==='string'||t==='boolean')r[k]=v}return r}
function netStatus(t,c){const el=document.getElementById('coopSt');if(el){el.textContent=t;el.style.color=c||'#a8885a'}coopList()}
function netCode(){const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';let s='';for(let i=0;i<4;i++)s+=A[Math.floor(Math.random()*A.length)];return s}
function myHi(){return{t:'hi',name:NET.name||'WREN',eq:META.eq}}

function netHost(){netLeave(true);netStatus('Opening a lobby...');netLib().then(()=>{const code=netCode(),peer=new Peer('lanternfall-'+code,{debug:0});NET.peer=peer;
 peer.on('open',()=>{NET.on=true;NET.role='host';NET.code=code;netStatus('LOBBY '+code+'  -  give this code to your mates','#ffd27a');toast('LOBBY '+code,'#ffd27a',3)});
 peer.on('connection',c=>{if(NET.conns.length>=3){c.on('open',()=>{c.send({t:'full'});setTimeout(()=>c.close(),300)});return}netWire(c)});
 peer.on('error',e=>{if(e.type==='unavailable-id'){netHost();return}netStatus('Error: '+e.type,'#ff8a8a')})}).catch(e=>netStatus(e.message,'#ff8a8a'))}
function netJoin(code){code=(code||'').trim().toUpperCase();if(code.length!==4){netStatus('Enter the 4-letter lobby code','#ff8a8a');return}
 netLeave(true);netStatus('Joining '+code+'...');netLib().then(()=>{const peer=new Peer({debug:0});NET.peer=peer;
 peer.on('open',()=>{const c=peer.connect('lanternfall-'+code,{serialization:'json'});NET.code=code;netWire(c);
  setTimeout(()=>{if(!NET.on&&NET.peer===peer)netStatus('No lobby '+code+' answered. Check the code and that the host is still open.','#ff8a8a')},9000)});
 peer.on('error',e=>netStatus(e.type==='peer-unavailable'?'No lobby with code '+code:'Error: '+e.type,'#ff8a8a'))}).catch(e=>netStatus(e.message,'#ff8a8a'))}
function netWire(c){c.on('open',()=>{NET.conns.push(c);if(!NET.on){NET.on=true;NET.role='guest';NET.host=c;netStatus('IN LOBBY '+NET.code+'  -  the host picks where you go','#7affd0');toast('JOINED LOBBY '+NET.code,'#7affd0',3)}
  c.send(myHi());if(NET.role==='host'){for(const id in NET.peers){const q=NET.peers[id];c.send({t:'hi',from:id,name:q.name,eq:q.eq})}if(WD)c.send({t:'load',li:WD.li,fl:typeof END!=='undefined'&&END?END.floor:0,from:NET.peer.id})}});
 c.on('data',d=>netRecv(d,c));
 c.on('close',()=>{NET.conns=NET.conns.filter(x=>x!==c);const id=c.peer;if(NET.peers[id]){toast(NET.peers[id].name+' LEFT','#c8a0a0',2);delete NET.peers[id]}
  if(NET.role==='host')netSend({t:'bye',id});else if(c===NET.host){toast('THE HOST CLOSED THE LOBBY','#c8a0a0',3);netLeave()}coopList()})}
function netLeave(quiet){try{NET.peer&&NET.peer.destroy()}catch(e){}NET.peer=null;NET.conns=[];NET.host=null;NET.on=false;NET.role=null;NET.peers={};if(!quiet)netStatus('Not connected')}

function peerOf(id){let q=NET.peers[id];if(!q){q=NET.peers[id]={name:'MATE',eq:null,li:null,tx:0,ty:0,p:null,last:0};}return q}
function netRecv(d,c){if(!d||!d.t)return;const relay=NET.role==='host'&&(d.t==='hi'||d.t==='p'),id=d.from||c.peer;if(relay)netSend(d,c);if(id===(NET.peer&&NET.peer.id))return;
 switch(d.t){
 case'full':netStatus('That lobby is full (4 players)','#ff8a8a');netLeave(true);break;
 case'hi':{const q=peerOf(id);q.name=String(d.name||'MATE').slice(0,12).toUpperCase();q.eq=d.eq;q.p=null;toast(q.name+' IS HERE','#7affd0',2);coopList();break}
 case'bye':delete NET.peers[d.id];break;
 case'p':{const q=peerOf(id);q.li=d.li;q.tx=d.x;q.ty=d.y;q.f=d.f;q.a=d.a;q.at=d.at;q.c=d.c;q.dead=d.dead;q.last=GT;break}
 case'load':if(NET.role==='guest')netFollow(d.li,d.fl);break;
 case's':if(NET.role==='guest')netApply(d);break;
 case'he':if(NET.role==='host'&&WD){const e=WD.enemies.find(x=>x.nid===d.n);if(e&&!e.dead)damageEnemy(e,d.d,d.kx,d.m)}break;
 case'hb':if(NET.role==='host'&&WD&&WD.boss&&!['dormant','intro','dead','gone'].includes(WD.boss.st))damageBoss(d.d);break;
 case'win':if(WD&&WD.li===d.li&&!WD.win&&mode==='play'){NET.applying=true;startWin();NET.applying=false}break}}

/* guests follow the host between levels */
function netFollow(li,fl){if(WD&&WD.li===li&&mode==='play'&&!(li==='E'&&END&&END.floor!==fl))return;
 transition(()=>{NET.applying=true;try{if(li==='K')goCamp();else if(li==='G')startGale();else if(li==='E'){END={floor:fl||1,tok:0,swUsed:false,over:null,best0:META.endBest||0};buildFloor();stats={embers:0,total:0,deaths:0,time:0};loadLevel('E');endlessSetup(99)}else startGame(li)}finally{NET.applying=false}})}
{const o=loadLevel;loadLevel=function(i){o(i);if(NET.on&&NET.role==='host'&&!NET.applying)netSend({t:'load',li:i,fl:typeof END!=='undefined'&&END?END.floor:0})}}
{const o=startWin;startWin=function(){if(NET.on&&!NET.applying&&WD&&!WD.win){if(NET.role==='guest'&&WD.li==='E'){if(!WD.waitT||GT-WD.waitT>2){WD.waitT=GT;netSend({t:'win',li:WD.li});toast('THE HOST TAKES YOU DOWN','#7affd0',1.5)}return}netSend({t:'win',li:WD.li})}return o()}}

/* host: snapshots of the world near any player */
function netSnap(){const xs=[PL.wx];for(const id in NET.peers){const q=NET.peers[id];if(q.li===WD.li)xs.push(q.tx)}const near=x=>xs.some(v=>Math.abs(v-x)<760);
 const en=[];for(const e of WD.enemies){if(e.nid==null)e.nid=NET.nid++;if(!e.gone&&near(e.x))en.push(prim(e))}
 const pj=[];for(const q of WD.projs)if(!PLP[q.k]&&near(q.x))pj.push(prim(q));
 netSend({t:'s',li:WD.li,en,pj,b:WD.boss?prim(WD.boss):null})}
/* guest: mirror the host's world */
function netApply(s){if(!WD||mode!=='play'||s.li!==WD.li)return;
 const map=new Map();for(const e of WD.enemies)if(e.nid!=null)map.set(e.nid,e);
 WD.enemies=s.en.map(d=>{let e=map.get(d.nid);if(!e){e=mkEnemy(d.k,d.x+(d.w||12)/2,d.y+(d.h||12));if(typeof galeInit==='function'&&GAI[d.k])galeInit(e)}Object.assign(e,d);return e});
 const b=WD.boss;if(b&&s.b){const lt=b.litT||0,ls=b.st;if(s.b.st==='gone'&&ls!=='gone'){Object.assign(b,s.b,{st:'dead',t:0})}else if(ls==='gone'){}else Object.assign(b,s.b);if(lt>(b.litT||0))b.litT=lt}
 WD.projs=WD.projs.filter(q=>PLP[q.k]).concat(s.pj.map(q=>Object.assign({_net:1},q)))}
function netGuestClean(){if(NET.on&&NET.role==='guest'&&WD)WD.projs=WD.projs.filter(q=>PLP[q.k]||q._net)}
{const o=updateEnemies;updateEnemies=function(dt){o(dt);netGuestClean()}}
{const o=damageEnemy;damageEnemy=function(e,d,kx,mel){if(NET.on&&NET.role==='guest'&&e&&e.nid!=null){if(e.dead||ch4Block(e,kx,mel))return;e.flash=.13;hitSnd();netSend({t:'he',n:e.nid,d,kx:kx||0,m:mel?1:0});return}return o(e,d,kx,mel)}}
{const o=damageBoss;damageBoss=function(d){const b=WD.boss;if(NET.on&&NET.role==='guest'&&b){b.flash=.13;hitstop=.04;hitFx(b.x+b.w/2,b.y+20);hitSnd();netSend({t:'hb',d});return}return o(d)}}
{const o=resetBoss;resetBoss=function(){if(NET.on&&NET.role==='guest')return;return o()}}
{const o=closeGate;closeGate=function(b){const had=b.gateCells||[];o(b);if(had.length)b.gateCells=[...new Set(had.concat(b.gateCells))]}}
if(typeof gauntTick==='function'){const o=gauntTick;gauntTick=function(dt){if(NET.on&&NET.role==='guest')return;return o(dt)}}

/* every tick: send my state, move my mates */
{const o=step;step=function(dt){o(dt);if(!NET.on||!WD)return;
 NET.sendT-=dt;if(NET.sendT<=0&&PL){NET.sendT=1/15;netSend({t:'p',li:WD.li,x:Math.round(PL.wx*10)/10,y:Math.round(PL.wy*10)/10,f:PL.face,a:PL.anim,at:Math.round((PL.atkT||0)*100)/100,c:PL.combo||0,dead:!!(PL.dead||PL.dissolved)})}
 if(NET.role==='host'&&mode==='play'){NET.snapT-=dt;if(NET.snapT<=0){NET.snapT=1/12;netSnap()}}
 if(mode==='play'){netGuestClean();for(const id in NET.peers){const q=NET.peers[id];if(q.li!==WD.li){q.p=null;continue}
  if(!q.p){q.p=mkPlayer(q.tx,q.ty);if(q.eq)try{q.p.look=mkLook(Object.assign({},STOCK,q.eq))}catch(e){}q.p.wx=q.tx;q.p.wy=q.ty;for(const ch of[q.p.cloak,q.p.scarf,q.p.hood])for(const pt of ch){pt.x=pt.px=q.tx;pt.y=pt.py=q.ty-14}}
  const p=q.p,k=Math.min(1,dt*14);p.wx+=(q.tx-p.wx)*k;p.wy+=(q.ty-p.wy)*k;p.x=p.wx-4;p.y=p.wy-18;p.face=q.f||1;p.anim=q.a||'idle';p.atkT=q.at||0;p.combo=q.c||0;p.ground=p.anim!=='jump'&&p.anim!=='fall';p.dissolved=!!q.dead;rigUpdate(p,dt)}}}}
{const o=drawCamp;drawCamp=function(){o();if(!NET.on||mode!=='play'||!WD)return;for(const id in NET.peers){const q=NET.peers[id];if(!q.p||q.li!==WD.li||q.dead)continue;drawPlayer(q.p);txsC(ctx,q.name,Math.round(q.p.wx),Math.round(q.p.wy-34),'#7affd0')}}}
{const o=gatherLights;gatherLights=function(){const L=o();if(NET.on&&WD)for(const id in NET.peers){const q=NET.peers[id];if(q.p&&q.li===WD.li&&!q.dead)L.push({x:q.p.wx,y:q.p.wy-14,r:70,c:'rgba(255,210,140,.16)'})}return L}}

/* ---------------- the lobby panel (O) ---------------- */
function coopList(){const el=document.getElementById('coopList');if(!el)return;const names=[(NET.name||'WREN')+(NET.role==='host'?'  (HOST)':NET.on?'  (YOU)':'')];for(const id in NET.peers)names.push(NET.peers[id].name);el.textContent=NET.on?'PLAYERS: '+names.join(',  '):''}
function coopPanel(){let P=document.getElementById('coop');if(P){P.style.display=P.style.display==='none'?'flex':'none';return}
 P=document.createElement('div');P.id='coop';
 P.innerHTML='<style>#coop{position:fixed;right:16px;top:16px;z-index:50;width:300px;background:#140e1c;border:2px solid #3a2a40;color:#fff2c8;font:600 12px/1.5 ui-monospace,Consolas,monospace;padding:14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 0 40px rgba(0,0,0,.6)}#coop b{letter-spacing:.3em;color:#ffd27a}#coop input{background:#0a0710;border:1px solid #3a2a40;color:#fff2c8;font:inherit;padding:6px;text-transform:uppercase}#coop button{background:#ffd27a;color:#2a1408;border:0;padding:8px;font:inherit;font-weight:800;letter-spacing:.1em;cursor:pointer}#coop button.g{background:transparent;color:#a8885a;border:1px solid #3a2a40}#coop .row{display:flex;gap:6px}#coop .row>*{flex:1}#coop .dim{color:#6a5a60;font-size:11px}</style>'+
 '<b>CO-OP</b><input id="coopName" maxlength="12" placeholder="YOUR NAME"><button id="coopHost">HOST A LOBBY</button><div class="row"><input id="coopCode" maxlength="4" placeholder="CODE"><button id="coopJoin">JOIN</button></div>'+
 '<div id="coopSt">Not connected</div><div id="coopList"></div><button class="g" id="coopLeave">LEAVE LOBBY</button><div class="dim">Up to 4 players. The host picks the chapter or mode and everyone follows. Each player keeps their own loot. O closes this.</div>';
 document.body.appendChild(P);
 for(const i of P.querySelectorAll('input'))i.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'&&i.id==='coopCode')netJoin(i.value)});
 const nm=document.getElementById('coopName');try{nm.value=localStorage.getItem('lanternfall_coop_name')||''}catch(e){}NET.name=nm.value.toUpperCase();
 nm.addEventListener('input',()=>{NET.name=nm.value.toUpperCase();try{localStorage.setItem('lanternfall_coop_name',nm.value)}catch(e){}});
 document.getElementById('coopHost').onclick=()=>netHost();document.getElementById('coopJoin').onclick=()=>netJoin(document.getElementById('coopCode').value);
 document.getElementById('coopLeave').onclick=()=>{netLeave();toast('LEFT THE LOBBY','#c8a0a0',1.5)};coopList()}
addEventListener('keydown',e=>{if(e.code==='KeyO'&&!(e.target&&e.target.tagName==='INPUT'))coopPanel()});
"""


def apply(rep):
    rep("\nlet hudTok=0;", "\n" + COOP_JS + "\nlet hudTok=0;", 'coop block')
