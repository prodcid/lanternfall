# CHAPTER SECRET ROOMS (expansion step 8b — docs/EXPANSION_PLAN.md §6 "hidden areas")
#  One hand-painted hidden room per chapter, behind a cracked wall. The chapter geometry is NOT edited:
#  the crack is placed at runtime on a real wall face (scan below) ~40% into the chapter, before any boss gate.
#  Strike the crack to break it, walk into it to enter. The chapter world is kept in memory while you are inside
#  and restored exactly on the way out (no reload, no lost progress). Dying inside returns you to the chapter.
#  New mastery challenge per chapter: HIDDEN ROOM (silver). First visit pays materials.
import json
import patch_depths as D

room, fill, put = D.room, D.fill, D.put
SROOMS = []


def add(li, name, g, hint, chests):
    SROOMS.append(dict(li=li, id='sec%d' % li, type='secret', n=name, rows=D.rows(g), hint=hint, chests=chests))
    ok, _ = D.reach(SROOMS[-1])
    assert ok, 'SECRET ROOM NOT COMPLETABLE: ' + name


# 0 MOSSGROVE — THE ROOT CELLAR
g = room(34)
fill(g, 0, 33, 0, 1, '#'); fill(g, 10, 13, 11, 11, '='); fill(g, 19, 22, 9, 9, '='); fill(g, 27, 30, 11, 11, '=')
for c, r in [(11, 10), (12, 10), (20, 8), (21, 8), (28, 10), (16, 13)]: put(g, c, r, 'o')
put(g, 6, 14, 't'); put(g, 17, 14, 'i'); put(g, 20, 7, 'h'); put(g, 2, 14, 'P'); put(g, 31, 14, 'E')
add(0, 'THE ROOT CELLAR', g, 'WREN BURIED HER SPARE WICKS DOWN HERE. SHE NEVER CAME BACK FOR THEM.', [[24, 14, 1], [29, 10, 2]])

# 1 GLIMMERDEEP — THE GEODE
g = room(36)
fill(g, 0, 35, 0, 1, '#'); fill(g, 0, 3, 2, 4, '#'); fill(g, 32, 35, 2, 4, '#')
for c0, top in [(9, 12), (15, 10), (21, 12)]: fill(g, c0, c0 + 2, top, 14, '#')
fill(g, 14, 18, 6, 6, '=')
for c, r in [(10, 11), (16, 9), (22, 11), (15, 5), (17, 5), (28, 13)]: put(g, c, r, 'o')
put(g, 5, 14, 't'); put(g, 30, 14, 't'); put(g, 26, 14, 'i'); put(g, 16, 5, 'h'); put(g, 2, 14, 'P'); put(g, 33, 14, 'E')
add(1, 'THE GEODE', g, 'THE CRYSTALS GROW TOWARD WHOEVER CARRIES A LANTERN. THEY HAVE BEEN WAITING A LONG TIME.', [[16, 5, 2], [27, 14, 1]])

# 2 THORNSPIRE — THE BRIAR NEST
g = room(38)
fill(g, 0, 37, 0, 1, '#'); fill(g, 8, 29, 14, 14, '^')
fill(g, 8, 10, 11, 11, '='); fill(g, 14, 16, 10, 10, '='); fill(g, 20, 22, 10, 10, '='); fill(g, 26, 28, 11, 11, '=')
for c, r in [(9, 10), (15, 9), (21, 9), (27, 10), (18, 6)]: put(g, c, r, 'o')
put(g, 4, 14, 't'); put(g, 33, 14, 'i'); put(g, 18, 7, 'h'); put(g, 2, 14, 'P'); put(g, 35, 14, 'E')
add(2, 'THE BRIAR NEST', g, 'THE THORNS GREW AROUND THIS ROOM TO KEEP SOMETHING IN. OR TO KEEP YOU OUT.', [[32, 14, 2], [5, 14, 1]])

# 3 SUNKEN SHORE — THE DRY CABIN
g = room(34)
fill(g, 0, 33, 0, 2, '#'); fill(g, 12, 21, 11, 11, '='); fill(g, 12, 12, 11, 14, '#')
for c, r in [(14, 10), (16, 10), (18, 10), (20, 10), (25, 13), (8, 13)]: put(g, c, r, 'o')
put(g, 6, 14, 't'); put(g, 27, 14, 't'); put(g, 17, 14, 'i'); put(g, 19, 10, 'h'); put(g, 2, 14, 'P'); put(g, 31, 14, 'E')
add(3, 'THE DRY CABIN', g, 'THE CAPTAIN KEPT ONE ROOM ABOVE THE WATERLINE. A BED, A MAP, AND A LETTER SHE NEVER SENT.', [[15, 10, 2], [24, 14, 1]])

# 4 STORMWORKS — THE QUIET COIL
g = room(36)
fill(g, 0, 35, 0, 1, '#'); fill(g, 9, 26, 15, 17, '.'); fill(g, 9, 26, 17, 17, '^')
for c in (10, 15, 20, 25): fill(g, c, c + 1, 13, 13, 'x')
fill(g, 14, 21, 8, 8, '=')
for c, r in [(10, 12), (15, 12), (20, 12), (25, 12), (16, 7), (19, 7)]: put(g, c, r, 'o')
put(g, 5, 14, 't'); put(g, 31, 14, 'i'); put(g, 17, 7, 'h'); put(g, 2, 14, 'P'); put(g, 33, 14, 'E')
add(4, 'THE QUIET COIL', g, 'THE ENGINE HAS ONE ROOM WHERE THE STORM CANNOT REACH. SOMEONE SLEPT HERE BETWEEN SHIFTS.', [[18, 7, 2], [30, 14, 1]])

JS = r"""
/* ============================== CHAPTER SECRET ROOMS (tools/patch_secrets.py) ============================== */
const SROOMS=__SROOMS__;
const SEC={home:null,spot:null};
/* find a real wall face ~40% in, before any boss gate: two open cells on solid floor with a 3-high solid wall to the right */
function secSpot(wd){if(typeof wd.li!=='number'||!SROOMS[wd.li])return null;const g=(c,r)=>(c<0||c>=wd.w||r<0||r>=wd.h)?1:wd.grid[r*wd.w+c];
 const lim=wd.boss?wd.boss.gateC-4:wd.w-6,c0=Math.floor(wd.w*.38),cand=[];
 for(let c=6;c<lim;c++)for(let r=3;r<wd.h-1;r++){if(g(c,r)===0&&g(c,r-1)===0&&g(c,r+1)===1&&g(c+1,r)===1&&g(c+1,r-1)===1&&g(c+1,r-2)===1)cand.push({c,r,d:Math.abs(c-c0)})}
 if(!cand.length)return null;cand.sort((a,b)=>a.d-b.d);const s=cand[0];return{c:s.c+1,r:s.r,x:(s.c+1)*16,y:(s.r+1)*16,open:false,hp:3}}
{const o=loadLevel;loadLevel=function(i){o(i);SEC.home=null;SEC.spot=WD&&typeof WD.li==='number'?secSpot(WD):null}}
{const o=mDefs;mDefs=function(li){const D=o(li);if(SROOMS[li])D.push({id:'hidden',t:1,n:'HIDDEN ROOM',d:'Break the cracked wall. Find the room behind it.'});return D}}
function secEnter(){const li=WD.li,S=SROOMS[li];if(!S)return;SEC.home={wd:WD,x:PL.wx,y:PL.wy,li,runt:RUNT.li};
 XLV.S={name:S.n,sub:LV[li].name+'  -  HIDDEN',theme:LV[li].theme,hints:[S.hint],chunks:[S.rows.join('\n')],gaunt:[],dark:.45};CHESTS.S=S.chests.map(x=>x.slice());
 transition(()=>{const wd=parseLevel('S');wd.terrain=bakeTerrain(wd);wd.decor=genDecor(wd);seedChests(wd);WD=wd;RUNT.li=null;placePlayer(wd.start?wd.start.x:40,wd.start?wd.start.y:224);
  const M=progMeta().mastery[li];if(!M.hid){M.hid=1;saveMeta();grant({cinder:10,glass:2},S.n+'  -  FOUND')}mComplete(li,'hidden');toast(S.n,'#ffd27a',2.4)})}
function secLeave(dead){const H=SEC.home;if(!H)return;SEC.home=null;transition(()=>{WD=H.wd;RUNT.li=H.runt;if(SEC.spot)SEC.spot.cool=1;placePlayer(H.x-18,H.y);if(dead){PL.hp=Math.max(1,PL.hp)}})}
{const o=startWin;startWin=function(){if(WD&&WD.li==='S'){if(!WD._left){WD._left=1;secLeave(false)}return}return o()}}
{const o=respawn;respawn=function(){if(WD&&WD.li==='S'&&SEC.home){const H=SEC.home;secLeave(true);setTimeout(()=>{if(PL&&PL.dead)o()},700);return}return o()}}
/* strike the crack 3 times, then walk into it */
{const o=step;step=function(dt){o(dt);const s=SEC.spot;if(!s||!WD||WD.li==='S'||mode!=='play'||typeof WD.li!=='number'||SEC.home)return;const p=PL;
 if(!s.open){if(p.atkT>0&&!p._secHit&&Math.abs(p.wx+p.face*12-s.x)<14&&Math.abs(p.wy-8-(s.y-8))<20){p._secHit=1;s.hp--;sfx('clang');shake(2);burst(s.x,s.y-10,8,['#8a7a6a','#4a4048'],70,{g:300});
   if(s.hp<=0){s.open=true;sfx('reveal');toast('A PASSAGE','#ffd27a',1.6);burst(s.x+8,s.y-12,20,['#8a7a6a','#ffd27a'],110,{g:400})}}if(p.atkT<=0)p._secHit=0;return}
 if(s.cool){if(Math.abs(p.wx-s.x)>30)s.cool=0;return}
 if(!p.dead&&Math.abs(p.wx-(s.x+4))<10&&Math.abs(p.wy-s.y)<20)secEnter()}}
{const o=drawCamp;drawCamp=function(){o();const s=SEC.spot;if(!s||!WD||WD.li==='S'||typeof WD.li!=='number')return;const x=s.x,y=s.y-32;
 if(!s.open){const k=3-s.hp,C=(a,b,w,h)=>{rc(ctx,x+a+1,y+b,w,h,'#c8b49a');rc(ctx,x+a,y+b,w,h,'#140c10')};C(3,6,1,6);C(4,11,1,7);C(2,17,2,1);C(5,15,3,1);if(k>0){C(6,4,1,8);C(1,20,1,6)}if(k>1){C(8,20,1,8);C(2,26,5,1)}if(R()<.03)part({x:x+4+rr(-2,2),y:y+rr(6,26),vx:0,vy:-rr(4,10),life:.6,c:'#e8d8b8',add:true});}if(false){rc(ctx,x+3,y+6,1,6,'#2a2228');rc(ctx,x+4,y+11,1,7,'#2a2228');rc(ctx,x+2,y+17,2,1,'#2a2228');rc(ctx,x+5,y+15,3,1,'#2a2228');if(k>0){rc(ctx,x+6,y+4,1,8,'#2a2228');rc(ctx,x+1,y+20,1,6,'#2a2228')}if(k>1){rc(ctx,x+8,y+20,1,8,'#2a2228');rc(ctx,x+2,y+26,5,1,'#2a2228')}}
 else{rc(ctx,x,y+4,12,28,'#0a0810');rc(ctx,x+1,y+2,10,2,'#0a0810');ctx.globalAlpha=.4+.2*Math.sin(GT*3);rc(ctx,x+2,y+8,8,24,'#3a2a18');ctx.globalAlpha=1}}}
{const o=gatherLights;gatherLights=function(){const L=o(),s=SEC.spot;if(s&&s.open&&WD&&WD.li!=='S')L.push({x:s.x+6,y:s.y-16,r:30,c:'rgba(255,200,120,.16)'});return L}}
if(typeof netFollow==='function'){const o=netFollow;netFollow=function(li,fl){if(li==='S')return;if(SEC.home&&WD&&WD.li==='S'){SEC.home=null}return o(li,fl)}}
"""


def apply(rep):
    rep("\nlet hudTok=0;", "\n" + JS.replace('__SROOMS__', json.dumps(SROOMS, separators=(',', ':'))) + "\nlet hudTok=0;", 'secret rooms block')
