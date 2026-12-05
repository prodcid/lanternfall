# THE FORGOTTEN DEPTHS — co-op (expansion step 5, docs/EXPANSION_PLAN.md §7)
#  - the host starts the expedition and sends the whole map; guests get the identical map
#  - guests vote on doors (pips on the map); the host's click decides; everyone follows into the room
#  - every room shares li 'R', so all room traffic is tagged with a room key and filtered (no cross-room ghosts)
#  - keys are party keys; a vault seal opened by anyone opens for all; room clears sync
#  - the Warden's brain runs on the host only; its orbs ride the snapshot
#  - a co-op room (TWIN PLATES) with a solo variant: a planted lantern weighs enough for one plate
#  Haul, merchant purse and hearts stay personal. Dying with a living mate revives you (patch_coop2).
import patch_depths as D

g = D.room(48)
D.fill(g, 34, 34, 0, 10, '#'); D.fill(g, 34, 34, 11, 14, 'g')
D.fill(g, 24, 28, 12, 14, '#'); D.put(g, 10, 14, 'Q'); D.put(g, 26, 11, 'Q')
for c, r in [(6, 13), (18, 13), (26, 9), (40, 13)]: D.put(g, c, r, 'o')
D.put(g, 2, 14, 'P'); D.put(g, 4, 14, 't'); D.put(g, 44, 14, 'E')
D.add('twinplates', 'puzzle', 'TWIN PLATES', g, coop=True, needs=['stake'],
      tip='BOTH PLATES AT ONCE.  A MATE, OR A PLANTED LANTERN, HOLDS ONE.')
ok, lost = D.reach(D.ROOMS[-1])
assert ok and not lost, 'twinplates not completable'

NET_JS = r"""
/* ============================== DEPTHS CO-OP (tools/patch_depths_net.py) ============================== */
const DV={};
function dParty(){return NET.on&&Object.keys(NET.peers).length>0}
function dGuest(){return NET.on&&NET.role==='guest'}
function dRk(){return DRUN?DRUN.li+':'+DRUN.at:''}
/* co-op rooms skip the lantern requirement when a mate can stand on the other plate */
{const o=dHas;dHas=function(n){if(n.coop&&dParty()){const P=powers();return(n.needs||[]).filter(k=>k!=='stake').every(k=>P[k])}return o(n)}}
/* the host's expedition is the party's expedition */
{const o=dStart;dStart=function(daily){if(dGuest()){toast('THE HOST STARTS THE EXPEDITION','#c8a0c8',2);return}o(daily);if(DRUN&&dParty())netSend({t:'dstart',seed:DRUN.seed,daily:!!daily,map:DRUN.map.map(l=>l.map(n=>({t:n.t,room:n.room,to:n.to})))})}}
function dJoin(d){DRUN={seed:d.seed,daily:d.daily,map:d.map.map((l,li)=>l.map((n,i)=>Object.assign({},n,{li,i,y:(i+.5)/l.length}))),li:-1,at:null,haul:{cinder:0,glass:0,star:0},keys:0,embers:0,hp:null,maxHp:null,insured:false,rooms:0};
 progMeta().depths.runs=(META.depths.runs||0)+1;saveMeta();dSel=null;dModal=null;for(const k in DV)delete DV[k];
 const go=()=>{mode='depths';playSong('shop')};if(mode==='play')transition(go);else go();toast('EXPEDITION  -  THE HOST PICKS THE DOORS','#ff9ad0',3)}
/* doors: guests vote, the host decides */
{const o=dEnter;dEnter=function(n){if(dGuest()){DV.me=n.li+'_'+n.i;netSend({t:'dv',v:DV.me});sfx('select');return}
 if(dParty())netSend({t:'dg',li:n.li,i:n.i});for(const k in DV)delete DV[k];return o(n)}}
/* tag all room traffic with the room key */
{const o=netSend;netSend=function(m,ex){if(m&&m.li==='R'&&WD&&WD.li==='R'&&m.rk==null)m.rk=dRk();
 if(m&&m.t==='s'&&WD&&WD.boss&&WD.boss.kind==='warden')m.wo=WD.boss.orbs.map(q=>[Math.round(q.x),Math.round(q.y),Math.round(q.vx),Math.round(q.vy),Math.round(q.t*100)/100]);return o(m,ex)}}
{const o=netRecv;netRecv=function(d,c){if(!d||!d.t)return o(d,c);
 if(d.li==='R'&&d.rk!=null&&d.rk!==dRk())d=Object.assign({},d,{li:'R~'});
 const T=d.t,id=d.from||c.peer,mine=id===(NET.peer&&NET.peer.id);
 if(T==='dstart'||T==='dg'||T==='dv'||T==='dk'||T==='du'||T==='dq'){if(NET.role==='host'&&T!=='dstart'&&T!=='dg')netSend(d,c);if(mine)return;
  if(T==='dstart'&&NET.role==='guest')dJoin(d);
  else if(T==='dg'&&NET.role==='guest'&&DRUN){const n=DRUN.map[d.li]&&DRUN.map[d.li][d.i];if(n){for(const k in DV)delete DV[k];DRUN.li=n.li;DRUN.at=n.i;n.seen=1;if(n.t==='merchant'||n.t==='shrine'){dModal=n.t;if(mode==='play')transition(()=>{mode='depths'})}else dLoad(DROOMS.find(r=>r.id===n.room))}}
  else if(T==='dv'){DV[id]=d.v}
  else if(T==='dk'&&WD&&WD.li==='R'&&d.rk===dRk()&&DRUN){const k=(WD.dkeys||[])[d.k];if(k&&!k.got){k.got=1;DRUN.keys++;toast((peerOf(id).name||'MATE')+' FOUND AN IRON KEY','#f0b030',1.8)}}
  else if(T==='du'&&WD&&WD.li==='R'&&d.rk===dRk()&&DRUN){if(!WD.vault.some(v=>v.unl)){DRUN.keys=Math.max(0,DRUN.keys-1);for(const v of WD.vault)v.unl=1;sfx('portal');toast('THE SEAL OPENS','#f0b030',2)}}
  else if(T==='dq'&&WD&&WD.li==='R'&&d.rk===dRk()){if(!WD.plateOpen){WD.plateOpen=1;sfx('portal');toast('THE GATE LIFTS','#7affd0',1.6)}}
  return}
 if(T==='s'&&d.wo&&NET.role==='guest'&&WD&&WD.boss&&WD.boss.kind==='warden'&&d.li===WD.li)WD.boss.orbs=d.wo.map(a=>({x:a[0],y:a[1],vx:a[2],vy:a[3],t:a[4]}));
 return o(d,c)}}
/* shared keys + seals: wrap the room tick so the first pickup / unlock is announced */
{const o=step;step=function(dt){const R0=WD&&WD.li==='R'&&DRUN,kg=R0?(WD.dkeys||[]).map(k=>k.got):null,vu=R0?(WD.vault||[]).some(v=>v.unl):false;o(dt);
 if(!R0||!NET.on||!WD||WD.li!=='R')return;(WD.dkeys||[]).forEach((k,i)=>{if(k.got&&!kg[i])netSend({t:'dk',k:i,li:'R'})});if(!vu&&(WD.vault||[]).some(v=>v.unl))netSend({t:'du',li:'R'})}}
/* room clears sync: whoever reaches the exit takes the party back to the map */
{const o=startWin;startWin=function(){if(WD&&WD.li==='R'&&DRUN&&NET.on&&!NET.applying&&!WD.win&&!WD.dDone)netSend({t:'win',li:'R'});return o()}}
/* leaving: if the host ends the run (abandon / party wipe) a guest still mid-run banks half and goes too */
if(typeof netFollow==='function'){const o=netFollow;netFollow=function(li,fl){if(li!=='R'&&DRUN&&dGuest()){dFinish(false,true);return}return o(li,fl)}}
/* personal loot rolls: each player rolls their own vault starsilver */
{const o=mulberry;mulberry=function(s){if(DRUN&&NET.on&&NET.peer&&typeof s==='number'&&s===DRUN.seed+DRUN.li*31){let h=0;for(const ch of NET.peer.id)h=(h*31+ch.charCodeAt(0))|0;s+=h}return o(s)}}

/* ---- the Warden in co-op: the host thinks, guests mirror ---- */
{const o=updateWarden;updateWarden=function(dt){const b=WD.boss;if(!dGuest())return o(dt);
 if(b.st==='dead'||b.st==='gone')return o(dt);b.flash-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;orbTick(b,dt);
 if(b.st!=='dormant'&&b.st!=='intro'&&b.st!=='stun'&&!PL.dead&&overlap(b,PL))hurtPlayer(1,{x:b.x+b.w/2});
 if(b.st!=='dormant')WD.darkT=b.st==='snuff'?.88:b.st==='intro'?.7:.5;if(b.st!=='dormant'&&b.gate<1){b.gate=Math.min(1,b.gate+dt*3)}if(b.st!=='dormant'&&!b.gateCells.length)closeGate(b)}}

/* ---- TWIN PLATES: pressure plates (Q) latch the gate (g) when all are held at once ---- */
{const o=parseLevel;parseLevel=function(li){const wd=o(li);if(li!=='R'||!wd.rows)return wd;wd.plates=[];
 for(let r=0;r<wd.h;r++)for(let c=0;c<wd.w;c++){const ch=wd.rows[r][c],i=r*wd.w+c;
  if(ch==='Q')wd.plates.push({c,r,x:c*16+8,y:r*16+16,on:0});
  else if(ch==='g'){wd.grid[i]=6;const d={c,r,open:0,sock:null,plate:1};wd.doors.push(d);wd.doorAt.set(i,d)}}return wd}}
{const o=doorPowered;doorPowered=function(d){if(d.plate)return!!WD.plateOpen;return o(d)}}
function plateHeld(P){const near=(x,y)=>Math.abs(x-P.x)<10&&Math.abs(y-P.y)<8;
 if(PL&&!PL.dead&&PL.ground&&near(PL.wx,PL.wy))return 1;if(WD.planted&&near(WD.planted.x,WD.planted.y))return 1;
 for(const q of coopMates()){if(!q.dead&&near(q.tx,q.ty))return 1;if(q.plant&&near(q.plant.x,q.plant.y))return 1}return 0}
{const o=step;step=function(dt){o(dt);if(!WD||WD.li!=='R'||!WD.plates||!WD.plates.length||mode!=='play')return;let all=true;
 for(const P of WD.plates){const h=plateHeld(P);if(h&&!P.on)sfx('select');P.on=h;if(!h)all=false}
 if(all&&!WD.plateOpen){WD.plateOpen=1;sfx('portal');shake(2);toast('THE GATE LIFTS','#7affd0',1.6);if(NET.on)netSend({t:'dq',li:'R'})}}}
{const o=drawCamp;drawCamp=function(){o();if(!WD||WD.li!=='R'||!WD.plates)return;for(const P of WD.plates){const x=P.x,y=P.y,d=P.on?2:0;
 rc(ctx,x-7,y-3+d,14,3-d,P.on?'#7affd0':'#8a7a6a');rc(ctx,x-8,y-1,16,1,'#3a3040');if(P.on)rc(ctx,x-5,y-2+d,10,1,'#e8fff8')}}}
{const o=gatherLights;gatherLights=function(){const L=o();if(WD&&WD.li==='R'&&WD.plates)for(const P of WD.plates)L.push({x:P.x,y:P.y-4,r:P.on?40:20,c:P.on?'rgba(122,255,208,.2)':'rgba(180,160,140,.1)'});return L}}

/* ---- map: vote pips + who decides ---- */
{const o=renderDepths;renderDepths=function(){o();if(!DRUN||!NET.on)return;const X0=26,dx=(W-60)/6,Y0=34,hgt=150,cols=['#7affd0','#ff9ad0','#9af0ff','#ffd84a'];let k=0;
 const all=Object.entries(DV);for(const[id,v]of all){const[li,i]=v.split('_').map(Number),n=DRUN.map[li]&&DRUN.map[li][i];if(!n)continue;const x=Math.round(X0+li*dx),y=Math.round(Y0+n.y*hgt);
  const same=all.filter(e=>e[1]===v).findIndex(e=>e[0]===id);rc(ctx,x-4+same*5,y+16,4,4,cols[(k++)%4]);if(id!=='me'&&same===0){const nm=(NET.peers[id]||{}).name||'';txs(ctx,nm.slice(0,6),x-4,y+22,'#cfc2b8')}}
 txs(ctx,dGuest()?'THE HOST PICKS THE DOOR.  CLICK ONE TO VOTE.':'YOUR MATES VOTE WITH PIPS.  YOUR CLICK DECIDES.',W/2-110,24,'#c8a0c8')}}
"""


def apply(rep):
    import json
    js = "DROOMS.push(" + json.dumps(D.ROOMS[-1], separators=(',', ':')) + ");\n" + NET_JS
    rep("\nlet hudTok=0;", "\n" + js + "\nlet hudTok=0;", 'depths co-op block')
