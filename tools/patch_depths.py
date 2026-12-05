# THE FORGOTTEN DEPTHS — expedition engine + stratum 1 (expansion step 4, docs/EXPANSION_PLAN.md §4)
#  Hand-designed rooms (painted below, tile by tile) are combined on a seeded branching map.
#  No geometry is generated: the seed only picks WHICH authored room sits on WHICH node.
#  Every room is checked for completability at build time (reach() below) — the build fails loudly if not.
#  Solo in this step; co-op arrives in step 5 (patch_depths_net).
import json

H = 18


def room(W):
    g = [['.'] * W for _ in range(H)]
    for r in range(15, H):
        for c in range(W):
            g[r][c] = '#'
    return g


def fill(g, c0, c1, r0, r1, ch):
    for r in range(r0, r1 + 1):
        for c in range(c0, c1 + 1):
            g[r][c] = ch


def put(g, c, r, ch):
    g[r][c] = ch


def rows(g):
    return [''.join(x) for x in g]


ROOMS = []


def add(id, type, name, g, **k):
    d = dict(id=id, type=type, n=name, rows=rows(g))
    d.update(k)
    ROOMS.append(d)


# ---------------------------------------------------------------- 1. THE PIT ARENA (combat)
g = room(48)
fill(g, 8, 8, 0, 5, '#'); fill(g, 39, 39, 0, 5, '#')
fill(g, 14, 18, 11, 11, '='); fill(g, 29, 33, 11, 11, '=')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 43, 14, 't'); put(g, 45, 14, 'E')
for c, r in [(16, 10), (31, 10), (24, 13)]: put(g, c, r, 'o')
add('pit', 'combat', 'THE PIT ARENA', g,
    gaunt=[dict(c0=9, c1=38, r0=6, r1=14, gates=[8, 39], reward=[24, 14],
                waves=[[['s', 14, 14], ['s', 34, 14], ['b', 24, 7]], [['m', 12, 14], ['m', 36, 14], ['k', 24, 14]]])])

# ---------------------------------------------------------------- 2. BONE GALLERY (combat)
g = room(56)
fill(g, 20, 27, 15, 17, '.'); fill(g, 20, 27, 17, 17, '^'); fill(g, 22, 25, 12, 12, '=')
fill(g, 36, 40, 13, 14, '#')
for k, c, r in [('s', 10, 14), ('m', 32, 14), ('k', 46, 14), ('b', 24, 8), ('b', 38, 9)]: put(g, c, r, k)
for c, r in [(23, 11), (24, 11), (38, 12), (50, 13), (14, 13)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 5, 14, 't'); put(g, 51, 14, 't'); put(g, 53, 14, 'E')
add('gallery', 'combat', 'BONE GALLERY', g, chests=[[48, 14, 1]])

# ---------------------------------------------------------------- 3. THE HOUND PITS (elite)
g = room(44)
fill(g, 7, 7, 0, 5, '#'); fill(g, 36, 36, 0, 5, '#')
fill(g, 12, 15, 11, 11, '='); fill(g, 28, 31, 11, 11, '=')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 39, 14, 't'); put(g, 41, 14, 'E')
for c, r in [(13, 10), (30, 10)]: put(g, c, r, 'o')
add('hound', 'elite', 'THE HOUND PITS', g, elite=True,
    gaunt=[dict(c0=8, c1=35, r0=6, r1=14, gates=[7, 36], reward=[22, 14],
                waves=[[['k', 22, 14]], [['k', 14, 14], ['c', 30, 14]], [['k', 12, 14], ['k', 32, 14]]])])

# ---------------------------------------------------------------- 4. THE CHIMNEY (parkour, optional key)
g = room(38)
fill(g, 6, 29, 14, 14, '^')
fill(g, 6, 9, 12, 14, '#'); fill(g, 12, 14, 9, 14, '#'); fill(g, 17, 19, 6, 14, '#')
fill(g, 23, 25, 9, 14, '#'); fill(g, 28, 29, 12, 14, '#')
fill(g, 23, 26, 3, 3, '='); put(g, 25, 2, 'K')
for c, r in [(13, 7), (18, 4), (24, 7), (28, 10), (7, 10)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 32, 14, 't'); put(g, 35, 14, 'E')
add('chimney', 'parkour', 'THE CHIMNEY', g)

# ---------------------------------------------------------------- 5. CRUMBLE RUN (parkour)
g = room(52)
fill(g, 6, 45, 15, 17, '.'); fill(g, 6, 45, 17, 17, '^')
for c in (7, 11, 15, 19): fill(g, c, c + 1, 13, 13, 'x')
fill(g, 24, 27, 12, 12, '=')
for c in (30, 34, 38): fill(g, c, c + 1, 11, 11, 'x')
fill(g, 42, 43, 13, 13, 'x')
for c, r in [(8, 11), (16, 11), (25, 10), (31, 9), (39, 9), (43, 11)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 49, 14, 'E')
add('crumble', 'parkour', 'CRUMBLE RUN', g)

# ---------------------------------------------------------------- 6. THE RINGWAY (grapple)
g = room(58)
fill(g, 8, 48, 15, 17, '.'); fill(g, 8, 48, 17, 17, '^')
fill(g, 27, 30, 12, 17, '#')
for c in (13, 19, 25, 35, 41, 46): put(g, c, 9, 'r')
for c, r in [(16, 11), (22, 11), (28, 10), (38, 11), (44, 11)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 54, 14, 'E')
add('ringway', 'grapple', 'THE RINGWAY', g, needs=['hook'])

# ---------------------------------------------------------------- 7. LAMPLIGHT LOCK (lantern puzzle, optional key)
g = room(50)
fill(g, 16, 16, 0, 10, '#'); fill(g, 16, 16, 11, 14, 'd'); put(g, 12, 14, 'L')
fill(g, 27, 31, 12, 14, '#'); put(g, 29, 11, 'L')
fill(g, 35, 35, 0, 10, '#'); fill(g, 35, 35, 11, 14, 'd')
fill(g, 40, 43, 10, 10, '='); put(g, 42, 9, 'K')
for c, r in [(8, 13), (22, 13), (29, 9), (44, 13)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 47, 14, 'E')
add('lamplock', 'puzzle', 'LAMPLIGHT LOCK', g, dark=.55, needs=['stake'],
    hints=[], tip='PLANT THE LANTERN IN A SOCKET TO OPEN ITS DOOR.')

# ---------------------------------------------------------------- 8. THE DIM BRIDGE (flare puzzle)
g = room(50)
fill(g, 10, 39, 15, 17, '.'); fill(g, 10, 39, 17, 17, '^'); fill(g, 11, 38, 13, 13, '~')
for c in (15, 20, 25, 30, 35): put(g, c, 12, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 46, 14, 'E')
add('dimbridge', 'puzzle', 'THE DIM BRIDGE', g, dark=.62, needs=['flare'], tip='THROW A FLARE. IT LIGHTS WHAT HIDES.')

# ---------------------------------------------------------------- 9. NEEDLE HALL (trap)
g = room(54)
fill(g, 8, 45, 0, 9, '#'); fill(g, 8, 45, 10, 10, '^')
for c in (12, 19, 26, 33, 40): fill(g, c, c + 1, 14, 14, '^')
put(g, 30, 12, 'b')
for c in (16, 23, 30, 37, 43): put(g, c, 13, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 49, 14, 't'); put(g, 51, 14, 'E')
add('needle', 'trap', 'NEEDLE HALL', g, tip='SHORT HOPS. THE CEILING BITES.')

# ---------------------------------------------------------------- 10. THE SEALED VAULT (vault)
g = room(46)
fill(g, 30, 42, 3, 3, '#'); fill(g, 42, 42, 3, 10, '#'); fill(g, 30, 42, 10, 10, '#')
fill(g, 30, 30, 3, 5, '#'); fill(g, 30, 30, 6, 9, '|')
fill(g, 20, 23, 12, 12, '='); fill(g, 26, 29, 10, 10, '#')
for c, r in [(33, 8), (36, 7), (40, 8), (21, 11)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 44, 14, 'E')
add('vault', 'vault', 'THE SEALED VAULT', g, chests=[[34, 9, 1], [39, 9, 2]], tip='A KEY OPENS THE SEAL.')

# ---------------------------------------------------------------- 11. WHISPERING HOLLOW (secret)
g = room(34)
fill(g, 10, 10, 0, 8, '#'); fill(g, 24, 24, 0, 8, '#')
for c in (6, 14, 20, 28): put(g, c, 14, 't')
for c, r in [(8, 12), (12, 11), (16, 10), (18, 10), (22, 11), (26, 12)]: put(g, c, r, 'o')
put(g, 17, 14, 'i'); put(g, 17, 9, 'h')
put(g, 2, 14, 'P'); put(g, 31, 14, 'E')
add('hollow', 'secret', 'WHISPERING HOLLOW', g, chests=[[21, 14, 1]],
    hints=['THE LAMPLIGHTERS CAME DOWN HERE TO BURY WHAT THEY COULD NOT CARRY. SOME OF IT STILL GLOWS.'])

# ---------------------------------------------------------------- 12. THE HOLLOW CRYPT (guardian, two chunks)
a = room(18)
put(a, 2, 14, 'P'); put(a, 5, 14, 't'); put(a, 12, 14, 't')
for c in (8, 10, 14): put(a, c, 13, 'o')
b = room(36)
fill(b, 35, 35, 0, 14, '#'); fill(b, 6, 10, 11, 11, '='); fill(b, 25, 29, 11, 11, '=')
put(b, 18, 14, 'H')
add('crypt', 'guardian', 'THE HOLLOW CRYPT', a, rows2=rows(b))


# ---------------------------------------------------------------- build-time completability check
def reach(rm):
    """Coarse movement graph: walk, fall, jump (4 up), double jump (6 up), ~5 across, hook rings.
    Doors/vault seals/flare planks count as passable (the room's own mechanic opens them)."""
    R = rm['rows'] + []
    if rm.get('rows2'):
        R = [x + y for x, y in zip(rm['rows'], rm['rows2'])]
    Wd = len(R[0])
    for x in R:
        assert len(x) == Wd, rm['id'] + ': ragged rows'
    at = lambda c, r: '#' if c < 0 or c >= Wd else ('.' if r < 0 else ('#' if r >= H else R[r][c]))
    SOL = set('#x~')
    blocked = lambda c, r: at(c, r) in SOL
    hurt = lambda c, r: at(c, r) == '^'
    supp = lambda c, r: at(c, r + 1) in SOL or at(c, r + 1) == '='

    def stand(c, r):
        return 0 <= c < Wd and 0 <= r < H and not blocked(c, r) and not hurt(c, r) and not blocked(c, r - 1) and supp(c, r)
    find = lambda ch: [(c, r) for r in range(H) for c in range(Wd) if R[r][c] == ch]
    P = find('P')[0]
    E = find('E') or [(c, 14) for c in [Wd - 3]]
    rings = find('r')
    seen = {P}
    q = [P]
    while q:
        cur = q.pop()
        cand = []
        if cur[0] == 'ring':
            _, rc, rr = cur
            for (oc, orr) in rings:
                if (oc, orr) != (rc, rr) and abs(oc - rc) <= 7 and abs(orr - rr) <= 3:
                    cand.append(('ring', oc, orr))
            for c2 in range(rc - 9, rc + 10):
                for r2 in range(rr - 2, rr + 8):
                    if stand(c2, r2):
                        cand.append((c2, r2))
            for s in cand:
                if s not in seen:
                    seen.add(s)
                    q.append(s)
            continue
        c, r = cur
        for dc in range(-6, 7):
            for dr in range(-6, 12):
                c2, r2 = c + dc, r + dr
                if not stand(c2, r2):
                    continue
                up = -dr
                if up > 6:
                    continue
                if up > 0 and abs(dc) > (5 if up <= 4 else 4):
                    continue
                if up <= 0 and abs(dc) > 5 + max(0, dr) // 2:
                    continue
                cand.append((c2, r2))
        for (rc, rr) in rings:
            if abs(rc - c) <= 7 and rr < r and r - rr <= 8:
                cand.append(('ring', rc, rr))
        for s in cand:
            if s not in seen:
                seen.add(s)
                q.append(s)
    need = list(E) if rm['type'] != 'guardian' else [(Wd - 4, 14)]
    ok = any(e in seen for e in need)
    keys = find('K')
    return ok, [k for k in keys if k not in seen]


for rm in ROOMS:
    ok, lost = reach(rm)
    assert ok, 'DEPTHS ROOM NOT COMPLETABLE: ' + rm['id']
    assert not lost, 'DEPTHS KEY UNREACHABLE in ' + rm['id'] + ': ' + str(lost)

DEPTHS_JS = r"""
/* ============================== THE FORGOTTEN DEPTHS (tools/patch_depths.py) ============================== */
const DROOMS=__ROOMS__;
const DRT={combat:{n:'COMBAT',c:'#ff7a5a'},elite:{n:'ELITE',c:'#ff4a6a'},parkour:{n:'PARKOUR',c:'#9af0ff'},grapple:{n:'GRAPPLE',c:'#e8d080'},puzzle:{n:'LANTERN',c:'#ffd27a'},
 trap:{n:'TRAP',c:'#c8a0ff'},vault:{n:'VAULT',c:'#f0b030'},secret:{n:'???',c:'#7fe07a'},shrine:{n:'SHRINE',c:'#7affd0'},merchant:{n:'MERCHANT',c:'#ffd84a'},guardian:{n:'GUARDIAN',c:'#ff9ad0'}};
/* what a cleared room adds to the haul (banked when the guardian falls) */
const DPAY={combat:{cinder:3},elite:{cinder:5,glass:1},parkour:{cinder:3},grapple:{cinder:3},puzzle:{cinder:3},trap:{cinder:3},vault:{cinder:2,glass:2},secret:{cinder:4,glass:1},guardian:{cinder:8,glass:2,star:2}};
let DRUN=null,dSel=null,dModal=null,dMsg=null;
function dHas(n){const P=powers();return(n.needs||[]).every(k=>P[k])}
function dReady(){const P=powers();return!!(P.flare&&P.hook)}
/* ---- the map: 6 layers + guardian, 2-3 nodes a layer, seeded ---- */
function dBuild(seed){const rng=mulberry(seed),pick=a=>a[Math.floor(rng()*a.length)],used={};
 const pool=t=>DROOMS.filter(r=>r.type===t&&!used[r.id]&&dHas(r));
 const bag=[['combat','parkour','combat'],['combat','parkour','puzzle','grapple','trap'],['elite','puzzle','trap','grapple','combat'],['vault','combat','parkour','puzzle','trap'],['elite','combat','trap','grapple','parkour'],['combat','puzzle','parkour','elite']];
 const counts=[2,3,3,2,3,2].map(n=>n-(rng()<.25?0:0)),L=[];
 for(let li=0;li<6;li++){const lay=[];for(let i=0;i<counts[li];i++){let t=pick(bag[li]),p=pool(t);
   if(li>=1&&rng()<.13&&pool('secret').length){t='secret';p=pool('secret')}
   if(!p.length){p=DROOMS.filter(r=>!['guardian','secret','vault'].includes(r.type)&&!used[r.id]&&dHas(r));if(!p.length)p=DROOMS.filter(r=>!['guardian','secret','vault'].includes(r.type)&&dHas(r))}
   const r=pick(p);used[r.id]=1;lay.push({t:r.type,room:r.id})}
  L.push(lay)}
 /* events: a merchant on layer 3 or 4, a shrine on layer 5 or 6 (added as an extra branch) */
 L[2+Math.floor(rng()*2)].push({t:'merchant'});L[4+Math.floor(rng()*2)].push({t:'shrine'});
 L.push([{t:'guardian',room:'crypt'}]);
 /* edges: each node links to the 1-2 nearest nodes of the next layer; every node gets an incoming edge */
 L.forEach((lay,li)=>lay.forEach((n,i)=>{n.li=li;n.i=i;n.y=(i+.5)/lay.length;n.to=[]}));
 for(let li=0;li<L.length-1;li++){const A=L[li],B=L[li+1];for(const n of A){const s=B.slice().sort((p,q)=>Math.abs(p.y-n.y)-Math.abs(q.y-n.y));n.to.push(s[0].i);if(s[1]&&rng()<.55)n.to.push(s[1].i)}
  for(const m of B)if(!A.some(n=>n.to.includes(m.i))){const n=A.slice().sort((p,q)=>Math.abs(p.y-m.y)-Math.abs(q.y-m.y))[0];n.to.push(m.i)}}
 return L}
function dStart(daily){if(!dReady())return;const seed=daily?dayNum()*7717+3:Math.floor(Math.random()*1e9);
 DRUN={seed,daily,map:dBuild(seed),li:-1,at:null,haul:{cinder:0,glass:0,star:0},keys:0,embers:0,hp:null,maxHp:null,insured:false,rooms:0};
 progMeta().depths.runs=(META.depths.runs||0)+1;saveMeta();dSel=null;dModal=null;mode='depths';playSong('shop')}
function dNext(){if(!DRUN)return[];if(DRUN.li<0)return DRUN.map[0].map(n=>n);const n=DRUN.map[DRUN.li][DRUN.at];return n.to.map(i=>DRUN.map[DRUN.li+1][i])}
function dEnter(n){DRUN.li=n.li;DRUN.at=n.i;n.seen=1;if(n.t==='merchant'||n.t==='shrine'){dModal=n.t;sfx('select');return}
 const R=DROOMS.find(r=>r.id===n.room);dLoad(R)}
function dLoad(R){const chunks=[R.rows.join('\n')];if(R.rows2)chunks.push(R.rows2.join('\n'));
 XLV.R={name:R.n,sub:'THE FORGOTTEN DEPTHS  -  '+(DRUN.li+1)+' / 7',theme:'deep',hints:R.hints||[],chunks,gaunt:R.gaunt||[],dark:R.dark!=null?R.dark:.42};
 CHESTS.R=(R.chests||[]).map(x=>x.slice());DRUN.room=R;
 transition(()=>{stats={embers:0,total:0,deaths:0,time:0};loadLevel('R');if(DRUN.hp!=null){PL.maxHp=Math.max(PL.maxHp,DRUN.maxHp||PL.maxHp);PL.hp=Math.min(PL.maxHp,DRUN.hp)}
  if(R.tip)setTimeout(()=>toast(R.tip,'#fff2c8',3.2),900)})}
/* room parse extras: keys (K), vault seals (|), the guardian (H), elite buffs */
{const o=parseLevel;parseLevel=function(li){const wd=o(li);if(li!=='R'||!wd.rows)return wd;wd.dkeys=[];wd.vault=[];
 for(let r=0;r<wd.h;r++)for(let c=0;c<wd.w;c++){const ch=wd.rows[r][c],i=r*wd.w+c;
  if(ch==='K')wd.dkeys.push({x:c*16+8,y:r*16+10,t:R()*6,got:0});
  else if(ch==='|'){wd.grid[i]=6;const d={c,r,open:0,sock:null,vault:1};wd.doors.push(d);wd.doorAt.set(i,d);wd.vault.push(d)}
  else if(ch==='H'){const starts=[];let acc=0;for(const ck of wd.L.chunks){starts.push(acc);acc+=ck.trim().split('\n')[0].trim().length}let ci=0;for(let k=0;k<starts.length;k++)if(c>=starts[k])ci=k;
   wd.boss=mkBoss(c*16+8,r*16+16,starts[ci],starts[ci+1]||wd.w);wardenInit(wd.boss)}}
 if(DRUN&&DRUN.room&&DRUN.room.elite)for(const e of wd.enemies)dElite(e);return wd}}
function dElite(e){if(e.elite)return;e.elite=1;e.hp=Math.ceil(e.hp*2.5);e.max=e.hp}
{const o=galeSpawn;galeSpawn=function(k,c,r){const e=o(k,c,r);if(WD&&WD.li==='R'&&DRUN&&DRUN.room&&DRUN.room.elite)dElite(e);return e}}
{const o=doorPowered;doorPowered=function(d){if(d.vault)return!!d.unl;return o(d)}}
/* per tick inside a room */
{const o=step;step=function(dt){o(dt);if(!WD||WD.li!=='R'||mode!=='play'||!DRUN)return;const p=PL;
 for(const k of WD.dkeys||[]){k.t+=dt;if(!k.got&&!p.dead&&Math.abs(p.wx-k.x)<12&&Math.abs(p.wy-12-k.y)<16){k.got=1;DRUN.keys++;sfx('relic');ringFx(k.x,k.y,'#f0b030',18,.4,1);toast('IRON KEY  ('+DRUN.keys+')','#f0b030',1.8)}}
 for(const d of WD.vault||[]){if(d.unl)continue;if(Math.abs(p.wx-(d.c*16+8))<26&&Math.abs(p.wy-(d.r*16+16))<40){if(DRUN.keys>0){DRUN.keys--;for(const v of WD.vault)v.unl=1;sfx('portal');shake(3);toast('THE SEAL OPENS','#f0b030',2)}else if(!d.nag||GT-d.nag>4){d.nag=GT;toast('SEALED.  YOU NEED AN IRON KEY','#c8a080',1.6)}}}
 for(const e of WD.enemies)if(e.elite&&!e.dead&&R()<dt*8)part({x:e.x+rr(0,e.w),y:e.y+rr(0,e.h),vx:0,vy:-rr(10,30),life:.5,c:pick(['#ff4a6a','#ff9aa8']),add:true})}}
{const o=drawCamp;drawCamp=function(){o();if(!WD||WD.li!=='R')return;for(const k of WD.dkeys||[]){if(k.got)continue;const x=Math.round(k.x),y=Math.round(k.y+Math.sin(k.t*2)*2);
 rc(ctx,x-4,y-3,5,5,'#f0b030');rc(ctx,x-3,y-2,3,3,'#3a2410');rc(ctx,x+1,y-1,6,2,'#f0b030');rc(ctx,x+4,y+1,1,2,'#f0b030');rc(ctx,x+6,y+1,1,2,'#f0b030')}}}
{const o=gatherLights;gatherLights=function(){const L=o();if(WD&&WD.li==='R'){for(const k of WD.dkeys||[])if(!k.got)L.push({x:k.x,y:k.y,r:26,c:'rgba(240,176,48,.18)'});for(const e of WD.enemies)if(e.elite&&!e.dead)L.push({x:e.x+e.w/2,y:e.y+e.h/2,r:30,c:'rgba(255,74,106,.16)'})}return L}}
/* HUD strip */
{const o=drawHUD;drawHUD=function(){o();if(!WD||WD.li!=='R'||!DRUN)return;const s='DEPTHS '+(DRUN.li+1)+'/7   KEYS '+DRUN.keys+'   HAUL ';const x=W/2-60;rc(ctx,x-4,3,150,11,'rgba(10,7,16,.72)');txs(ctx,s,x,6,'#cfc2b8');let X=x+tws(s);
 for(const m of MATS){rc(ctx,X,6,4,4,m.c);txs(ctx,String(DRUN.haul[m.k]),X+6,6,m.c);X+=22}}}
/* clearing a room = reaching its exit */
function dAdd(r){for(const m of MATS)if(r[m.k])DRUN.haul[m.k]+=r[m.k]}
{const o=startWin;startWin=function(){if(WD&&WD.li==='R'&&DRUN){if(WD.win||WD.dDone)return;WD.dDone=1;const R=DRUN.room;dAdd(DPAY[R.type]||{cinder:2});
  if(R.type==='vault'&&WD.vault.some(v=>v.unl)&&mulberry(DRUN.seed+DRUN.li*31)()<.4)DRUN.haul.star++;
  DRUN.embers+=WD.got||stats.embers||0;DRUN.hp=PL.hp;DRUN.maxHp=PL.maxHp;DRUN.rooms++;sfx('portal');
  if(R.type==='guardian'){dFinish(true);return}
  transition(()=>{mode='depths';dSel=null;playSong('shop')});return}return o()}}
/* death inside the Depths ends the expedition (co-op revive keeps you in) */
{const o=respawn;respawn=function(){if(WD&&WD.li==='R'&&DRUN&&!(typeof coopAlive==='function'&&coopAlive())){dFinish(false,true);return}return o()}}
function dFinish(won,direct){const D=DRUN,k=won||D.insured?1:.5,r={};for(const m of MATS)r[m.k]=Math.floor(D.haul[m.k]*k);
 if(won){r.tokens=250;META.depths.clears=(META.depths.clears||0)+1}META.depths.best=Math.max(META.depths.best||0,won?7:D.li+1);
 DRUN=null;const go=()=>{goCamp();grant(r,won?'THE CRYPT FALLS  -  HAUL BANKED':(k<1?'YOU FELL IN THE DEPTHS  -  HALF THE HAUL KEPT':'INSURED  -  FULL HAUL KEPT'))};if(direct)go();else transition(go)}

/* ---------------- the guardian: THE HOLLOW WARDEN ---------------- */
function wardenInit(b){const cx=b.x+14;b.kind='warden';b.name='THE HOLLOW WARDEN';b.w=22;b.h=34;b.x=cx-11;b.y=b.floorY-110;b.home={x:b.x,y:b.y};b.hp=b.max=b.lag=70;b.orbs=[];b.cnt=0;b.last=''}
function wardenLit(b){return b.st==='stun'||litAt(b.x+b.w/2,b.y+b.h/2,10)}
function updateWarden(dt){const b=WD.boss;if(b.st==='gone')return;b.t2+=dt;b.flash-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;orbTick(b,dt);
 const p=PL,pcx=p.wx,bcx=b.x+b.w/2,P2=b.hp<=b.max/2,hy=b.floorY-96;
 if(b.st==='dormant'){if(!p.dead&&pcx>b.ax0+48){b.st='intro';b.t=2.6;closeGate(b);playSong('boss');sfx('roar');WD.darkT=.7;toast('THE HOLLOW WARDEN','#ff9ad0',3)}return}
 if(b.gate<1)b.gate=Math.min(1,b.gate+dt*3);
 if(b.st==='intro'){b.t-=dt;b.y=lerp(b.y,hy,dt*2);if(b.t<=0){b.st='idle';b.t=1.2;WD.darkT=.5}return}
 if(b.st==='dead'){b.t-=dt;b.orbs.length=0;b.y=lerp(b.y,b.floorY-b.h,dt*2);if(R()<.7)burst(b.x+rr(0,b.w),b.y+rr(0,b.h),3,['#ff9ad0','#ffd27a','#2a1830'],110,{g:60});
  if(b.t<=0){b.st='gone';flash('#ffe6f0',.7);shake(7);WD.darkT=.25;WD.exit={x:(b.gateC+30)*16+8,y:b.floorY,t:0,ap:0};openGate(b);toast('THE WARDEN DROPS THE LANTERN','#ffd27a',3);sfx('portal');
   const bc=mkChest((b.gateC+22)*16+8,b.floorY,2,true);bc.fall=1;bc.fy=b.floorY;bc.y=b.floorY-200;WD.chests.push(bc)}return}
 if(P2&&!b.p2){b.p2=1;b.phase=2;toast('IT STEALS THE LIGHT','#ff9ad0',2.2);flash('#2a1830',.5)}
 if(b.st!=='stun'&&!p.dead&&overlap(b,p))hurtPlayer(1,{x:bcx});
 switch(b.st){
 case'idle':{const tx=clamp(pcx-b.w/2+Math.sin(b.t2*.9)*60,b.ax0+16,b.ax1-16-b.w);b.x+=clamp(tx-b.x,-70*dt,70*dt);b.y=lerp(b.y,hy+Math.sin(b.t2*2.2)*6,dt*3);b.t-=dt;
  if(b.t<=0){const o=pick(['dive','volley','snuff'].filter(x=>x!==b.last));b.last=o;b.st=o;
   if(o==='dive'){b.t=.7;b.tx=pcx;sfx('charge')}else if(o==='volley'){b.t=1.1;const n=P2?7:5;for(let i=0;i<n;i++){const a=Math.PI*(.12+.76*i/(n-1));b.orbs.push({x:bcx,y:b.y+b.h,vx:Math.cos(a)*105,vy:Math.sin(a)*60+30,t:0})}sfx('dash')}
   else{b.t=P2?4.2:3.2;WD.darkT=.88;sfx('roar');toast('THE LIGHT GUTTERS','#c8a0c8',1.4);for(let i=0;i<(P2?2:1);i++){const e=mkEnemy('v',rr(b.ax0+30,b.ax1-30),b.floorY-40);WD.enemies.push(e)}
    if(P2)for(const q of WD.projs)if(q.k==='flare'&&q.stuck&&q.x>b.ax0&&q.x<b.ax1)q.life=Math.min(q.life,.6)}}break}
 case'dive':b.t-=dt;if(b.t>.25){b.x+=clamp(b.tx-b.w/2-b.x,-160*dt,160*dt);b.y=lerp(b.y,hy-20,dt*4)}else{b.y+=(P2?520:440)*dt;if(b.y>=b.floorY-b.h){b.y=b.floorY-b.h;b.st='stun';b.t=P2?1.3:1.7;shake(5);sfx('boom');burst(bcx,b.floorY,18,['#2a1830','#ff9ad0','#ffd27a'],140,{g:300});toast('NOW','#ffd27a',.8)}}break;
 case'stun':b.t-=dt;if(b.t<=0){b.st='idle';b.t=P2?.7:1.1}break;
 case'volley':b.t-=dt;if(b.t<=0){b.st='idle';b.t=P2?.9:1.3}break;
 case'snuff':b.t-=dt;b.y=lerp(b.y,hy-24,dt*2);if(b.t<=0){WD.darkT=.5;b.st='idle';b.t=1}break}}
{const o=updateBoss;updateBoss=function(dt){const b=WD.boss;if(b&&b.kind==='warden'){updateWarden(dt);return}return o(dt)}}
{const o=damageBoss;damageBoss=function(d){const b=WD.boss;if(b&&b.kind==='warden'&&!wardenLit(b)){sfx('clang');hitstop=.02;if(!b.nag||GT-b.nag>3){b.nag=GT;toast('IT HIDES IN THE DARK.  LIGHT IT','#c8a0c8',1.4)}return}
 const r=o(d);if(b&&b.kind==='warden'&&b.hp<=0&&b.st!=='dead'&&b.st!=='gone'){b.st='dead';b.t=2.6}return r}}
{const o=drawBoss;drawBoss=function(){const b=WD.boss;if(b&&b.kind==='warden'){drawWarden(b);drawOrbs(b);return}return o()}}
{const o=gatherLights;gatherLights=function(){const L=o(),b=WD&&WD.boss;if(b&&b.kind==='warden'&&b.st!=='dormant'&&b.st!=='gone')L.push({x:b.x+b.w-2,y:b.y+b.h-10,r:b.st==='stun'?80:46,c:'rgba(255,190,110,.24)'});return L}}
function drawWarden(b){if(b.st==='dormant'||b.st==='gone')return;const x=Math.round(b.x),y=Math.round(b.y),t=GT,lit=wardenLit(b),fl=b.flash>0;
 const robe=fl?'#ffffff':lit?'#4a3058':'#24182e',edge=fl?'#ffffff':lit?'#7a5090':'#3a2848';
 for(let r=0;r<26;r++){const w=Math.round(6+r*.55);rc(ctx,x+11-w,y+6+r,w*2,1,r<2?edge:robe)}
 for(let i=0;i<6;i++){const hx=x+1+i*4,hl=3+Math.round(Math.sin(t*6+i*1.7)*2+2);rc(ctx,hx,y+32,3,hl,robe)}
 rc(ctx,x+5,y,12,9,robe);rc(ctx,x+6,y-1,10,1,edge);rc(ctx,x+7,y+3,8,5,'#0a0610');
 const blink=Math.floor(t*3)%9===0;if(!blink){rc(ctx,x+8,y+5,2,1,lit?'#ffd27a':'#ff6a9a');rc(ctx,x+12,y+5,2,1,lit?'#ffd27a':'#ff6a9a')}
 const lx=x+20,ly=y+20+Math.round(Math.sin(t*2)*2);rc(ctx,lx,ly-6,1,5,'#5a4a3a');rc(ctx,lx-2,ly-1,5,7,'#3a2c24');rc(ctx,lx-1,ly,3,5,Math.floor(t*8)%2?'#ffd27a':'#ffe9a8');
 if(b.st==='dive'&&b.t>.25){ctx.globalAlpha=.35+.25*Math.sin(t*30);rc(ctx,Math.round(b.tx)-1,b.floorY-60,2,60,'#ff9ad0');ctx.globalAlpha=1}
 if(b.st==='stun')for(let i=0;i<3;i++){const a=t*4+i*2.1;rc(ctx,x+11+Math.round(Math.cos(a)*10),y-4+Math.round(Math.sin(a)*3),2,2,'#ffd27a')}}

/* ---------------- the map screen ---------------- */
function dIcon(t,x,y,c){const R2=(a,b,w,h)=>rc(ctx,x+a,y+b,w,h,c);
 if(t==='combat'){R2(1,1,2,2);R2(3,3,2,2);R2(5,5,2,2);R2(7,1,2,2);R2(5,3,2,2);R2(1,7,2,2);R2(7,7,2,2)}
 else if(t==='elite'){R2(2,1,6,5);R2(1,2,8,3);R2(3,6,4,3);rc(ctx,x+3,y+3,1,1,'#140c18');rc(ctx,x+6,y+3,1,1,'#140c18')}
 else if(t==='parkour'){R2(4,1,2,2);R2(3,3,4,1);R2(4,4,2,3);R2(2,7,2,2);R2(6,7,2,2)}
 else if(t==='grapple'){R2(3,0,4,1);R2(2,1,1,3);R2(7,1,1,3);R2(3,4,4,1);R2(4,5,1,4);R2(5,8,2,1)}
 else if(t==='puzzle'){R2(4,0,2,2);R2(2,2,6,1);R2(3,3,4,5);rc(ctx,x+4,y+4,2,3,'#fff2c8');R2(2,8,6,1)}
 else if(t==='trap'){for(let i=0;i<3;i++){R2(1+i*3,6,2,3);R2(1+i*3+.5,4,1,2)}}
 else if(t==='vault'){R2(1,3,8,6);R2(2,1,6,2);rc(ctx,x+4,y+5,2,2,'#140c18')}
 else if(t==='secret'){R2(3,1,4,1);R2(6,2,1,2);R2(4,4,2,2);R2(4,7,2,2)}
 else if(t==='shrine'){R2(4,1,2,4);R2(3,3,4,2);R2(2,6,6,1);R2(3,7,4,2)}
 else if(t==='merchant'){R2(3,1,4,2);R2(2,3,6,6);rc(ctx,x+4,y+5,2,2,'#140c18')}
 else{R2(1,2,8,6);R2(2,1,1,1);R2(5,0,1,2);R2(8,1,1,1);rc(ctx,x+3,y+4,1,1,'#140c18');rc(ctx,x+6,y+4,1,1,'#140c18')}}
function renderDepths(){drawBG('deep',GT*3,0,GT);rc(ctx,0,0,W,H,'rgba(6,5,12,.78)');uiBegin();
 if(!DRUN){if(header('THE FORGOTTEN DEPTHS')){mode='endless';uiEnd();return}dHub();uiEnd();return}
 if(header('THE FORGOTTEN DEPTHS',false)){}
 const D=DRUN,next=dNext(),X0=26,dx=(W-60)/6,Y0=34,hgt=150;
 /* edges */
 D.map.forEach((lay,li)=>lay.forEach(n=>{const x=X0+li*dx,y=Y0+n.y*hgt;for(const j of n.to){const m=D.map[li+1][j],x2=X0+(li+1)*dx,y2=Y0+m.y*hgt,done=li<D.li||(li===D.li&&n.i===D.at);
  const k=Math.max(1,Math.round(Math.hypot(x2-x,y2-y)/4));for(let s=1;s<k;s++)if(s%2)rc(ctx,Math.round(x+(x2-x)*s/k)+5,Math.round(y+(y2-y)*s/k)+5,1,1,done?'#8a6a4a':'#3a2c40')}}));
 /* nodes */
 D.map.forEach((lay,li)=>lay.forEach(n=>{const x=Math.round(X0+li*dx),y=Math.round(Y0+n.y*hgt),avail=next.includes(n),here=li===D.li&&n.i===D.at,past=li<D.li||here,T=DRT[n.t],st=avail?btn('dn'+li+'_'+n.i,x-4,y-4,18,18):{hov:false,hit:false};
  panel(x-4,y-4,18,18,here?'#3a2a20':avail&&st.hov?'#2a2034':'#141018',here?'#ffd27a':avail?T.c:past?'#5a4a40':'#2a2132');
  const showT=n.t==='secret'&&!n.seen?'secret':n.t;dIcon(showT,x,y,avail||here?T.c:past?'#6a5a50':'#4a3e52');
  if(avail&&st.hov){dSel=n}if(st.hit&&!dModal){sfx('select');dEnter(n)}}));
 /* info */
 const s=dSel&&next.includes(dSel)?dSel:null;panel(10,194,W-20,50,'#120d18',UIC.edge);
 if(s){const T=DRT[s.t],R=s.room&&DROOMS.find(r=>r.id===s.room);txt(ctx,T.n,18,201,T.c);txs(ctx,s.t==='secret'?'A PASSAGE NOBODY MAPPED.':R?R.n:(s.t==='merchant'?'TRADE EMBERS FOR KEYS, HEARTS OR INSURANCE.':'A QUIET FLAME. REST, OR MAKE AN OFFERING.'),18,213,'#cfc2b8');
  const p=DPAY[s.t];if(p)txs(ctx,'CLEAR: '+MATS.filter(m=>p[m.k]).map(m=>'+'+p[m.k]+' '+m.n).join('  '),18,223,'#a8885a')}
 else txs(ctx,next.length?'PICK A DOOR.  THE ICONS SAY WHAT WAITS, NOT HOW HARD IT IS.':'',18,201,'#857786');
 /* run status */
 txs(ctx,'HEARTS '+(D.hp==null?'FULL':D.hp+'/'+(D.maxHp||'?'))+'    KEYS '+D.keys+'    EMBERS '+D.embers+(D.insured?'    INSURED':''),18,234,'#cfc2b8');
 let X=W-150;txs(ctx,'HAUL',X,234,'#d8b070');X+=22;for(const m of MATS){rc(ctx,X,234,4,4,m.c);txs(ctx,String(D.haul[m.k]),X+6,234,m.c);X+=30}
 if(sbtn('dleave',W-92,250,82,14,'ABANDON',{col:'#c88a8a'})&&!dModal){if(confirm('Abandon the expedition? You keep half the haul.'))dFinish(false)}
 if(dModal)dEvent();
 if(dMsg&&GT-dMsg[1]<2.4)txsC(ctx,dMsg[0],W/2,180,'#ffd27a');
 uiEnd()}
function dHub(){const x=40,w=W-80;panel(x,30,w,206,'#15111d','#2e2840');txt(ctx,'THE FORGOTTEN DEPTHS',x+12,40,'#ff9ad0');
 wrap('BELOW THE CAMP THE LAMPLIGHTERS BUILT ROOMS NOBODY REMEMBERS. PICK A ROUTE THROUGH SIX LAYERS AND BREAK THE WARDEN ON THE SEVENTH. YOUR HEARTS CARRY BETWEEN ROOMS. FALL, AND YOU KEEP HALF OF WHAT YOU CARRIED.',Math.floor((w-24)/4)).forEach((l,i)=>txs(ctx,l,x+12,54+i*8,'#a89aa8'));
 const D=progMeta().depths;txs(ctx,'EXPEDITIONS  '+(D.runs||0)+'     WARDENS BROKEN  '+(D.clears||0)+'     DEEPEST  '+(D.best?'LAYER '+D.best:'-'),x+12,100,'#cfc2b8');
 txs(ctx,'ROOMS',x+12,116,UIC.gold);txs(ctx,'COMBAT, ELITE, PARKOUR, GRAPPLE, LANTERN, TRAP, VAULT, SECRET, MERCHANT, SHRINE, GUARDIAN',x+40,116,'#968896');
 txs(ctx,'REWARDS',x+12,128,UIC.gold);txs(ctx,'CINDER AND GLOWGLASS FROM EVERY ROOM. STARSILVER FROM VAULTS AND THE WARDEN.',x+46,128,'#968896');
 txs(ctx,'BUILD',x+12,140,UIC.gold);txs(ctx,'NO POWERS ARE HANDED OUT DOWN THERE. BRING YOUR RELICS AND CHARMS FROM THE FORGE.',x+40,140,'#968896');
 if(!dReady()){txs(ctx,'YOU NEED THE LANTERN FLARE AND THE HOOK FIRST.',x+12,176,'#c88a8a')}
 else{if(sbtn('dgo',x+20,192,150,20,'DESCEND',{col:'#ff9ad0'})){sfx('select');auInit();dStart(false)}
  if(sbtn('dday',x+w-170,192,150,20,"TODAY'S DEPTHS",{col:'#9af0ff'})){sfx('select');auInit();dStart(true)}}}
function dEvent(){const D=DRUN,x=W/2-130,y=60,w=260,h=110;rc(ctx,0,0,W,H,'rgba(4,3,8,.55)');panel(x,y,w,h,'#17111e','#ffd27a');
 const done=()=>{dModal=null};
 if(dModal==='merchant'){txt(ctx,'THE LOST MERCHANT',x+10,y+8,'#ffd84a');txs(ctx,'EMBERS '+D.embers,x+w-70,y+9,'#ffd27a');
  const it=[['IRON KEY',25,()=>{D.keys++}],['MEND 2 HEARTS',15,()=>{D.hp=Math.min(D.maxHp||5,(D.hp==null?99:D.hp)+2)}],['INSURE THE HAUL',40,()=>{D.insured=true}]];
  it.forEach(([n,c,f],i)=>{const off=D.embers<c||(n==='INSURE THE HAUL'&&D.insured)||(n==='MEND 2 HEARTS'&&(D.hp==null||D.hp>=(D.maxHp||5)));if(sbtn('dm'+i,x+10,y+24+i*20,w-20,16,n+'   '+c+' EMBERS',{off})){D.embers-=c;f();sfx('buy');dMsg=[n,GT]}})}
 else{txt(ctx,'A QUIET FLAME',x+10,y+8,'#7affd0');
  if(sbtn('ds0',x+10,y+26,w-20,16,'REST  -  MEND TO FULL',{})){D.hp=D.maxHp||D.hp;sfx('heart');dMsg=['RESTED',GT];done();return}
  const can=D.hp!=null&&D.hp>2;if(sbtn('ds1',x+10,y+48,w-20,16,'OFFERING  -  LOSE 2 HEARTS, +3 GLOWGLASS',{off:!can})){D.hp-=2;D.haul.glass+=3;sfx('relic');dMsg=['THE FLAME ACCEPTS',GT];done();return}}
 if(sbtn('dmx',x+w/2-40,y+h-20,80,14,'MOVE ON',{})){done()}}
/* co-op: the Depths are solo until the co-op update; guests don't follow the host in */
if(typeof netFollow==='function'){const o=netFollow;netFollow=function(li,fl){if(li==='R'){toast('YOUR HOST WENT INTO THE DEPTHS.  CO-OP DEPTHS COME NEXT UPDATE','#c8a0c8',3);return}return o(li,fl)}}
"""


def apply(rep):
    js = DEPTHS_JS.replace('__ROOMS__', json.dumps(ROOMS, separators=(',', ':')))
    rep("if(mode==='charms'){renderCharms();drawFade();return}",
        "if(mode==='depths'){renderDepths();drawFade();return}if(mode==='charms'){renderCharms();drawFade();return}", 'depths: render route')
    rep("mode==='charms'||mode==='forge'", "mode==='charms'||mode==='depths'||mode==='forge'", 'depths: update route')
    rep("if(sbtn('endgo',x+w/2-60,196,120,20,'BEGIN THE DESCENT',{col:'#9af0ff'})){sfx('select');auInit();transition(()=>startEndless())}",
        "if(sbtn('endgo',x+w/2-60,196,120,20,'BEGIN THE DESCENT',{col:'#9af0ff'})){sfx('select');auInit();transition(()=>startEndless())}"
        "if(typeof renderDepths==='function'&&sbtn('todepths',x+w-132,36,120,14,'FORGOTTEN DEPTHS >',{col:'#ff9ad0'})){sfx('select');mode='depths'}", 'depths: entry on endless screen')
    rep("{k:'well',c:39,n:'ENDLESS LANTERN',", "{k:'well',c:39,n:'ENDLESS & DEPTHS',", 'depths: camp label')
    rep("\nlet hudTok=0;", "\n" + js + "\nlet hudTok=0;", 'depths block')
