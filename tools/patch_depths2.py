# THE FORGOTTEN DEPTHS — strata 2 and 3 (expansion step 6, docs/EXPANSION_PLAN.md §4)
#  - 18 more hand-painted rooms + 2 guardian arenas (stratum tag s=2 / s=3), all reach()-checked at build
#  - three strata of 7 layers; a Rest Lantern between strata: bank the haul and climb out, or push deeper
#  - THE CHAIN ABBESS (s2): swings on a chain over spike strips; slams down, rings bells, lashes the room
#  - THE DEEP CHOIR (s3): the arena itself changes shape at 2/3 and 1/3 health
#  - modifiers (seeded per stratum): DIM, BRITTLE, GALE, HUNTED
#  - HEAT 0-10, unlocked one step per guardian broken at your current heat: more modifiers, tougher foes, more yield
#  Co-op: heat + stratum ride 'dstart', push-deeper sends 'dstrat', banking at the rest sends 'dbank'.
#  New guardian state rides the existing boss snapshot (prim fields); bells ride 'wo' like the Warden's orbs.
import json
import patch_depths as D

room, fill, put = D.room, D.fill, D.put
NEW = []


def add(id, type, name, g, s, **k):
    D.add(id, type, name, g, s=s, **k)
    NEW.append(D.ROOMS[-1])


# ======================================================================= STRATUM 2 — THE CHAIN WORKS
# 1. THE FOUNDRY (combat)
g = room(50)
fill(g, 8, 8, 0, 5, '#'); fill(g, 41, 41, 0, 5, '#')
fill(g, 12, 15, 11, 11, '='); fill(g, 22, 27, 9, 9, '='); fill(g, 34, 37, 11, 11, '=')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 45, 14, 't'); put(g, 47, 14, 'E')
for c, r in [(13, 10), (24, 8), (25, 8), (35, 10)]: put(g, c, r, 'o')
add('foundry', 'combat', 'THE FOUNDRY', g, 2,
    gaunt=[dict(c0=9, c1=40, r0=6, r1=14, gates=[8, 41], reward=[25, 14],
                waves=[[['m', 14, 14], ['m', 36, 14], ['w', 25, 6]], [['c', 12, 14], ['k', 25, 14], ['c', 38, 14]], [['k', 15, 14], ['w', 20, 6], ['w', 30, 6], ['k', 35, 14]]])])

# 2. THE CHAIN HALL (grapple)
g = room(60)
fill(g, 8, 51, 15, 17, '.'); fill(g, 8, 51, 17, 17, '^')
for c in (12, 18, 24, 30, 36, 42, 48): put(g, c, 8, 'r')
fill(g, 29, 31, 13, 17, '#')
for c, r in [(15, 10), (21, 10), (27, 10), (33, 10), (39, 10), (45, 10)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 56, 14, 'E')
add('chainhall', 'grapple', 'THE CHAIN HALL', g, 2, needs=['hook'], tip='SWING.  THE FLOOR IS NOT A FLOOR.')

# 3. THE BELL SHAFT (parkour, key)
g = room(40)
fill(g, 6, 33, 14, 14, '^')
for c0, top in [(6, 12), (11, 10), (16, 8), (21, 10), (26, 12), (31, 12)]: fill(g, c0, c0 + 2, top, 14, '#')
fill(g, 15, 19, 4, 4, '='); put(g, 17, 3, 'K')
for c, r in [(7, 10), (12, 8), (17, 6), (22, 8), (27, 10)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 37, 14, 'E')
add('bellshaft', 'parkour', 'THE BELL SHAFT', g, 2)

# 4. THE COGWORKS (trap)
g = room(52)
fill(g, 7, 44, 15, 17, '.'); fill(g, 7, 44, 17, 17, '^')
fill(g, 8, 9, 13, 13, 'x'); fill(g, 13, 15, 12, 12, '='); fill(g, 19, 20, 12, 12, 'x'); fill(g, 24, 25, 11, 11, 'x')
fill(g, 29, 31, 11, 11, '='); fill(g, 35, 36, 12, 12, 'x'); fill(g, 40, 41, 13, 13, 'x')
put(g, 27, 7, 'b'); put(g, 17, 6, 'b')
for c, r in [(8, 11), (14, 10), (20, 10), (24, 9), (30, 9), (36, 10), (41, 11)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 49, 14, 'E')
add('cogworks', 'trap', 'THE COGWORKS', g, 2, tip='DO NOT STOP ON THE RUSTED PLATES.')

# 5. THE CISTERN (lantern puzzle)
g = room(52)
fill(g, 9, 22, 15, 17, '.'); fill(g, 9, 22, 17, 17, '^'); fill(g, 9, 22, 13, 13, '~')
fill(g, 36, 36, 0, 10, '#'); fill(g, 36, 36, 11, 14, 'd'); put(g, 30, 14, 'L')
for c in (12, 16, 20): put(g, c, 12, 'o')
put(g, 28, 13, 'o'); put(g, 44, 13, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 49, 14, 'E')
add('cistern', 'puzzle', 'THE CISTERN', g, 2, dark=.66, needs=['flare', 'stake'],
    tip='FLARE THE BRIDGE.  THEN FEED THE SOCKET.')

# 6. THE KENNELS (elite)
g = room(46)
fill(g, 7, 7, 0, 5, '#'); fill(g, 38, 38, 0, 5, '#')
fill(g, 13, 16, 11, 11, '='); fill(g, 29, 32, 11, 11, '=')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 41, 14, 't'); put(g, 43, 14, 'E')
for c, r in [(14, 10), (31, 10)]: put(g, c, r, 'o')
add('kennels', 'elite', 'THE KENNELS', g, 2, elite=True,
    gaunt=[dict(c0=8, c1=37, r0=6, r1=14, gates=[7, 38], reward=[23, 14],
                waves=[[['c', 23, 14]], [['w', 15, 7], ['c', 30, 14]], [['k', 13, 14], ['c', 33, 14], ['w', 23, 6]]])])

# 7. THE RELIQUARY (vault)
g = room(48)
fill(g, 30, 42, 3, 3, '#'); fill(g, 42, 42, 3, 10, '#'); fill(g, 26, 42, 10, 10, '#')
fill(g, 30, 30, 3, 5, '#'); fill(g, 30, 30, 6, 9, '|')
fill(g, 21, 23, 12, 12, '=')
for c, r in [(33, 8), (37, 8), (40, 8), (22, 11), (27, 9)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 45, 14, 'E')
add('reliquary', 'vault', 'THE RELIQUARY', g, 2, chests=[[34, 9, 1], [39, 9, 2]], tip='A KEY OPENS THE SEAL.')

# 8. THE OSSUARY (secret)
g = room(36)
fill(g, 11, 11, 0, 8, '#'); fill(g, 25, 25, 0, 8, '#')
for c in (6, 15, 21, 30): put(g, c, 14, 't')
for c, r in [(8, 12), (13, 11), (17, 10), (19, 10), (23, 11), (28, 12)]: put(g, c, r, 'o')
put(g, 18, 14, 'i'); put(g, 18, 9, 'h')
put(g, 2, 14, 'P'); put(g, 33, 14, 'E')
add('ossuary', 'secret', 'THE OSSUARY', g, 2, chests=[[22, 14, 1]],
    hints=['THEY HUNG THE BELLS SO THE DEEP WOULD KNOW WHEN SOMEONE CAME DOWN. THE ABBESS STILL RINGS THEM.'])

# 9. THE SLAG RUN (combat, open)
g = room(58)
fill(g, 24, 31, 15, 17, '.'); fill(g, 24, 31, 17, 17, '^'); fill(g, 26, 29, 12, 12, '=')
fill(g, 40, 43, 12, 14, '#')
for k, c, r in [('m', 12, 14), ('s', 18, 14), ('k', 36, 14), ('w', 28, 7), ('c', 48, 14), ('b', 42, 8)]: put(g, c, r, k)
for c, r in [(27, 11), (28, 11), (41, 11), (52, 13), (15, 13)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 5, 14, 't'); put(g, 53, 14, 't'); put(g, 55, 14, 'E')
add('slagrun', 'combat', 'THE SLAG RUN', g, 2, chests=[[50, 14, 1]])

# 10. THE BELFRY (guardian: THE CHAIN ABBESS)
a = room(18)
put(a, 2, 14, 'P'); put(a, 5, 14, 't'); put(a, 12, 14, 't')
for c in (8, 10, 14): put(a, c, 13, 'o')
b = room(40)
fill(b, 39, 39, 0, 14, '#')
fill(b, 6, 13, 14, 14, '^'); fill(b, 26, 33, 14, 14, '^')
fill(b, 8, 11, 11, 11, '='); fill(b, 28, 31, 11, 11, '=')
for c in (10, 20, 30): put(b, c, 7, 'r')
put(b, 20, 14, 'H')
add('belfry', 'guardian', 'THE BELFRY', a, 2, rows2=D.rows(b), boss='abbess')

# ======================================================================= STRATUM 3 — THE CHOIR DEEP
# 11. THE NAVE (combat)
g = room(54)
fill(g, 8, 8, 0, 5, '#'); fill(g, 45, 45, 0, 5, '#')
fill(g, 12, 16, 11, 11, '='); fill(g, 24, 29, 8, 8, '='); fill(g, 37, 41, 11, 11, '=')
fill(g, 20, 21, 13, 14, '#'); fill(g, 32, 33, 13, 14, '#')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 49, 14, 't'); put(g, 51, 14, 'E')
for c, r in [(14, 10), (26, 7), (27, 7), (39, 10)]: put(g, c, r, 'o')
add('nave', 'combat', 'THE NAVE', g, 3,
    gaunt=[dict(c0=9, c1=44, r0=6, r1=14, gates=[8, 45], reward=[27, 14],
                waves=[[['v', 16, 8], ['v', 38, 8], ['m', 26, 14]], [['k', 14, 14], ['k', 40, 14], ['w', 27, 5]], [['c', 12, 14], ['v', 22, 7], ['v', 32, 7], ['k', 27, 14], ['c', 42, 14]]])])

# 12. THE ORGAN PIPES (parkour)
g = room(46)
fill(g, 6, 39, 14, 14, '^')
for c0, top in [(6, 12), (10, 10), (14, 8), (18, 6), (23, 8), (27, 10), (31, 8), (35, 11)]: fill(g, c0, c0 + 1, top, 14, '#')
put(g, 18, 5, 'x'); put(g, 19, 5, 'x')
for c, r in [(7, 10), (11, 8), (15, 6), (19, 3), (24, 6), (28, 8), (32, 6), (36, 9)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 43, 14, 'E')
add('organ', 'parkour', 'THE ORGAN PIPES', g, 3, tip='EVERY PIPE IS A NOTE.  MIND THE GAPS BETWEEN THEM.')

# 13. THE CHOIR LOFT (grapple)
g = room(62)
fill(g, 7, 54, 15, 17, '.'); fill(g, 7, 54, 17, 17, '^')
for c in (11, 17, 23, 35, 41, 47, 52): put(g, c, 8, 'r')
fill(g, 27, 31, 11, 11, 'x')
for c, r in [(14, 10), (20, 10), (29, 9), (38, 10), (44, 10), (50, 10)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 58, 14, 'E')
add('loft', 'grapple', 'THE CHOIR LOFT', g, 3, needs=['hook'], tip='THE MIDDLE PEW WILL NOT HOLD YOU LONG.')

# 14. THE HYMNAL (lantern puzzle, two doors)
g = room(56)
fill(g, 14, 14, 0, 10, '#'); fill(g, 14, 14, 11, 14, 'd'); put(g, 10, 14, 'L')
fill(g, 22, 26, 12, 14, '#'); fill(g, 30, 33, 9, 9, '=')
fill(g, 38, 38, 0, 10, '#'); fill(g, 38, 38, 11, 14, 'd'); put(g, 32, 8, 'L')
for c, r in [(6, 13), (19, 13), (24, 11), (31, 8), (46, 13)]: put(g, c, r, 'o')
put(g, 50, 12, 'v')
put(g, 2, 14, 'P'); put(g, 53, 14, 'E')
add('hymnal', 'puzzle', 'THE HYMNAL', g, 3, dark=.68, needs=['stake'], tip='ONE LANTERN.  TWO DOORS.  CARRY IT.')

# 15. THE REQUIEM (trap)
g = room(58)
fill(g, 8, 49, 0, 8, '#'); fill(g, 8, 49, 9, 9, '^')
for c in (12, 18, 24, 30, 36, 42): fill(g, c, c + 1, 14, 14, '^')
fill(g, 27, 28, 11, 11, 'x')
put(g, 21, 12, 'b'); put(g, 39, 12, 'b')
for c in (15, 21, 27, 33, 39, 45): put(g, c, 13, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 53, 14, 't'); put(g, 55, 14, 'E')
add('requiem', 'trap', 'THE REQUIEM', g, 3, tip='LOWER STILL.  THE CEILING SINGS TOO.')

# 16. THE CANTOR'S STALL (elite)
g = room(48)
fill(g, 7, 7, 0, 5, '#'); fill(g, 40, 40, 0, 5, '#')
fill(g, 12, 15, 11, 11, '='); fill(g, 22, 25, 8, 8, '='); fill(g, 32, 35, 11, 11, '=')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 43, 14, 't'); put(g, 45, 14, 'E')
for c, r in [(13, 10), (23, 7), (34, 10)]: put(g, c, r, 'o')
add('cantor', 'elite', "THE CANTOR'S STALL", g, 3, elite=True,
    gaunt=[dict(c0=8, c1=39, r0=6, r1=14, gates=[7, 40], reward=[24, 14],
                waves=[[['k', 24, 14], ['v', 24, 6]], [['c', 14, 14], ['c', 34, 14], ['v', 18, 7]], [['k', 12, 14], ['k', 36, 14], ['v', 24, 5], ['w', 30, 6]]])])

# 17. THE SANCTUM (vault, ring approach)
g = room(52)
fill(g, 34, 46, 3, 3, '#'); fill(g, 46, 46, 3, 10, '#'); fill(g, 30, 46, 10, 10, '#')
fill(g, 34, 34, 3, 5, '#'); fill(g, 34, 34, 6, 9, '|')
fill(g, 10, 28, 15, 17, '.'); fill(g, 10, 28, 17, 17, '^')
fill(g, 14, 16, 12, 12, '='); fill(g, 21, 23, 11, 11, '=')
for c, r in [(15, 11), (22, 10), (37, 8), (41, 8), (44, 8), (31, 9)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 49, 14, 'E')
add('sanctum', 'vault', 'THE SANCTUM', g, 3, chests=[[38, 9, 2], [43, 9, 2]], tip='A KEY OPENS THE SEAL.')

# 18. THE ECHO (secret)
g = room(38)
fill(g, 9, 9, 0, 9, '#'); fill(g, 28, 28, 0, 9, '#'); fill(g, 16, 21, 10, 10, '=')
for c in (5, 13, 24, 33): put(g, c, 14, 't')
for c, r in [(11, 12), (15, 11), (18, 9), (19, 9), (22, 11), (26, 12)]: put(g, c, r, 'o')
put(g, 18, 14, 'i'); put(g, 19, 14, 'h')
put(g, 2, 14, 'P'); put(g, 35, 14, 'E')
add('echo', 'secret', 'THE ECHO', g, 3, chests=[[23, 14, 2]],
    hints=['THE CHOIR WAS NEVER A CHOIR. IT IS ONE VOICE, SINGING ITSELF INTO ENOUGH SHAPES TO FILL THE DARK.'])

# 19. THE DESCANT (parkour, key)
g = room(48)
fill(g, 8, 39, 15, 17, '.'); fill(g, 8, 39, 17, 17, '^')
fill(g, 9, 11, 12, 12, '='); fill(g, 15, 17, 10, 10, '='); fill(g, 21, 23, 8, 8, '=')
fill(g, 27, 29, 10, 10, 'x'); fill(g, 33, 35, 12, 12, '=')
fill(g, 20, 24, 4, 4, '='); put(g, 22, 3, 'K')
for c, r in [(10, 11), (16, 9), (22, 7), (28, 9), (34, 11)]: put(g, c, r, 'o')
put(g, 2, 14, 'P'); put(g, 4, 14, 't'); put(g, 45, 14, 'E')
add('descant', 'parkour', 'THE DESCANT', g, 3)

# 20. THE CHOIR HALL (guardian: THE DEEP CHOIR) — the arena's other two shapes are applied at runtime
a = room(18)
put(a, 2, 14, 'P'); put(a, 5, 14, 't'); put(a, 12, 14, 't')
for c in (8, 10, 14): put(a, c, 13, 'o')
b = room(40)
fill(b, 39, 39, 0, 14, '#')
fill(b, 6, 9, 11, 11, '='); fill(b, 17, 21, 11, 11, '='); fill(b, 29, 32, 11, 11, '=')
put(b, 20, 14, 'H')
add('choirhall', 'guardian', 'THE CHOIR HALL', a, 3, rows2=D.rows(b), boss='choir')

for rm in NEW:
    ok, lost = D.reach(rm)
    assert ok, 'DEPTHS ROOM NOT COMPLETABLE: ' + rm['id']
    assert not lost, 'DEPTHS KEY UNREACHABLE in ' + rm['id'] + ': ' + str(lost)

# the Choir's two later arena shapes (arena-relative cols, rows) — every shape must stay completable
CHOIR_LAY = [
    [],
    [[10, 11, 11, 14, 1], [24, 25, 11, 14, 1], [15, 20, 8, 8, 2]],
    [[2, 33, 14, 14, 3], [3, 7, 11, 11, 2], [11, 14, 11, 11, 2], [18, 21, 11, 11, 2], [25, 28, 11, 11, 2], [32, 36, 11, 11, 2]],
]
_base = [list(x) for x in D.rows(b)]
for i, L in enumerate(CHOIR_LAY[1:], 1):
    gg = [r[:] for r in _base]
    # layout 2 removes the base one-way platforms (they are cleared by the runtime too)
    if i == 2:
        for r in range(18):
            for c in range(40):
                if gg[r][c] == '=':
                    gg[r][c] = '.'
    for c0, c1, r0, r1, v in L:
        fill(gg, c0, c1, r0, r1, {1: '#', 2: '=', 3: '^'}[v])
    test = dict(id='choir-lay%d' % i, type='guardian', rows=D.rows(a), rows2=[''.join(x) for x in gg])
    ok, _ = D.reach(test)
    assert ok, 'CHOIR LAYOUT %d NOT COMPLETABLE' % i

JS = r"""
/* ============================== DEPTHS STRATA 2-3 (tools/patch_depths2.py) ============================== */
const DSTRAT=[null,{n:'THE LAMPLIT WARRENS',c:'#ff9ad0'},{n:'THE CHAIN WORKS',c:'#e8d080'},{n:'THE CHOIR DEEP',c:'#9af0ff'}];
const DGUARD={1:'crypt',2:'belfry',3:'choirhall'};
const DMODS={dim:{n:'DIM',d:'LIGHT SHRINKS. FLARES MATTER.',c:'#a89acf'},brittle:{n:'BRITTLE',d:'EVERY LEDGE CRUMBLES.',c:'#c8a080'},gale:{n:'GALE',d:'GUSTS SWEEP THE ROOMS.',c:'#cfefff'},hunted:{n:'HUNTED',d:'SOMETHING FOLLOWS YOU DOWN.',c:'#ff6a8a'}};
const CHOIR_LAY=__LAY__;
let dHeat=0,dParse=false;
function dS(){return DRUN&&DRUN.stratum||1}
function dMod(k){return!!(DRUN&&DRUN.mods&&DRUN.mods.includes(k))}
function dHpMul(){return DRUN?(1+.3*(dS()-1))*(1+.07*(DRUN.heat||0)):1}
function dRollMods(D){const rng=mulberry(D.seed+D.stratum*131+(D.heat||0)),n=Math.min(3,(D.stratum-1)+Math.floor((D.heat||0)/4)),k=Object.keys(DMODS),out=[];
 while(out.length<n&&k.length)out.push(k.splice(Math.floor(rng()*k.length),1)[0]);return out}
function dFresh(D){D.stratum=D.stratum||1;D.heat=D.heat||0;D.banked=D.banked||{cinder:0,glass:0,star:0,tokens:0};D.mods=dRollMods(D)}
/* ---- the map now knows its stratum ---- */
dBuild=function(seed,S){S=S||1;const rng=mulberry(seed),pick=a=>a[Math.floor(rng()*a.length)],used={},sOf=r=>r.s||1;
 const pool=t=>DROOMS.filter(r=>r.type===t&&sOf(r)===S&&!used[r.id]&&dHas(r));
 const any=()=>{const ok=r=>!['guardian','secret','vault'].includes(r.type)&&dHas(r);let p=DROOMS.filter(r=>ok(r)&&sOf(r)===S&&!used[r.id]);if(!p.length)p=DROOMS.filter(r=>ok(r)&&sOf(r)<=S&&!used[r.id]);if(!p.length)p=DROOMS.filter(ok);return p};
 const bag=[['combat','parkour','combat'],['combat','parkour','puzzle','grapple','trap'],['elite','puzzle','trap','grapple','combat'],['vault','combat','parkour','puzzle','trap'],['elite','combat','trap','grapple','parkour'],['combat','puzzle','parkour','elite']];
 const counts=[2,3,3,2,3,2],L=[];
 for(let li=0;li<6;li++){const lay=[];for(let i=0;i<counts[li];i++){let t=pick(bag[li]),p=pool(t);
   if(li>=1&&rng()<.13&&pool('secret').length){t='secret';p=pool('secret')}
   if(!p.length)p=any();const r=pick(p);used[r.id]=1;lay.push({t:r.type,room:r.id})}L.push(lay)}
 L[2+Math.floor(rng()*2)].push({t:'merchant'});L[4+Math.floor(rng()*2)].push({t:'shrine'});
 L.push([{t:'guardian',room:DGUARD[S]}]);
 L.forEach((lay,li)=>lay.forEach((n,i)=>{n.li=li;n.i=i;n.y=(i+.5)/lay.length;n.to=[]}));
 for(let li=0;li<L.length-1;li++){const A=L[li],B=L[li+1];for(const n of A){const s=B.slice().sort((p,q)=>Math.abs(p.y-n.y)-Math.abs(q.y-n.y));n.to.push(s[0].i);if(s[1]&&rng()<.55)n.to.push(s[1].i)}
  for(const m of B)if(!A.some(n=>n.to.includes(m.i))){const n=A.slice().sort((p,q)=>Math.abs(p.y-m.y)-Math.abs(q.y-m.y))[0];n.to.push(m.i)}}
 return L};
{const o=dStart;dStart=function(daily){const had=DRUN;o(daily);if(DRUN&&DRUN!==had){DRUN.heat=Math.min(dHeat,progMeta().depths.heatMax||0);dFresh(DRUN);if(DRUN.mods.length)setTimeout(()=>toast('MODIFIERS: '+DRUN.mods.map(k=>DMODS[k].n).join('  '),'#c8a0c8',3),400)}}}
{const o=dJoin;dJoin=function(d){o(d);if(DRUN){DRUN.stratum=d.stratum||1;DRUN.heat=d.heat||0;dFresh(DRUN)}}}
/* the host's heat travels with the map */
{const o=netSend;netSend=function(m,ex){if(m&&m.t==='dstart'&&m.heat==null){m.heat=Math.min(dHeat,progMeta().depths.heatMax||0);m.stratum=1}
 if(m&&m.t==='s'&&WD&&WD.boss&&(WD.boss.kind==='abbess'||WD.boss.kind==='choir'))m.wo=WD.boss.orbs.map(q=>[Math.round(q.x),Math.round(q.y),Math.round(q.vx),Math.round(q.vy),Math.round(q.t*100)/100]);return o(m,ex)}}
{const o=netRecv;netRecv=function(d,c){if(d&&(d.t==='dstrat'||d.t==='dbank')){const id=d.from||c.peer;if(NET.role==='host'){netSend(d,c);return}if(id===(NET.peer&&NET.peer.id)||!DRUN)return;
  if(d.t==='dstrat')dPush(d.map.map((l,li)=>l.map((n,i)=>Object.assign({},n,{li,i,y:(i+.5)/l.length}))));else dFinish(true,false,true);return}
 if(d&&d.t==='s'&&d.wo&&NET.role==='guest'&&WD&&WD.boss&&(WD.boss.kind==='abbess'||WD.boss.kind==='choir')&&d.li===WD.li)WD.boss.orbs=d.wo.map(a=>({x:a[0],y:a[1],vx:a[2],vy:a[3],t:a[4]}));
 return o(d,c)}}
/* ---- loading a room: stratum title, darkness, modifiers ---- */
{const o=dLoad;dLoad=function(R){o(R);const S=dS(),L=XLV.R;L.sub=DSTRAT[S].n+'  -  '+(DRUN.li+1)+' / 7';L.dark=Math.min(.86,(L.dark||.42)+.05*(S-1)+(dMod('dim')?.18:0))}}
{const o=mkEnemy;mkEnemy=function(k,cx,cy){const e=o(k,cx,cy);if(DRUN&&(dParse||(WD&&WD.li==='R'))){const m=dHpMul();if(m>1){e.hp=Math.ceil(e.hp*m);e.max=e.hp}}return e}}
{const o=parseLevel;parseLevel=function(li){dParse=li==='R';let wd;try{wd=o(li)}finally{dParse=false}if(li!=='R'||!wd.rows||!DRUN)return wd;const R0=DRUN.room||{};
 if(dMod('brittle')&&R0.type!=='guardian')for(let i=0;i<wd.grid.length;i++)if(wd.grid[i]===2){wd.grid[i]=4;wd.crumbles.set(i,{c:i%wd.w,r:Math.floor(i/wd.w),st:0,t:0,fade:1})}
 if(wd.boss){if(R0.boss==='abbess')abbessInit(wd.boss);else if(R0.boss==='choir')choirInit(wd.boss);const m=1+.05*(DRUN.heat||0);wd.boss.hp=wd.boss.max=wd.boss.lag=Math.round(wd.boss.max*m)}
 wd._hunt=dMod('hunted')&&R0.type!=='guardian'?7:0;return wd}}
/* GALE: a gust every nine seconds, alternating direction (a virtual wind cell under the player) */
function dGust(){if(!dMod('gale')||!WD||WD.li!=='R')return 0;const k=GT%9;return k>7.2?(Math.floor(GT/9)%2?1:-1):0}
{const o=windAt;windAt=function(x,y){const g=dGust();if(g)return{dx:g};return o(x,y)}}
{const o=step;step=function(dt){o(dt);if(!WD||WD.li!=='R'||mode!=='play'||!DRUN)return;
 if(dMod('gale')){const k=GT%9,dir=Math.floor(GT/9)%2?1:-1;if(k>6.4&&k<7.2&&!WD._gw){WD._gw=1;toast(dir>0?'GUST  >>':'<<  GUST','#cfefff',.9)}if(k<1)WD._gw=0;
  if(k>7.2&&R()<dt*40)part({x:CX+(dir>0?0:W)+rr(-10,10),y:CY+rr(10,H-10),vx:dir*rr(200,320),vy:rr(-10,10),life:rr(.5,1),c:'#cfefff',add:true})}
 if(WD._hunt>0&&!dGuest()){WD._hunt-=dt;if(WD._hunt<=0){const e=mkEnemy('v',PL.wx-110*(PL.face||1),PL.wy-60);e.hp=e.max=e.hp+2;e.hunter=1;WD.enemies.push(e);toast('IT FOUND YOU','#ff6a8a',1.4);sfx('roar')}}}}
/* ---- strata: a guardian falling either opens the Rest Lantern or ends a full descent ---- */
function dRest(direct){const go=()=>{mode='depths';dSel=null;dModal='rest';playSong('shop')};if(direct)go();else transition(go)}
function dPush(map){const D=DRUN;for(const m of MATS){D.banked[m.k]+=D.haul[m.k];D.haul[m.k]=0}D.stratum++;D.map=map||dBuild(D.seed+D.stratum*7919,D.stratum);
 D.li=-1;D.at=null;D.mods=dRollMods(D);D.hp=D.maxHp||D.hp;D.keys=0;dModal=null;dSel=null;for(const k in DV)delete DV[k];
 if(!map&&dParty())netSend({t:'dstrat',map:D.map.map(l=>l.map(n=>({t:n.t,room:n.room,to:n.to})))});
 toast(DSTRAT[D.stratum].n,DSTRAT[D.stratum].c,3);if(D.mods.length)setTimeout(()=>toast('MODIFIERS: '+D.mods.map(k=>DMODS[k].n).join('  '),'#c8a0c8',3),1200);sfx('portal')}
dFinish=function(won,direct,rest){const D=DRUN;if(!D)return;const S=D.stratum||1;D.banked=D.banked||{cinder:0,glass:0,star:0,tokens:0};const M=progMeta().depths;
 if(won&&!rest){D.banked.tokens+=150*S;M.clears=(M.clears||0)+1;M.heatMax=Math.min(10,Math.max(M.heatMax||0,(D.heat||0)+1));if(S===3)M.full=(M.full||0)+1;saveMeta();if(S<3){dRest(direct);return}}
 const k=won||D.insured?1:.5,mul=1+.1*(D.heat||0),r={tokens:D.banked.tokens};for(const m of MATS)r[m.k]=Math.floor((D.banked[m.k]+Math.floor(D.haul[m.k]*k))*mul);
 M.best=Math.max(M.best||0,won?S*7:(S-1)*7+D.li+1);
 const msg=won?(S===3&&!rest?'THE CHOIR FALLS SILENT  -  THE WHOLE HAUL IS YOURS':'YOU CLIMB OUT  -  HAUL BANKED'):(k<1?'YOU FELL IN THE DEPTHS  -  BANKED HAUL KEPT, HALF THE REST':'INSURED  -  FULL HAUL KEPT');
 DRUN=null;const go=()=>{goCamp();grant(r,msg)};if(direct)go();else transition(go)};
{const o=dEvent;dEvent=function(){if(dModal!=='rest')return o();const D=DRUN,x=W/2-140,y=46,w=280,h=140;rc(ctx,0,0,W,H,'rgba(4,3,8,.6)');panel(x,y,w,h,'#17111e','#ffd27a');
 txt(ctx,'THE REST LANTERN',x+10,y+8,'#ffd27a');txs(ctx,'STRATUM '+D.stratum+' CLEARED',x+w-96,y+9,DSTRAT[D.stratum].c);
 const B=D.banked,mul=1+.1*(D.heat||0);txs(ctx,'CARRYING',x+10,y+26,'#a89aa8');let X=x+56;for(const m of MATS){rc(ctx,X,y+26,4,4,m.c);txs(ctx,String(D.haul[m.k]),X+6,y+26,m.c);X+=30}
 txs(ctx,'BANKED',x+10,y+36,'#a89aa8');X=x+56;for(const m of MATS){rc(ctx,X,y+36,4,4,m.c);txs(ctx,String(B[m.k]),X+6,y+36,m.c);X+=30}txs(ctx,B.tokens+' TOKENS',X,y+36,'#ffd84a');
 if(mul>1)txs(ctx,'HEAT '+D.heat+'  -  EVERYTHING PAYS X'+mul.toFixed(1),x+10,y+46,'#ff9a4a');
 const nx=DSTRAT[D.stratum+1];txs(ctx,'BELOW: '+nx.n+'.  PUSHING ON BANKS WHAT YOU CARRY, MENDS YOUR HEARTS,',x+10,y+60,'#cfc2b8');txs(ctx,'AND ROLLS NEW MODIFIERS. A FALL LOSES HALF OF WHAT YOU PICK UP BELOW.',x+10,y+68,'#cfc2b8');
 const g=dGuest();if(g)txs(ctx,'THE HOST DECIDES.',x+10,y+84,'#c8a0c8');
 if(sbtn('drbank',x+10,y+h-46,w-20,16,'BANK EVERYTHING AND CLIMB OUT',{off:g})){if(dParty())netSend({t:'dbank'});dFinish(true,false,true)}
 if(sbtn('drpush',x+10,y+h-26,w-20,16,'PUSH DEEPER  -  '+nx.n,{off:g,col:nx.c})){dPush()}}}
/* ---- hub: heat dial + three strata ---- */
{const o=dHub;dHub=function(){o();const x=40,w=W-80,M=progMeta().depths,mx=M.heatMax||0;dHeat=Math.min(dHeat,mx);
 txs(ctx,'HEAT',x+12,156,'#ff9a4a');
 if(mx<=0)txs(ctx,'BREAK A GUARDIAN TO UNLOCK HEAT.',x+40,156,'#857786');
 else{if(sbtn('dh-',x+38,153,12,11,'-',{off:dHeat<=0})){dHeat--;sfx('select')}txs(ctx,dHeat+' / '+mx,x+54,156,'#ffd27a');if(sbtn('dh+',x+80,153,12,11,'+',{off:dHeat>=mx})){dHeat++;sfx('select')}
  txs(ctx,dHeat?('+'+dHeat*10+'% HAUL   FOES +'+dHeat*7+'% HP   '+(Math.floor(dHeat/4)?'+'+Math.floor(dHeat/4)+' MODIFIER':'')):'NO HEAT.',x+98,156,'#a8885a')}
 txs(ctx,'FULL DESCENTS  '+(M.full||0),x+w-96,100,'#cfc2b8')}}
/* ---- map: stratum + modifiers ---- */
{const o=renderDepths;renderDepths=function(){o();if(!DRUN)return;const S=dS();txs(ctx,DSTRAT[S].n+'  ('+S+'/3)',12,186,DSTRAT[S].c);let X=12+tws(DSTRAT[S].n+'  ('+S+'/3)')+10;
 if(DRUN.heat){txs(ctx,'HEAT '+DRUN.heat,X,186,'#ff9a4a');X+=34}for(const k of DRUN.mods||[]){txs(ctx,DMODS[k].n,X,186,DMODS[k].c);X+=tws(DMODS[k].n)+8}}}
{const o=drawHUD;drawHUD=function(){o();if(!WD||WD.li!=='R'||!DRUN)return;let X=W/2-60;const s='S'+dS();txs(ctx,s,X-14,6,DSTRAT[dS()].c);
 let y=16;for(const k of DRUN.mods||[]){txs(ctx,DMODS[k].n,X,y,DMODS[k].c);X+=tws(DMODS[k].n)+6}}}

/* ---------------- shared guardian helpers ---------------- */
function dBand(b){const p=PL;if(p.dead)return;if(b.lashA>0&&Math.abs(p.y+9-b.lashY)<11)hurtPlayer(1,{x:b.x+b.w/2});if(b.beamA>0&&Math.abs(p.wx-b.beamX)<11)hurtPlayer(1,{x:b.beamX})}
function dBossDie(b,dt,col){b.t-=dt;b.orbs.length=0;b.lashT=b.lashA=b.beamT=b.beamA=0;if(R()<.7)burst(b.x+rr(0,b.w),b.y+rr(0,b.h),3,col,110,{g:60});
 if(b.t<=0){b.st='gone';flash('#ffe6f0',.7);shake(7);WD.darkT=.3;if(b.kind==='choir')choirLayout(b,0);WD.exit={x:(b.gateC+30)*16+8,y:b.floorY,t:0,ap:0};openGate(b);sfx('portal');
  const bc=mkChest((b.gateC+22)*16+8,b.floorY,2,true);bc.fall=1;bc.fy=b.floorY;bc.y=b.floorY-200;WD.chests.push(bc)}}
function dGuestBoss(b,dt){b.flash-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;orbTick(b,dt);if(b.lashT>0)b.lashT-=dt;if(b.lashA>0)b.lashA-=dt;if(b.beamT>0)b.beamT-=dt;if(b.beamA>0)b.beamA-=dt;
 if(!['dormant','intro','stun','dead','gone'].includes(b.st)&&!PL.dead&&overlap(b,PL))hurtPlayer(1,{x:b.x+b.w/2});dBand(b);
 if(b.st!=='dormant'){if(b.gate<1)b.gate=Math.min(1,b.gate+dt*3);if(!b.gateCells.length)closeGate(b)}if(b.kind==='choir')choirLayout(b,b.lay|0)}
function dTel(b,dt){if(b.lashT>0){b.lashT-=dt;if(b.lashT<=0){b.lashA=.3;shake(3);sfx('dash')}}if(b.lashA>0)b.lashA-=dt;
 if(b.beamT>0){b.beamT-=dt;if(b.beamT<=0){b.beamA=.45;shake(3);sfx('boom')}}if(b.beamA>0)b.beamA-=dt}

/* ---------------- THE CHAIN ABBESS ---------------- */
function abbessInit(b){b.kind='abbess';b.name='THE CHAIN ABBESS';b.w=20;b.h=30;b.hp=b.max=b.lag=90;b.orbs=[];b.last='';b.axc=(b.ax0+b.ax1)/2;b.ayc=b.floorY-226;b.len=150;b.sw=0;b.ang=0;
 b.x=b.axc-10;b.y=b.ayc+60;b.lashT=b.lashA=b.beamT=b.beamA=0;b.lashY=0;b.beamX=0}
function abbessPend(b){const P2=b.hp<=b.max/2;b.ang=(P2?1.05:.85)*Math.sin(b.sw*(P2?2.0:1.55));return{x:b.axc+Math.sin(b.ang)*b.len-b.w/2,y:b.ayc+Math.cos(b.ang)*b.len-b.h/2}}
function updateAbbess(dt){const b=WD.boss;if(b.st==='gone')return;if(dGuest()&&b.st!=='dead'){dGuestBoss(b,dt);return}
 b.t2+=dt;b.flash-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;orbTick(b,dt);dTel(b,dt);const p=PL,P2=b.hp<=b.max/2;
 if(b.st==='dormant'){if(!p.dead&&p.wx>b.ax0+48){b.st='intro';b.t=2.4;closeGate(b);playSong('boss');sfx('roar');toast('THE CHAIN ABBESS','#e8d080',3)}return}
 if(b.gate<1)b.gate=Math.min(1,b.gate+dt*3);
 if(b.st==='intro'){b.t-=dt;const q=abbessPend(b);b.x=lerp(b.x,q.x,dt*2);b.y=lerp(b.y,q.y,dt*2);if(b.t<=0){b.st='swing';b.t=2}return}
 if(b.st==='dead'){dBossDie(b,dt,['#e8d080','#8a7a5a','#2a2030']);return}
 if(P2&&!b.p2){b.p2=1;b.phase=2;toast('THE BELLS RING FASTER','#e8d080',2.2);flash('#3a3020',.4)}
 if(b.st!=='stun'&&!p.dead&&overlap(b,p))hurtPlayer(1,{x:b.x+b.w/2});dBand(b);
 if(b.st==='swing'){b.sw+=dt;const q=abbessPend(b);b.x=q.x;b.y=q.y;b.t-=dt;
  if(b.t<=0){const opts=['bells','slam'].concat(P2?['lash']:[]).filter(x=>x!==b.last);const o=pick(opts);b.last=o;
   if(o==='bells'){const n=P2?6:4;for(let i=0;i<n;i++)b.orbs.push({x:b.x+b.w/2,y:b.y+b.h,vx:rr(-90,90),vy:rr(-40,10),t:0});sfx('select');b.t=P2?1.6:2.2}
   else if(o==='lash'){b.lashY=clamp(p.y+9,b.floorY-150,b.floorY-8);b.lashT=.9;b.t=1.8;toast('THE CHAIN','#e8d080',.7)}
   else{b.st='slam';b.t=.6;b.tx=clamp(p.wx,b.ax0+20,b.ax1-20);sfx('charge')}}}
 else if(b.st==='slam'){b.t-=dt;if(b.t>.2){b.x+=clamp(b.tx-b.w/2-b.x,-200*dt,200*dt)}else{b.y+=520*dt;if(b.y>=b.floorY-b.h){b.y=b.floorY-b.h;b.st='stun';b.t=P2?1.4:1.9;shake(5);sfx('boom');
  burst(b.x+b.w/2,b.floorY,16,['#e8d080','#8a7a5a'],140,{g:300});if(P2)for(let i=0;i<4;i++)b.orbs.push({x:b.x+b.w/2,y:b.floorY-10,vx:(i<2?-1:1)*rr(60,120),vy:-rr(120,180),t:0})}}}
 else if(b.st==='stun'){b.t-=dt;if(b.t<=0){b.st='rise';b.t=.9;b.sw=0}}
 else if(b.st==='rise'){b.t-=dt;const q=abbessPend(b);b.x=lerp(b.x,q.x,dt*4);b.y=lerp(b.y,q.y,dt*4);if(b.t<=0){b.st='swing';b.t=P2?1:1.6}}}
function drawAbbess(b){if(b.st==='dormant'||b.st==='gone')return;const x=Math.round(b.x),y=Math.round(b.y),t=GT,fl=b.flash>0;
 if(b.st!=='stun'&&b.st!=='dead'){const cx=x+b.w/2,cy=y+2,n=Math.ceil(Math.hypot(cx-b.axc,cy-b.ayc)/5);for(let i=0;i<n;i++){const k=i/n;rc(ctx,Math.round(b.axc+(cx-b.axc)*k)-1,Math.round(b.ayc+(cy-b.ayc)*k)-1,i%2?2:3,i%2?3:2,'#6a5a4a')}}
 const robe=fl?'#fff':'#2a2232',trim=fl?'#fff':'#e8d080';
 for(let r=0;r<24;r++){const w=Math.round(4+r*.4);rc(ctx,x+10-w,y+6+r,w*2,1,r%7===0?trim:robe)}
 rc(ctx,x+5,y,10,9,'#e8e0d0');rc(ctx,x+4,y-1,12,3,robe);rc(ctx,x+7,y+4,2,1,'#140c18');rc(ctx,x+11,y+4,2,1,'#140c18');
 const bx=x+b.w/2-4,by=y+30;rc(ctx,bx,by,8,6,trim);rc(ctx,bx-1,by+5,10,2,trim);rc(ctx,bx+3,by+7,2,2,'#8a7a5a');
 if(b.st==='slam'&&b.t>.2){ctx.globalAlpha=.3+.2*Math.sin(t*30);rc(ctx,Math.round(b.tx)-1,b.floorY-70,2,70,'#e8d080');ctx.globalAlpha=1}
 if(b.lashT>0){ctx.globalAlpha=.25+.25*Math.sin(t*28);rc(ctx,b.ax0,Math.round(b.lashY),b.ax1-b.ax0,1,'#e8d080');ctx.globalAlpha=1}
 if(b.lashA>0)for(let X=b.ax0;X<b.ax1;X+=6)rc(ctx,X,Math.round(b.lashY)-1+((X/6)%2?1:0),4,2,'#ffe9a8');
 if(b.st==='stun')for(let i=0;i<3;i++){const a=t*4+i*2.1;rc(ctx,x+10+Math.round(Math.cos(a)*10),y-4+Math.round(Math.sin(a)*3),2,2,'#e8d080')}}

/* ---------------- THE DEEP CHOIR ---------------- */
function choirInit(b){b.kind='choir';b.name='THE DEEP CHOIR';b.w=26;b.h=26;b.hp=b.max=b.lag=120;b.orbs=[];b.last='';b.lay=0;b.perch=1;
 b.x=(b.ax0+b.ax1)/2-13;b.y=b.floorY-200;b.lashT=b.lashA=b.beamT=b.beamA=0;b.lashY=0;b.beamX=0;b.layT=0}
function choirLayout(b,n){if(!WD._cl)WD._cl={on:0,saved:[]};const S=WD._cl;if(S.on===n)return;
 for(let k=S.saved.length-1;k>=0;k--){const[i,v]=S.saved[k];WD.grid[i]=v}S.saved=[];S.on=n;const bake=()=>{try{WD.terrain=bakeTerrain(WD)}catch(e){}};if(!n){bake();return}const c0=b.gateC,set=(i,v)=>{S.saved.push([i,WD.grid[i]]);WD.grid[i]=v};
 if(n===2)for(let r=0;r<15;r++)for(let c=1;c<39;c++){const i=r*WD.w+c0+c;if(WD.grid[i]===2)set(i,0)}
 for(const[a,z,r0,r1,v]of CHOIR_LAY[n])for(let r=r0;r<=r1;r++)for(let c=a;c<=z;c++)set(r*WD.w+c0+c,v);
 const p=PL;if(p&&!p.dead){for(let k=0;k<6&&solidAtBox(p);k++)p.y-=16;p.wy=p.y+18}
 bake();flash('#9af0ff',.35);shake(4);sfx('portal')}
function solidAtBox(p){for(let x=p.x;x<p.x+p.w;x+=4){const c=Math.floor(x/16);for(let y=p.y;y<p.y+18;y+=6){const g=WD.grid[Math.floor(y/16)*WD.w+c];if(g===1)return true}}return false}
function updateChoir(dt){const b=WD.boss;if(b.st==='gone')return;if(dGuest()&&b.st!=='dead'){dGuestBoss(b,dt);return}
 b.t2+=dt;b.flash-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;orbTick(b,dt);dTel(b,dt);const p=PL,want=b.hp<=b.max/3?2:b.hp<=b.max*2/3?1:0;
 if(b.st==='dormant'){if(!p.dead&&p.wx>b.ax0+48){b.st='intro';b.t=2.6;closeGate(b);playSong('boss');sfx('roar');toast('THE DEEP CHOIR','#9af0ff',3)}return}
 if(b.gate<1)b.gate=Math.min(1,b.gate+dt*3);
 if(b.st==='intro'){b.t-=dt;b.y=lerp(b.y,b.floorY-150,dt*2);if(b.t<=0){b.st='idle';b.t=1.4}return}
 if(b.st==='dead'){dBossDie(b,dt,['#9af0ff','#e8fff8','#1a2a3a']);return}
 /* the hall changes shape: warn, then move the stone */
 if(want>b.lay&&b.st!=='shift'){b.st='shift';b.t=1.6;b.lay2=want;b.orbs.length=0;toast(want===2?'THE FLOOR SINGS.  GET OFF IT':'THE HALL CHANGES','#9af0ff',1.8);sfx('roar')}
 if(b.st==='shift'){b.t-=dt;b.y=lerp(b.y,b.floorY-170,dt*2);if(b.t<=0){b.lay=b.lay2;b.phase=b.lay+1;choirLayout(b,b.lay);b.st='idle';b.t=1}return}
 choirLayout(b,b.lay);
 if(b.st!=='sing'&&!p.dead&&overlap(b,p))hurtPlayer(1,{x:b.x+b.w/2});dBand(b);const hy=b.floorY-150,px=[b.ax0+60,(b.ax0+b.ax1)/2,b.ax1-60];
 if(b.st==='idle'){const tx=px[b.perch]-b.w/2;b.x+=clamp(tx-b.x,-90*dt,90*dt);b.y=lerp(b.y,hy+Math.sin(b.t2*2)*8,dt*3);b.t-=dt;
  if(b.t<=0){const o=pick(['chord','hymn','call','sing'].filter(x=>x!==b.last&&(x!=='call'||WD.enemies.filter(e=>!e.dead).length<4)));b.last=o;
   if(o==='chord'){const n=6+b.lay*2;for(let i=0;i<n;i++){const a=Math.PI*2*i/n;b.orbs.push({x:b.x+b.w/2,y:b.y+b.h/2,vx:Math.cos(a)*90,vy:Math.sin(a)*70,t:0})}sfx('dash');b.t=1.4}
   else if(o==='hymn'){b.beamX=p.wx;b.beamT=.85;b.t=1.5;if(b.lay>=1){b.lashY=clamp(p.y+9,b.floorY-150,b.floorY-8);b.lashT=1.1}}
   else if(o==='call'){for(let i=0;i<1+b.lay;i++)WD.enemies.push(mkEnemy('v',rr(b.ax0+30,b.ax1-30),b.floorY-120));b.t=1.2;sfx('roar')}
   else{b.st='sing';b.t=b.lay===2?1.5:1.9;toast('IT SINGS LOW','#9af0ff',.8)}
   b.perch=(b.perch+1+Math.floor(R()*2))%3}}
 else if(b.st==='sing'){b.t-=dt;b.y=lerp(b.y,b.floorY-(b.lay===2?92:62),dt*5);if(b.t<=0){b.st='idle';b.t=.8}}}
function drawChoir(b){if(b.st==='dormant'||b.st==='gone')return;const x=Math.round(b.x),y=Math.round(b.y),t=GT,fl=b.flash>0,cx=x+13,cy=y+13;
 const core=fl?'#fff':b.st==='sing'?'#e8fff8':'#4a8aa0';disc(ctx,cx,cy,9,'#10202a');disc(ctx,cx,cy,6,core);
 for(let i=0;i<3;i++){const a=t*1.4+i*Math.PI*2/3,mx=Math.round(cx+Math.cos(a)*14)-4,my=Math.round(cy+Math.sin(a)*8)-5;
  rc(ctx,mx,my,8,10,fl?'#fff':'#d8e8f0');rc(ctx,mx+1,my+3,2,2,'#10202a');rc(ctx,mx+5,my+3,2,2,'#10202a');const o=b.st==='sing'||b.beamT>0?3:1;rc(ctx,mx+3,my+6,2,o,'#10202a')}
 if(b.beamT>0){ctx.globalAlpha=.2+.2*Math.sin(t*30);rc(ctx,Math.round(b.beamX)-8,b.floorY-220,16,220,'#9af0ff');ctx.globalAlpha=1}
 if(b.beamA>0){rc(ctx,Math.round(b.beamX)-8,b.floorY-220,16,220,'rgba(154,240,255,.55)');rc(ctx,Math.round(b.beamX)-3,b.floorY-220,6,220,'#e8fff8')}
 if(b.lashT>0){ctx.globalAlpha=.25+.25*Math.sin(t*28);rc(ctx,b.ax0,Math.round(b.lashY),b.ax1-b.ax0,1,'#9af0ff');ctx.globalAlpha=1}
 if(b.lashA>0)rc(ctx,b.ax0,Math.round(b.lashY)-1,b.ax1-b.ax0,3,'#e8fff8');
 if(b.st==='shift'&&b.lay2){ctx.globalAlpha=.25+.2*Math.sin(t*20);const c0=b.gateC;for(const[a,z,r0,r1,v]of CHOIR_LAY[b.lay2])rc(ctx,(c0+a)*16,r0*16,(z-a+1)*16,(r1-r0+1)*16,v===3?'#ff6a8a':'#9af0ff');ctx.globalAlpha=1}}

/* ---------------- routing ---------------- */
{const o=updateBoss;updateBoss=function(dt){const b=WD.boss;if(b&&b.kind==='abbess'){updateAbbess(dt);return}if(b&&b.kind==='choir'){updateChoir(dt);return}return o(dt)}}
{const o=damageBoss;damageBoss=function(d){const b=WD.boss;if(b&&b.kind==='choir'&&b.st==='shift'){sfx('clang');return}const r=o(d);
 if(b&&(b.kind==='abbess'||b.kind==='choir')&&b.hp<=0&&b.st!=='dead'&&b.st!=='gone'){b.st='dead';b.t=2.6}return r}}
{const o=drawBoss;drawBoss=function(){const b=WD.boss;if(b&&b.kind==='abbess'){drawAbbess(b);drawOrbs(b);return}if(b&&b.kind==='choir'){drawChoir(b);drawOrbs(b);return}return o()}}
{const o=gatherLights;gatherLights=function(){const L=o(),b=WD&&WD.boss;if(b&&(b.kind==='abbess'||b.kind==='choir')&&b.st!=='dormant'&&b.st!=='gone'){
 L.push({x:b.x+b.w/2,y:b.y+b.h/2,r:b.st==='stun'||b.st==='sing'?80:50,c:b.kind==='abbess'?'rgba(232,208,128,.22)':'rgba(154,240,255,.22)'});if(b.beamA>0)L.push({x:b.beamX,y:b.floorY-60,r:70,c:'rgba(154,240,255,.3)'})}return L}}
"""


def apply(rep):
    js = "DROOMS.push(..." + json.dumps(NEW, separators=(',', ':')) + ");\n" + JS.replace('__LAY__', json.dumps(CHOIR_LAY))
    rep("wrap('BELOW THE CAMP THE LAMPLIGHTERS BUILT ROOMS NOBODY REMEMBERS. PICK A ROUTE THROUGH SIX LAYERS AND BREAK THE WARDEN ON THE SEVENTH. YOUR HEARTS CARRY BETWEEN ROOMS. FALL, AND YOU KEEP HALF OF WHAT YOU CARRIED.'",
        "wrap('BELOW THE CAMP THE LAMPLIGHTERS BUILT ROOMS NOBODY REMEMBERS. THREE STRATA OF SEVEN LAYERS, A GUARDIAN AT THE FOOT OF EACH. AT THE REST LANTERN, BANK YOUR HAUL OR PUSH DEEPER. FALL, AND YOU KEEP WHAT YOU BANKED PLUS HALF OF WHAT YOU CARRIED.'", 'depths2: hub copy')
    rep("'     WARDENS BROKEN  '", "'     GUARDIANS BROKEN  '", 'depths2: hub label')
    rep("\nlet hudTok=0;", "\n" + js + "\nlet hudTok=0;", 'depths strata block')
