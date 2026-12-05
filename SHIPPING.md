# Shipping Lanternfall

Same system as Stack Casino. People only ever get `launcher.html`; it pulls
`dist/lanternfall.html` from the public GitHub repo each time it opens and caches it
for offline play. Saves live in the launcher's own localStorage, so they survive updates.

| File | What it does |
|---|---|
| **1 - Play.cmd** | Opens your working copy |
| **2 - Try before shipping.cmd** | Rebuilds + stamps into `dist/` and opens it. Sends nothing. |
| **4 - Ship.cmd** | Asks what changed, rebuilds, syntax-checks, commits, pushes |
| **5 - First time setup.cmd** | One-time: points the launcher at your repo, `git init`, adds the remote |

`ship.js` always rebuilds from `tools/patch16.py` first and refuses to publish if the build
or the JS syntax check fails. Versions are `YYYY.MM.DD.N`. Don't hand-edit `dist/`.

Terminal equivalents: `node ship.js setup <user> [repo]`, `node ship.js "notes"`,
`node ship.js --local "notes"`, `node ship.js status`.

Rolling back: `git revert <bad-commit>` then ship again.
