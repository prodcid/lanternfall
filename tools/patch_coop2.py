# CO-OP SYNC: the shared-world pass on top of patch_coop.
#  - flares + spell bolts appear for everyone (flares light hidden platforms for all; remote bolts are visual only)
#  - dying while a mate is alive revives you beside them; the boss, gauntlet and storms keep going.
#    Only a full party wipe resets the room. Endless runs continue while anyone stands.
#  - planted lanterns are shared: anyone's lantern powers sockets, doors and the Storm Engine's grounding
#  - gauntlets trigger off any player; walls, waves and the reward chest are host-driven and mirrored
#  - crumbling platforms crumble for everyone

SYNC_JS = r"""
/* ============================== CO-OP SYNC (tools/patch_coop2.py) ============================== */
const CS={myPlantT:0,plantSig:'',ga:[]};
function coopMates(){const r=[];if(!NET.on||!WD)return r;for(const id in NET.peers){const q=NET.peers[id];if(q.li===WD.li&&q.last&&GT-q.last<6)r.push(q)}return r}
function coopAlive(){return coopMates().find(q=>!q.dead)}
/* --- shared lantern sockets --- */
function sockIdx(k){return k?(WD.socks||[]).indexOf(k):-1}
function sockPowered(k){if(!k)return false;if(WD.planted&&WD.planted.sock===k)return true;const i=sockIdx(k);return coopMates().some(q=>q.plant&&q.plant.s===i)}
function coopSock(){let best=WD.planted&&WD.planted.sock?WD.planted.sock:null,bt=best?CS.myPlantT:-1;
 for(const q of coopMates())if(q.plant&&q.plant.s>=0&&q.plant.t>bt){const k=(WD.socks||[])[q.plant.s];if(k){best=k;bt=q.plant.t}}return best}

/* --- revive beside a living mate instead of resetting the room --- */
{const o=respawn;respawn=function(){const m=coopAlive();if(!m)return o();const p=PL;
 p.thornUsed=0;p.dead=false;p.dissolved=false;p.hp=p.maxHp;p.mana=p.maxMana;p.inv=2;p.hurtT=0;p.dashT=0;p.atkT=0;p.warp=0;
 placePlayer(m.tx,m.ty);snapCam();toast('BACK WITH '+m.name,'#7affd0',1.6);ringFx(m.tx,m.ty-9,'#7affd0',24,.5,1)}}
{const o=endlessDeadTick;endlessDeadTick=function(p,dt){if(coopAlive()){if(p.deadT>1.5&&!fadeCb)transition(respawn);return}return o(p,dt)}}

/* --- gauntlets: the host lets any player trigger them, guests mirror walls + reward --- */
if(typeof gauntTick==='function'){const o=gauntTick;gauntTick=function(dt){
 if(NET.on&&NET.role==='host'&&WD&&WD.gaunt&&WD.gaunt.some(g=>g.st==='idle')){const me=PL;
  for(const q of coopMates()){if(q.dead)continue;PL={wx:q.tx,y:q.ty-18,dead:false};try{o(0)}finally{PL=me}}}
 return o(dt)}}
function gaGuest(i,st){const g=WD&&WD.gaunt&&WD.gaunt[i];if(!g||g.st===st)return;
 if(st==='on'){g.cells=[];for(const c of g.gates)for(let r=g.r0;r<=g.r1;r++){const k=r*WD.w+c;if(WD.grid[k]===0){WD.grid[k]=1;g.cells.push(k)}}shake(3);sfx('roar');toast('GAUNTLET','#ff9a7a',2)}
 else{for(const k of g.cells||[])WD.grid[k]=0;g.cells=[];
  if(st==='done'){const[c,r]=g.reward,ch=mkChest(c*16+8,(r+1)*16,1);ch.fall=1;ch.fy=(r+1)*16;ch.y=ch.fy-120;WD.chests.push(ch);sfx('relic');toast('GAUNTLET CLEAR','#fff2c8',2.5)}}
 g.st=st}

/* --- per tick: announce my new flares/bolts, my lantern, crumbles I set off, gauntlet changes --- */
{const o=step;step=function(dt){o(dt);if(!NET.on||!WD||mode!=='play')return;
 for(const q of WD.projs)if(PLP[q.k]&&!q._net&&!q._sent){q._sent=1;netSend({t:'fx',li:WD.li,k:q.k,x:Math.round(q.x),y:Math.round(q.y),vx:Math.round(q.vx),vy:Math.round(q.vy||0),life:q.life,bc:q.bc?1:0})}
 const P=WD.planted,sig=P?sockIdx(P.sock)+','+Math.round(P.x)+','+Math.round(P.y):'';
 if(sig!==CS.plantSig){CS.plantSig=sig;if(P)CS.myPlantT=GT;netSend({t:'pl',li:WD.li,s:P?sockIdx(P.sock):-2,x:P?Math.round(P.x):0,y:P?Math.round(P.y):0})}
 if(WD.crumbles)for(const[i,k]of WD.crumbles){if(k.st===1&&!k._net&&!k._sent){k._sent=1;netSend({t:'cr',li:WD.li,i})}if(k.st===0)k._sent=k._net=0}
 if(NET.role==='host'&&WD.gaunt)WD.gaunt.forEach((g,i)=>{if(CS.ga[i]!==g.st){CS.ga[i]=g.st;netSend({t:'ga',li:WD.li,i,st:g.st})}})}}
{const o=loadLevel;loadLevel=function(i){CS.ga=[];CS.plantSig='';return o(i)}}

/* --- skins: re-announce my outfit whenever it changes (equip, loadouts, wipes) --- */
CS.eqSig='';setInterval(()=>{if(!NET.on)return;const s=JSON.stringify(META.eq);if(s!==CS.eqSig){const first=!CS.eqSig;CS.eqSig=s;if(!first)netSend({t:'eq',eq:META.eq})}},500);
{const o=netRecv;netRecv=function(d,c){if(d&&d.t==='hi')CS.eqSig=JSON.stringify(META.eq);if(!d||d.t!=='eq')return o(d,c);if(NET.role==='host')netSend(d,c);const id=d.from||c.peer;if(id===(NET.peer&&NET.peer.id))return;
 const q=peerOf(id);q.eq=d.eq;if(q.p)try{q.p.look=mkLook(Object.assign({},STOCK,d.eq))}catch(e){}}}
{const o=netRecv;netRecv=function(d,c){const T=d&&d.t;if(T!=='fx'&&T!=='pl'&&T!=='cr'&&T!=='ga')return o(d,c);
 if(NET.role==='host'&&T!=='ga')netSend(d,c);const id=d.from||c.peer;if(id===(NET.peer&&NET.peer.id))return;
 if(T==='pl'){const q=peerOf(id);q.plant=d.s===-2?null:{s:d.s,x:d.x,y:d.y,li:d.li,t:GT};return}
 if(!WD||d.li!==WD.li)return;
 if(T==='fx'){const q=NET.peers[id],pj={k:d.k,x:d.x,y:d.y,vx:d.vx,vy:d.vy,life:d.life||1.3,t:0,_net:1,bc:d.bc};if(d.k==='flare')pj.stuck=false;else if(q&&q.p&&q.p.look&&q.p.look.spell)pj.sp=q.p.look.spell;WD.projs.push(pj)}
 else if(T==='cr'){const k=WD.crumbles&&WD.crumbles.get(d.i);if(k&&k.st===0){k.st=1;k.t=.45;k._net=1;sfx('rattle')}}
 else if(T==='ga'&&NET.role==='guest')gaGuest(d.i,d.st)}}

/* mates' planted lanterns: drawn + lit */
{const o=drawCamp;drawCamp=function(){o();if(!NET.on||mode!=='play'||!WD)return;for(const q of coopMates()){const P=q.plant;if(!P)continue;const x=P.x,y=P.y,f=Math.floor(GT*8)%2;
 rc(ctx,x-1,y-18,2,4,'#5a4a3a');rc(ctx,x-3,y-14,6,8,'#3a2c24');rc(ctx,x-2,y-13,4,6,f?'#ffd27a':'#ffe9a8');rc(ctx,x-3,y-6,6,1,'#5a4a3a')}}}
{const o=gatherLights;gatherLights=function(){const L=o();for(const q of coopMates())if(q.plant)L.push({x:q.plant.x,y:q.plant.y-10,r:q.plant.s>=0?90:64,c:'rgba(255,200,110,.2)'});return L}}
"""


def apply(rep):
    rep("function doorPowered(d){return!!(WD.planted&&d.sock&&WD.planted.sock===d.sock)}",
        "function doorPowered(d){return!!(d.sock&&sockPowered(d.sock))}", 'coop: shared door sockets')
    rep("k.on=approach(k.on,WD.planted&&WD.planted.sock===k?1:0", "k.on=approach(k.on,sockPowered(k)?1:0", 'coop: shared socket glow')
    rep("const S=WD.planted&&WD.planted.sock;", "const S=coopSock();", 'coop: storm engine grounding')
    rep("const bx={x:q.x-4,y:q.y-4,w:8,h:8};", "const bx=q._net?{x:-1e9,y:-1e9,w:0,h:0}:{x:q.x-4,y:q.y-4,w:8,h:8};", 'coop: remote bolts are visual')
    rep("\nlet hudTok=0;", "\n" + SYNC_JS + "\nlet hudTok=0;", 'coop sync block')
