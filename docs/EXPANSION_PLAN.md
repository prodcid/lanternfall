# LANTERNFALL — Endgame Expansion Plan
### The Forgotten Depths · Relics · World Mastery

Status: **steps 1–2 built (2026-12-06)** — `tools/patch_prog.py`, `tools/patch_mastery.py`. Step 3 built (2026-12-06) — `tools/patch_relic.py`: Ember Core, Windheart, Soul Anchor, Chainkeeper; Skyhook + Thermal synergies; Forge is a tab on the Charm Smith (camp label now SMITH & FORGE). Step 4 built (2026-12-06) — `tools/patch_depths.py`: seeded 7-layer map (6 + guardian), 12 hand-painted rooms with a build-time completability check (`reach()`), keys + vault seals, merchant + shrine events, haul banking (death/abandon keeps 50%, insurance keeps 100%), THE HOLLOW WARDEN (hit only when lit or after its dive). Entry: ENDLESS & DEPTHS well -> FORGOTTEN DEPTHS button; needs flare + hook. Step 5 built (2026-12-06) — `tools/patch_depths_net.py`: host broadcasts the map, guests vote (pips on the map) and the host's pick moves the party, room keys tag every message, shared keys / vault seals / plates, personal vault loot, Warden mirrored to guests (orbs in snapshots), revive-at-mate inside rooms, host leaving ends the guest's run at half haul. New co-op room TWIN PLATES. Two-tab tested. Step 6 built (2026-12-06) — `tools/patch_depths2.py`: 18 more painted rooms + 2 guardian arenas (20 new, all reach()-checked, plus the Choir's two later arena shapes), three strata of 7 layers, the REST LANTERN between strata (bank and climb out, or push deeper: banks the carry, mends hearts, rerolls modifiers), THE CHAIN ABBESS (swing / bells / slam+stun / phase-2 chain lash), THE DEEP CHOIR (chord / hymn beam / call / sing-low hit window; arena reshapes at 2/3 and 1/3, floor turns to spikes), modifiers DIM / BRITTLE / GALE / HUNTED (seeded per stratum, count = stratum-1 + heat/4), HEAT 0-10 (+1 unlocked per guardian broken at your heat; +10% haul, +7% foe HP, +5% guardian HP per step). Solo verified in browser; co-op push-deeper (`dstrat`, map + heat + modifiers match) and rest-bank (`dbank`, guest banks the full haul with the heat bonus) two-tab tested. FLOODED modifier not built. Step 7 built (2026-12-06) — `tools/patch_relic2.py`: ECHO PENDANT, LANTERN OF KIN, GREEDSTONE, THORNMAIL (8 relics total, forge-only — no chapter source); 5 more synergies (BLOOM, HOARD, HEARTHFIRE, STOOP, GRASP — 7 total); six RITES on R / T (Kindle, Lantern Ward, Shadowstep, Beckon, Quake, Lamplight; 25 cinder + 5 glass each; Shadowstep never crosses doors or a closed boss gate); 8 more charms (20 total); slot unlocks by total mastery — charm slot 3 at 8 (or 1,500 tokens), slot 4 at 20, rite slot 2 at 16, core slot 2 at 12. The hook is now E only (R is rite 1). Forge has pages I / II / RITES / SYN. Co-op: relics broadcast as 'rl' so Kin works on mates; Kindle heals mates. Known gaps: Thornmail/Quake stuns only freeze foes on the stunning player's screen in co-op (enemies are host-owned); co-op Kin/Kindle not two-tab tested; the remapped keys are not shown on any controls screen. Step 8 built (2026-12-06) — `tools/patch_mastery2.py`: a hidden TRIAL LANTERN in every chapter (a timed ghost course through the chapter's own checkpoints; par from course distance, untuned) with two new challenges each (TRIAL RUNNER silver, GHOST PACE gold); 20 earn-only mastery cosmetics (LV2 trail, LV5 lantern, LV8 outfit, LV10 prestige outfit per chapter, never in the shop, granted retroactively to older saves); LV7 camp trophies on a shelf beside the Mastery Board; a gold crest on mastered chapter cards. Chapter secret rooms built (2026-12-06) — `tools/patch_secrets.py`: one hand-painted hidden room per chapter (Root Cellar, Geode, Briar Nest, Dry Cabin, Quiet Coil) behind a cracked wall placed at runtime on a real wall face ~40% in (chapter geometry untouched); 3 strikes break it; the chapter world is held in memory and restored exactly on exit; dying inside returns you to the chapter; first visit pays 10 cinder + 2 glass; new HIDDEN ROOM silver challenge per chapter. Co-op: the room is personal (guests don't follow). Next: step 9 (balance).

Step 4 notes: only 11 non-guardian rooms, so a run can repeat rooms — step 6's rooms fix that. Co-op guests are told the host went into the Depths and stay put until step 5. Pacing/difficulty not human-tested.

Step 3 notes: glide has no duration in this game, so Windheart changes glide *fall speed* (I −35%, Soar −70%) rather than glide time. Soul Anchor IIa is LAST LIGHT (also saves a killing blow) instead of the plan's ally Tether. Chainkeeper IIb is REEL (instant re-grab) and III is +60% range; mid-swing chaining is deferred.

Step 1–2 notes: par times in `MPAR` are first guesses, tune after real runs. Mastery L3/6/10 set `META.unlocks['relic:<ch>:<lv>']` — the Forge must honour these. Titles are earned/equipped but not yet shown to co-op mates.

---

## 0. What exists today (the ground we build on)

| System | Where it lives | What it gives us |
|---|---|---|
| **Build** | `lanternfall.backup-pre-16bit.html` + `tools/patch16.py` and a chain of patch files → `lanternfall.html` | Every new system is a new `tools/patch_*.py`, hooked at the end of the chain. Nothing existing gets rewritten. Wrappers use the form `{const o=fn;fn=function(){...}}`. |
| **Levels** | `LV[i].chunks`: hand-authored ASCII chunk strings, parsed by `parseLevel` (tile chars `# = ^ ~ x r s …`, entities `B C D E F G P …`) | Depths rooms are written in exactly this format, so they get the existing art, tiles, enemies and physics for free. |
| **Stitching authored chunks** | Endless: `buildFloor()` + `endlessPool()` + seeded `mulberry()` | Already proves the pattern: **hand-made pieces, seeded combinations.** Depths reuses it, but with authored rooms and a branching graph instead of a straight line. |
| **Powers** | `META.powers` (flare, hook), gale cloak, lantern plant + `WD.socks` / `WD.doors` | Gates for ability doors, and the basis of the lantern puzzles. |
| **Charms** | `CHARMS[]` (12), `META.charms`, `META.charmSlots`=2, `hasC(id)`, smith at camp | This *becomes* the Charms category. It gets extended, not replaced. |
| **Economy** | `META.tokens`, `gainTokens()`. Chests are the main source, plus bosses, embers and chapter clears. Charms cost 600–1200. Cosmetics are priced by tier. | Tokens stay the soft currency. Materials are added beside them. |
| **Per-chapter data** | `CHESTS[ch]`, `SECRETS[]`, `META.clear[5]`, `META.chests`, `stats{embers,total,deaths,time}` | Mastery tracking hooks straight into these. |
| **Save** | `META` in localStorage `lanternfall_meta_v1`. `freshMeta()` / `loadMeta()` merge onto defaults. | New fields default safely. A `v:2` stamp marks the migration. |
| **Camp hub** | `campLevel()`, `CAMP_ST` NPC stations, `goCamp()` | The new stations live here: Forge, Mastery Board, and the Depths gate. |
| **Co-op** | `patch_coop.py` + `patch_coop2.py`: PeerJS, host-authoritative snapshots, `'load'` follow, revive-at-mate, shared flares/sockets/gauntlets/crumbles | Depths runs ride this. The host sends the seed and route, so rooms are identical on every machine. |

---

## 1. How the three systems fit together

```
        ┌──────────── WORLD MASTERY (chapters 1–5) ────────────┐
        │ challenges → mastery XP → titles, cosmetics, relics, │
        │ MATERIALS, slot unlocks                              │
        └───────────────┬──────────────────────────────────────┘
                        │ materials + tokens + relic unlocks
                        ▼
        ┌──────────── RELICS (the Forge at camp) ──────────────┐
        │ core relics (rank I→III, branch at II), charms,       │
        │ rites (active spells), synergies                      │
        └───────────────┬──────────────────────────────────────┘
                        │ a build that can survive deeper
                        ▼
        ┌──────────── THE FORGOTTEN DEPTHS ────────────────────┐
        │ authored rooms on a seeded branching map, 3 strata,   │
        │ keys, ability doors, vaults, guardians, heat tiers    │
        └───────────────┬──────────────────────────────────────┘
                        │ rare relics, rare materials, Depths mastery,
                        │ relics that unlock new chapter routes and challenges
                        └──────────► back to MASTERY (harder tiers)
```

Specific links, so the systems stay connected and none of them stands alone:
- **Mastery → Relics:** each chapter's mastery levels 3, 6 and 10 grant a **core relic or a relic upgrade branch**. For example, Briarwood M6 unlocks the *Ember Core* "Wildfire" branch.
- **Relics → Mastery:** some gold challenges are only realistic with a build. The Gale chapter's "never touch the ground for 20s" needs Windheart. That gives players a reason to go back to old chapters with new gear.
- **Depths → Relics:** the rarest material (**Starsilver**) and most core relics drop only in Depths vaults and from guardians.
- **Relics → Depths:** ability doors (grapple gaps, gale shafts, lantern seals) and relic doors (*Soul Anchor* lets you take the Abyss Drop shortcut) open routes. A different build means a different way through the dungeon.
- **Depths → Mastery:** the Depths has its own mastery track, and expedition milestones count towards the **total mastery** that unlocks the 2nd core-relic slot and the 2nd rite slot.

---

## 2. Files: what changes, what is new

**New patch files** (each hooked at the end of `patch16.py`, in this order):

| File | Contents |
|---|---|
| `tools/patch_prog.py` | **Foundation:** save schema v2, materials, the shared reward function `grant()`, a reward toast queue, and the event bus (`EV.emit('chest'|'secret'|'die'|'hurt'|'bossdown'|'win'|…)`) that mastery and relics both listen to. |
| `tools/patch_mastery.py` | Challenge definitions for all 5 chapters (data), trackers (listeners on `EV`), mastery levels and their rewards, the Mastery Board station at camp, a per-chapter overlay on the chapter-select card, titles. |
| `tools/patch_relic.py` | Core relics, their rank/branch trees, synergies, rites (active spells), the Forge station (upgrade with materials), and the equip UI that extends the smith's charm screen. Effects hook in through `hasR()` / `relicRank()` checks wrapped around existing movement, flare, hook and death code. |
| `tools/patch_depths.py` | Expedition engine: seeded graph builder, map screen, room loader (authored chunks → `parseLevel`), keys/doors, modifiers, merchant/shrine logic, run state, payout. |
| `tools/patch_depths_rooms.py` | **The authored rooms** (data only, so it grows over time without touching the engine): ~30 at launch, tagged by type, stratum, required ability and co-op support. |
| `tools/patch_depths_net.py` | Co-op for the Depths: route voting, room sync, shared keys and doors, dual-plate puzzles, shared and personal loot. |

**Existing files touched (small, in place, nothing removed):**
- `tools/patch16.py`: import and apply the six new patches.
- `freshMeta()` / `loadMeta()`: no edit. They get wrapped in `patch_prog` to add the new fields and stamp `v:2`.
- `drawChapters`: wrapped to add a mastery star row per card.
- Camp `CAMP_ST`: three new stations appended (Forge, Board, Depths gate).
- `docs/`: this plan, plus a `docs/depths-rooms.md` authoring guide.

Nothing in the patches I've been told to leave alone (`patch_cos*.py`) is touched. Mastery cosmetics are **new items**, added the same way the cosmetics patches add theirs, earn-only, and they follow the TIER rarity rule.

---

## 3. Progression and save data

New `META` fields (all default to empty, so old saves load unchanged):

```js
v: 2,
mat:     {cinder:0, glass:0, star:0},          // materials
relics:  {emberCore:{r:1,b:null}, …},          // owned core relics: rank 1–3, branch 'a'|'b'
core:    [null],                               // equipped core relics (slot 2 unlocks via total mastery)
rites:   {owned:{}, eq:[null]},                // active spells (slot 2 unlocks via total mastery)
mastery: {1:{xp:0,done:{}}, … 5:{…}, D:{…}},  // per chapter + Depths: challenge id → tier reached
titles:  {owned:{}, eq:null},
depths:  {best:0, runs:0, clears:0, keysEver:0, seen:{}, heat:0},
found:   {secrets:{}, chests:{}}               // per-chapter discovery ledger, kept forever
```

- **Migration v1 → v2:** the ledger is back-filled from what's already known (`META.clear` and `META.chests`). Veterans start with credit for chapters they've cleared, not at zero.
- **Never lost:** the admin "wipe skins" action stays cosmetic-only. "Wipe account" (`freshMeta`) also clears the new fields, as it should.
- **Materials:**
  - **Cinder** (common): chests, gauntlets, mastery bronze.
  - **Glass** (uncommon): bosses, mastery silver, Depths stratum 1–2.
  - **Starsilver** (rare): Depths vaults, guardians, mastery gold, Depths stratum 3.

---

## 4. The Forgotten Depths

**Shape of an expedition**
- **3 strata**, each about 6 layers, with a stratum guardian at the end.
- **Branching:** each layer offers 2–3 doors. The map shows each door's room *type* icon but not the room itself (a "?" marks unknown rooms).
- **Interconnection:** rooms carry exit tags (`L/R/U/D`), and the graph only links rooms whose exits agree. Shortcut tunnels join layers within a stratum, secret walls lead to side rooms, and a key found in one branch opens a vault visible from another. The dungeon reads as one connected place, not a playlist.
- **Seeded:** the seed fixes the room choice, the modifiers and the loot rolls. There's a daily seed (same for everyone, like Endless) and a random seed.

**Room types and how they're built.** Every room is an authored chunk string, 1 to 3 screens. Count per type at launch:

| Type | Count | Notes |
|---|---|---|
| Combat arena | 5 | waves, the gauntlet engine reused (`gaunt` data) |
| Vertical parkour | 4 | climbs; uses springheel/gale/dash |
| Grapple & swing | 3 | hook rings (`r`); Chainkeeper makes alternate lines possible |
| Lantern puzzle | 4 | sockets, flare-revealed planks (`~`), light-gated doors |
| Trap gauntlet | 3 | spikes, crumbles, timed zaps (Storm `zapAt` reused) |
| Treasure vault | 2 | needs a key or ability; guaranteed relic or Starsilver roll |
| Secret chamber | 3 | reached only through hidden walls; lore plus materials |
| Elite encounter | 2 | one champion enemy (the existing foes with an elite affix) |
| Merchant | 1 | spend run embers on keys, heals, rerolls |
| Shrine | 2 | heal, *or* trade hearts for loot (an opt-in risk) |
| Guardian arena | 3 | one guardian per stratum |

That's about 32 rooms. More can be added later without engine changes.

**Guardians.** Three new bosses, built on the existing boss framework (`WD.boss`, gate, phases, `bossHittable`), so co-op boss sync works on day one:
- *The Hollow Warden*: a lantern-thief who snuffs light and has to be lit to be hit.
- *The Chain Abbess*: a swinging arena that needs grapple play.
- *The Deep Choir*: phases shift the arena through three room layouts.

**Keys and ability doors:**
- Iron keys, held per run, open vault doors.
- Ability seals: hook, gale and flare seals, plus relic seals.
- In co-op, a key picked up by anyone counts for the whole party.

**Modifiers.** 1–3 per expedition, seeded. Each one changes how you play rather than inflating numbers:
- *Dim*: the lantern radius shrinks and flares matter more.
- *Brittle*: every platform crumbles.
- *Flooded*: the tide from the Captain chapter comes back.
- *Gale*: periodic wind gusts.
- *Hunted*: a stalker follows you between rooms.

Higher **Heat** (unlocked by clears, 0–10) adds modifiers and raises material yield.

**Death and extraction.** This is where it stays LANTERNFALL rather than a generic roguelike:
- **No in-run power drafting.** Your build is what you brought from camp.
- Between strata there's a **Rest Lantern**. You can bank your haul and leave, or push on to the next stratum.
- **Solo death:** you keep the materials from banked strata plus 50% of the unbanked haul. *Soul Anchor* changes this.
- **Co-op death:** revive-at-mate, as it already works. Only a party wipe ends the run.

---

## 5. Relics and builds

**Core relics.** One slot, a 2nd unlocked by total mastery. There are 8 at launch, and each one changes a verb rather than a number. Each has rank I → II, where you pick branch a or b, → III.

| Relic | I | II-a | II-b | III |
|---|---|---|---|---|
| **Ember Core** | flare radius +25% | *Wildfire*: stuck flares burn enemies | *Beacon*: flares heal allies in light | flares chain to a 2nd point |
| **Windheart** | +40% glide time | *Updraft*: glide gains lift near walls | *Tailwind*: dash during glide | glide refreshes on enemy kill |
| **Soul Anchor** | once per room, a fatal fall returns you to the ledge | *Tether*: also for allies | *Greed*: +haul while unused | 2 uses per room |
| **Echo Pendant** | spell repeats at 50% | *Resonance*: the echo pierces | *Mirror*: the echo fires backwards | the echo copies your last rite |
| **Chainkeeper** | hook range +35% | *Pendulum*: swing release boost | *Reel*: pull light enemies | chain to a 2nd ring mid-swing |
| **Lantern of Kin** (support) | allies in your light regen mana | *Hearth*: revives take 50% less time | *Ward*: allies in light take −1 dmg once per room | your planted lantern carries all bonuses |
| **Greedstone** (treasure) | reveals secret walls nearby | *Prospector*: +1 vault roll | *Gambler*: shrines offer double | keys are sometimes kept |
| **Thornmail** (combat) | pogo hits stun | *Bramble*: dash leaves thorns | *Riposte*: a parry window on melee | thorns chain |

**Synergies** are defined as data (`SYN[]`) and checked when both relics are equipped. They're discovered in play, and a discovered synergy shows in the Forge. At launch:
- Windheart + Chainkeeper: swing release feeds glide momentum.
- Ember Core + Echo Pendant: a second flare blooms where the first one sticks.
- Soul Anchor + Greedstone: haul multiplier rises with every room cleared without dying.
- Lantern of Kin + Ember Core: flares count as your lantern light for ally bonuses.
- Thornmail + Windheart: diving onto enemies from a glide stuns them in an area.
- Chainkeeper + Greedstone: the hook can grab loot and keys from range.

**Charms.** The existing 12 stay as they are. Eight more are added (hazard resist, treasure sense, ally heal, cooldown…). Charm slots go from 2 → 4 via mastery.

**Rites (spell slots).** Active abilities on a new key (**R**), with their own cooldowns. They don't use mana and they don't replace flare, hook or bolt. Six at launch:
- *Kindle*: heal yourself and allies around you.
- *Lantern Ward*: a brief bubble.
- *Shadowstep*: a short teleport through thin walls.
- *Beckon*: pull all embers and keys to you.
- *Quake*: smash crumbles and stun.
- *Lamplight*: a big temporary light radius.

**Build archetypes this produces:**
- **Traversal:** Windheart, Chainkeeper, Shadowstep, Springheel/Swift Wick.
- **Combat:** Thornmail, Ember Core (Wildfire), Echo Pendant, Bright Blade.
- **Treasure:** Greedstone, Soul Anchor (Greed), Beckon, Lucky Token.
- **Survival:** Soul Anchor (Tether), Lantern Ward, Ember Heart, Thornskin.
- **Support (co-op):** Lantern of Kin, Ember Core (Beacon), Kindle.

---

## 6. World Mastery

Each chapter gets about 12 challenges in three difficulty tiers, and each gives mastery XP. The Depths gets its own track.

- **Bronze** (casual): clear the chapter, find 50% of chests, beat the boss.
- **Silver** (committed): find all chests and secrets, a deathless clear, beat the boss under a par time, finish the chapter's parkour trial.
- **Gold** (skilled): a no-hit clear, a boss speed-run at gold par, an "untouched" run (no hits and no healing), a relic-specific feat, and a co-op feat such as "both players alive at boss kill, nobody downed".

New authored content inside the existing chapters, so there's something new to find:
- **One parkour trial per chapter:** a hidden start lantern and a timed ghost course on existing geometry.
- **Hidden areas:** existing `SECRETS` count, plus 1–2 new secret rooms per chapter behind breakable walls.

Example board:

```
BRIARWOOD MASTERY        LV 6 / 10     ████████░░ 4,120 XP
 Hidden chests       8/10   ★★☆
 Secret areas        3/5    ★☆☆
 Boss trials         4/6    ★★☆
 Deathless clears    2/3    ★★☆
 Parkour trial       --     ☆☆☆
 Co-op feats         1/2    ★☆☆
```

**Rewards ladder** (per chapter, 10 levels):
- Every level gives materials.
- Levels 2/5/8 give cosmetics (outfit, lantern skin, trail, each themed to the chapter).
- Levels 3/6/10 give a core relic or upgrade branch.
- Level 4 gives a title. Level 7 gives a camp trophy, a decor object.
- Level 10 gives a *Mastered* crest on the chapter card plus a prestige outfit.

**Total mastery** (the sum of all tracks) unlocks the 2nd core slot, the 2nd rite slot, charm slots 3 and 4, and Heat tiers.

---

## 7. Multiplayer

This builds on the existing star topology. The host is authoritative.

- **Route choice:**
  - At the map, every player's cursor shows as a pip on a door. The host confirms the door.
  - If a door gets a majority vote for 3 seconds, it auto-picks.
  - The host sends `{t:'dg', seed, room, node}`. Since rooms are authored data and the seed fixes everything else, all players load an identical room.
- **Shared:**
  - Keys, doors, plates, levers, run embers and the merchant purse.
  - Room clear state, using the existing gauntlet sync.
  - Guardian state, using the existing boss sync.
  - Revive, which is already built.
- **Personal:**
  - Materials and relic drops. **Each player rolls their own** from the same chest, so there's no loot competition. The rolls are seeded by player id.
  - Mastery progress.
- **Co-op rooms** (flagged `coop:true`):
  - Dual pressure plates, a hold-the-door plus run-through, and split-path rooms.
  - In solo the same room swaps in a variant: your planted lantern weighs down a plate, or a timer opens. Solo is never locked out.
- **Messages to add:** `dg` (load room), `dv` (vote), `dk` (key/door), `dp` (plate). Messages that already exist cover the rest.
- **Admin portal:** gains material editing and a mastery reset.

---

## 8. Balance targets

Time-to-goal targets. I'll build the numbers against these and then tune them in play.

| Goal | Target |
|---|---|
| First core relic | ~1 hour after the campaign (it comes from mastery bronze tiers) |
| First Depths stratum clear | 1–2 runs with a rank-I relic |
| Full stratum-3 clear | ~15–25 hours, needing a focused rank-II build |
| One relic to rank III | ~6–10 hours of material farming |
| All 8 relics, both branches explored | ~80–120 hours (branches can be respecced at the Forge for Glass) |
| Every chapter at mastery 10 | ~60–100 hours, with golds as the skill wall |
| Heat 10 clear | open-ended; the long tail for skilled players |

Material sinks: rank I→II costs 40 cinder + 10 glass, II→III costs 120 cinder + 30 glass + 6 starsilver, and a branch respec costs 15 glass. Typical yields: a stratum-1 run gives ~25 cinder and ~4 glass, a guardian 2–3 starsilver, a mastery gold 3 starsilver.

Tokens keep their current role (cosmetics, charms). Depths adds a token payout too, but at about 60% of the token rate of Endless per minute, so it doesn't devalue the existing shop.

---

## 9. Implementation order

Each step ships playable. The game auto-ships every turn, so no step can leave the build broken. Each step is tested in the browser before the next starts.

1. **Foundation** (`patch_prog`): save v2 + migration, materials HUD and toasts, the event bus. *Test: an old save loads, events fire, materials persist.*
2. **Mastery tracking** (`patch_mastery`, data + trackers): challenges for all 5 chapters on existing content, the Mastery Board, chapter-card stars, the rewards pipeline. *Biggest immediate value: replay reasons for the content that already exists.*
3. **Relics core** (`patch_relic`): 4 relics first (Ember Core, Windheart, Soul Anchor, Chainkeeper), the Forge, rank/branch upgrades, 2 synergies. Mastery rewards grant them.
4. **Depths engine** (`patch_depths`): graph, map screen, room loader, keys/doors, shrine/merchant, banking. Stratum 1 only, with 12 rooms and the Hollow Warden. Solo.
5. **Depths co-op** (`patch_depths_net`): votes, room sync, shared keys and plates, personal loot, co-op room variants.
6. **Depths strata 2–3**: about 20 more rooms, the Chain Abbess and Deep Choir, modifiers, Heat.
7. **Relics complete**: the other 4 relics, all synergies, rites + R key, charm expansion, slot unlocks.
8. **Mastery content**: parkour trials, new secret rooms in the chapters, mastery cosmetics, titles and trophies.
9. **Balance pass**: bot runs for clear times, economy simulation against the §8 targets, then human play.

Realistic size: steps 1–3 are one to two working sessions each. Steps 4–6 are the bulk, because the hand-designed rooms are the expensive part. I'll build them in batches and test each room for reachability with a bot before it goes into the pool.

---

## 10. Guardrails

These hold throughout:
- Movement, lantern, flare, hook and gale behaviour are unchanged unless a relic is equipped.
- The campaign is unchanged. Mastery only *observes* it, and adds hidden extras off the critical path.
- No procedural geometry. Seeds choose authored rooms and never generate tiles.
- No in-run stat drafting. Builds are made at camp.
- Every room is solo-completable. Co-op flags only add variants.
- Old saves load without loss. New fields default safely.

---

## Side addition: THE RANGE (2026-12-06)

`tools/patch_range.py` — a camp station (c:31) opening a self-contained shooting range screen (mode `range`). Guns exist only here; chapters and the Depths are untouched.
- 8 guns: 9mm pistol (free), .357 revolver, MP5, AK-47, AR-15, pump shotgun, .50 hand cannon, scoped bolt rifle (tokens 600–1,800).
- 45 s rounds of pop-up paper / steel / bottle targets over three distances; head and centre-mass bonuses; score / 10 paid as tokens (cap 200 a round); best score saved.
- The bar: beer (B) adds aim sway, double vision from 3, a tilting room from 6, cut off at 8; one drink wears off every 40 s. A line (N) gives 25 s of faster fire and reloads with shaky aim, then a 14 s crash; 45 s cooldown.


### THE RANGE (rework, 2026-12-06) — tools/patch_range.py
In-world, not a menu. Equipped gun (`META.guns.eq`) is drawn in the avatar's hand at 2x pixel scale, aims at the mouse, works in every level. LMB fires (hold for MP5/AK), RMB reloads; while a gun is out LMB/RMB leave the sword/spell (X/V still work). Bullets: wall holes, chests, crumbles, enemies, bosses at half damage. Range room `li 'G'` (camp station c:31): bartender (E = beer, max 8, sway + double vision), stock cabinet (bags, max 3), snort table (1.2s lock -> 25s high: faster fire/legs, then 14s crash), gun rack (E cycles, 1-8 buy/equip with tokens, 0 holsters), respawning targets/bottles/cans/crates/gong. Bullets are local-only in co-op.
