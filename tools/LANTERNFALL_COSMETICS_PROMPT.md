# Handoff prompt: make new Lanternfall cosmetics

Paste everything below the line into a new Claude Code session.

---

You are adding **new cosmetics** to my game **LANTERNFALL**. That is the only job: no gameplay changes, no new chapters, no refactors.

## Where things are
- Game: `D:\WOrk\Lanternfall\lanternfall.html`. It's one self-contained HTML file: canvas 2D, 480x270 pixel art, Web Audio synth, no assets. Most of the code is on very long single lines, so grep for anchors and `Read` with offset/limit. Never read the whole file.
- Ignore `C:\Users\alex\Desktop\scrapline\CLAUDE.md` and the scrapline docs. They belong to a different game (SCRAPLINE).
- **The HTML is generated.** `python tools/patch16.py lanternfall.backup-pre-16bit.html lanternfall.html` (run from `D:\WOrk\Lanternfall`) rebuilds it from the backup. patch16.py imports `tools/patch_gh.py` and calls `patch_gh.apply(rep)`. If you hand-edit `lanternfall.html`, the next rebuild wipes your work. So:
  - Put your work in a new module **`tools/patch_cos.py`** with `def apply(rep):`, and hook it into patch16.py the same way patch_gh is hooked: right before the final `open(dst,'w'...)`, after the patch_gh call.
  - `rep(old,new,label)` exits if `old` doesn't appear exactly once. Pick anchors that are unique in the text *after* the earlier patches have run.
  - Rebuild, then syntax-check:
    `node -e "const fs=require('fs');const h=fs.readFileSync('lanternfall.html','utf8');fs.writeFileSync('_c.js',h.match(/<script>([\s\S]*)<\/script>/)[1])" && node --check _c.js && rm _c.js`

## The cosmetics system (banner `/* ===== COSMETICS ===== */`)

**Live renderers are in `tools/patch_cosx.py`** (the readability overhaul, hooked last in patch16.py). `drawLantern`, `drawBack`, `hitFx`, `trailFx`, `drawBolt`, `spellTrail`, the extra bolt kinds (`boltX`), the extra melee kinds and the new particle kinds all live in its JS strings. The old copies in the HTML are renamed `*_v1` and are dead code. Never add cases to a `_v1` function. Add new kinds to patch_cosx.py; item data can stay in patch_cos.py.

**Tier grammar.** Every renderer gates effects with `TIER(item)`:
- COMMON/UNCOMMON (r0–1): a clean, distinct silhouette, flat colours, steady light. No glow, no colour flashing.
- RARE (r2): adds detail animation and a tinted swing arc.
- EPIC (r3): adds glow halos, light pulse, rings, rising motes, a full-colour arc and spell afterimages.
- LEGENDARY (r4): adds a shimmer sweep, sparkle, and particles shed via `shed`/`shedUp`.
- MYTHIC (r5): adds hue cycling.

Two items must never differ only by colour. A cheap item gets a different *shape*; an expensive one gets the effects.
- **8 slots** (`SLOTS`): `outfit`, `melee`, `lantern`, `back`, `trail`, `spell`, `hit`, `pose`.
- **Rarity** `RAR` has 6 tiers, index = `r`: 0 COMMON (grey) … 5 MYTHIC (pink). `PRICE=[120,240,450,750,1200,2000]` tokens. `r:-1` means stock (free); the stock items are listed in `STOCK`.
- **Standalone item:** `add(slot,id,NAME,r,{...fields, d:'DESCRIPTION'})`.
- **Bundle:** `bundle(id,'NAME','TAGLINE',price,'#accent',[[slot,id,NAME,r,{...}], ...8 items])`. It should cover all 8 slots once. Existing bundles cost 2400–5200; price yours about 40–60% below the sum of the item prices.
- Registries: `ITEMS`/`IT` (by id), `BUNDLES`/`BIT`. **Ids must be unique across every slot.** That bug happened once: an outfit and a trail were both called `void`.
- 10 bundles already exist: corsair, frost, ember, diver, clock, shadow, celestial, druid, reaper, paladin. There are about 180 standalone items. Grep `bundle('corsair'` to see a complete reference set.
- The shop needs no extra code. Featured and Daily rotate automatically (`rotation()`), the Bundles tab pages 4 at a time, and Catalog filters by slot. The Locker shows owned items automatically.

### Fields per slot (copy the shape of an existing item)
- **outfit:** `{pal:{cloak,scarf,hair,tunic,legs,boot,hat,hc,hc2,hc3?,stars?}}`. Animated palettes go through `outfitPal` (`hue`, `shimmer`). Hat kinds live in `drawHead`: hood, hoodears, hoodhorns, mask, skull, tricorn, witch, helm, divehelm, goggles, halo, mushcap, paladin, bandana, beanie, tophat, flower, ponytail, antlers, crown.
- **melee:** `{k,short?,c:[4 colours],arc:[4 colours dark→white],snd}`. Kinds live in `drawMelee`: staff, cutlass, sword, flamberge, scythe, anchor, oar, trident, mace, spear, harpoon, axe, broom, wrench, mushstaff, icestaff, dagger, glaive, umbrella, fishrod, pan, key, torch. `short:1` means a one-handed weapon. `snd` is a `HITSND` key: pirate, frost, fire, splash, gear, shadow, star, shroom, bone, holy, metal, wood.
- **lantern:** `{k,fr,fr2,gl,fl:[2],lt:[r,g,b],lr?}`. `lt` tints the world light and `lr` scales its radius. Drawn about 7x11px, hanging from `y-5`. Kinds (each is used by one item, so pick an unused one or add a new one): box, ship, shade, hurricane, tincan, signal, lighthouse, knit, orb, monstrance, fortune, drop, jar, honeypot, potion, spice, candle, teacup, pumpkin, gourd, paper, festival, crystal, geode, heart, ember, storm, bottle, cocoon, hive, snowglobe, cage, lure, gear, star, mush, skull, shell, moon, birdcage.
- **back:** kinds live in `drawBack`:
  - wings, with `st`: feather, bat, shard, mech, seraph, phoenix, drake, monarch, fairy, luna, dusk, bee
  - cape, with `st`: royal or ragged, or `stars:1`
  - bird, with `v`: parrot, crow, owl, mech or duck, plus optional `coin:1` and `hat:1`
  - pack, satchel, bedroll, basket, lunchbox, tank, gearpack, quiver, lute, shield, shell, orbit
  - banner, with `st`: jolly or pennant
  - drums, balloon (`st:'star'`), serpent, shards, hoop
  - Optional `shed:'glyph'` and `shedUp:1` for LEGENDARY+ particles. Keep items clear of the body: the cloak hides anything within ~4px of `S[0]`.
- **trail:** `{ts,gc (dash afterimage colour),cols:[3],ring,gl?,rainbow?}`. `ts` is the motion: wisp, flutter, drip, puff, rise, streak, sparkle, fall, pop or print. Pick the motion before picking colours.
- **spell:** `{k,cols:[core,mid,dark],tr:[3 trail colours],lt:[r,g,b],gl?,rainbow?}`. Bolt kinds live in `drawBolt0` plus `boltX`: orb, shard, skull, star, bubble, cannon, gear, bat, leaf, cross, heart, snow, arrow, note, comet, crescent, moth, zap, rocket, firebird, card, rock, mallow, bean, meatball, goo, wisp, icecube, drop, corn, bee, firefly, fireball, lance, plane.
- **hit:** `{hs,cols:[3],gl?,ring?,word?,multi?}`. `hs` is the shape: spark, puff, crumb, pepper, flick, star4, float, needle, flutter, confetti, splat, fountain, shards, pillar, dizzy, zap, comic (word on a starburst; `zz:1` adds bolts, `conf:1` adds confetti), prism, corona, shatter or slash. A ring only shows at EPIC+.
- **pose:** `{k,cols,gl?}`. Kinds are the keys of `POSES` (17 of them; grep it).
- `gl` is a particle glyph from `GLY`. `'coin'` is special-cased by `drawCoin`.

**The #1 bug class:** a data entry whose `k`/kind has no renderer case fails silently. Either reuse an existing kind with new colours (preferred, zero risk), or add the renderer case in the same patch. Hero items deserve a new kind: a new hat, weapon or bolt shape.

## Style rules
- Original designs only. No recreating named characters or skins from other games.
- Names and descriptions are UPPERCASE. The font is 5x5: letters, digits and basic punctuation (`.,!?-:'/+%()`).
- Descriptions are short and dry, under ~40 characters, e.g. `'THE SEA TOOK THE SHIP. NOT THE HAT.'`
- Pixel art reads at a few pixels, so use strong silhouettes and 3–4 shade ramps (`shd()`/`lit()` helpers).
- Tokens are earned only by playing. Never add real money.

## Verify by playing, not by reading
- Start the preview with `preview_start {name:"lanternfall"}`. The config is in `C:\Users\alex\Desktop\scrapline\.claude\launch.json`, port 8799. Then open `http://localhost:8799/lanternfall.html`.
- The pane is often hidden, which throttles rAF. Drive the game from javascript_tool with `step(DT);clearPressed()` loops plus `render()`.
- **Stress test** every new item:
  1. Save `localStorage.getItem('lanternfall_meta_v1')` first.
  2. Set `META.owned[id]=1` for each new item, then `equip(id)` it and clear `PL.look=null`.
  3. Inside `startGame(0)`, run ~36 frames of attack/cast/dash/jump. Set `K.KeyX/KeyV/KeyC/KeyZ` and also `KP` for the press.
  4. Collect `window.onerror`, check `isNaN(PL.x)`, and render the shop (`openShop()`) and locker (`openLocker()`) pages.
  5. Restore the save afterwards.
- **Screenshots:** copy the canvas into an overlay `<canvas id="ov">` with `transform:none` and `image-rendering:pixelated`. The global `canvas{transform}` CSS also hits injected canvases. Crop and scale up so the pixel art is readable.
- Previews must never step with dt=0. The lantern pendulum turns NaN and kills the render loop. `pvArea` already guards this; don't remove the guard.

## Deliver
1. A new bundle and/or new standalone items, as the user asks.
2. A rebuild that passes the syntax check.
3. A zero-error stress run.
4. A screenshot of the new set in the shop and in the locker.
