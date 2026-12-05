#!/usr/bin/env node
/* ============================================================================
   ship.js — build + publish Lanternfall (same pattern as Stack Casino).

     node ship.js setup <github-user> [repo]   one-time: wire the launcher up
     node ship.js "what changed"               build, stamp, commit, push
     node ship.js --local "what changed"       build into dist/ but don't push
     node ship.js status                       what's shipped vs what's local

   Shipping does, in order:
     1. rebuild lanternfall.html from tools/patch16.py
     2. syntax-check the game script with node --check
     3. stamp a version into dist/lanternfall.html (+ dist/version.json)
     4. git commit + push
   launcher.html downloads dist/lanternfall.html next time it is opened.
   ========================================================================== */
const fs = require('fs');
const path = require('path');
const os = require('os');
const { execFileSync } = require('child_process');

const ROOT     = __dirname;
const GAME     = path.join(ROOT, 'lanternfall.html');
const SOURCE   = path.join(ROOT, 'lanternfall.backup-pre-16bit.html');
const LAUNCHER = path.join(ROOT, 'launcher.html');
const DIST     = path.join(ROOT, 'dist');
const TAG      = v => `<meta name="lf-version" content="${v}">`;

const read  = f => fs.readFileSync(f, 'utf8');
const write = (f, s) => fs.writeFileSync(f, s);
const die   = m => { console.error('\n  ' + m + '\n'); process.exit(1); };

function git(...args) { return execFileSync('git', args, { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim(); }
function gitSoft(...args) { try { return git(...args); } catch (e) { return null; } }

/* D: may be exFAT, which records no ownership, so git calls the repo "dubious". Allow-list it once. */
function ensureTrusted() {
  if (!fs.existsSync(path.join(ROOT, '.git'))) return;
  try { git('status', '--porcelain'); } catch (e) {
    if (!/dubious ownership/i.test(String(e.stderr || ''))) return;
    const p = ROOT.replace(/\\/g, '/');
    console.log(`  allow-listing ${p} with git`);
    try { execFileSync('git', ['config', '--global', '--add', 'safe.directory', p], { stdio: 'ignore' }); } catch (e2) {}
  }
}

/* ---------- versions: YYYY.MM.DD.N, never reused, never go down ---------- */
const vKey = v => { const m = /^(\d{4})\.(\d{2})\.(\d{2})\.(\d+)$/.exec(v || ''); return m ? (+m[1] * 1e10 + +m[2] * 1e8 + +m[3] * 1e6 + +m[4]) : -1; };
function highestShipped() {
  let best = null, bk = -1;
  const consider = v => { const k = vKey(v); if (k > bk) { bk = k; best = v; } };
  const f = path.join(DIST, 'version.json');
  if (fs.existsSync(f)) { try { consider(JSON.parse(read(f)).version); } catch (e) {} }
  const log = gitSoft('log', '--format=%s');
  if (log) for (const line of log.split('\n')) consider(line.trim().split(/\s+/)[0]);
  return best;
}
function nextVersion() {
  const d = new Date(), today = [d.getFullYear(), String(d.getMonth() + 1).padStart(2, '0'), String(d.getDate()).padStart(2, '0')].join('.');
  const hi = highestShipped(), m = /^(\d{4}\.\d{2}\.\d{2})\.(\d+)$/.exec(hi || '');
  return m && m[1] === today ? `${today}.${+m[2] + 1}` : `${today}.1`;
}

/* ---------- build ---------- */
function build() {
  if (!fs.existsSync(SOURCE)) die('lanternfall.backup-pre-16bit.html is missing - it is the source every build starts from.');
  let ok = false;
  for (const py of ['python', 'py', 'python3']) {
    try { execFileSync(py, [path.join('tools', 'patch16.py'), path.basename(SOURCE), path.basename(GAME)], { cwd: ROOT, stdio: 'inherit' }); ok = true; break; }
    catch (e) { if (e.status) die('tools/patch16.py failed (printed above). Nothing was shipped.'); }
  }
  if (!ok) die('Python is needed to build Lanternfall (tools/patch16.py).');
  const html = read(GAME), m = html.match(/<script>([\s\S]*)<\/script>/);
  if (!m) die('lanternfall.html has no <script> block.');
  const tmp = path.join(os.tmpdir(), 'lf_check_' + process.pid + '.js');
  write(tmp, m[1]);
  try { execFileSync(process.execPath, ['--check', tmp], { stdio: 'inherit' }); }
  catch (e) { die('The game script has a syntax error (printed above). Nothing was shipped.'); }
  finally { try { fs.unlinkSync(tmp); } catch (e) {} }
  return html;
}

/* ---------- setup ---------- */
function setup(user, repo) {
  repo = repo || 'lanternfall';
  if (!user) die('Usage: node ship.js setup <github-user> [repo-name]');
  const L = read(LAUNCHER);
  if (!/user:\s*'[^']*'/.test(L)) die('Could not find the SRC block in launcher.html.');
  write(LAUNCHER, L.replace(/user:\s*'[^']*'/, `user:   '${user}'`).replace(/repo:\s*'[^']*'/, `repo:   '${repo}'`));
  if (!fs.existsSync(path.join(ROOT, '.git'))) { git('init'); console.log('  git repo initialised'); }
  ensureTrusted();
  if ((gitSoft('rev-parse', '--abbrev-ref', 'HEAD') || '') !== 'main') { gitSoft('branch', '-M', 'main'); gitSoft('symbolic-ref', 'HEAD', 'refs/heads/main'); }
  if (!gitSoft('remote', 'get-url', 'origin')) { git('remote', 'add', 'origin', `https://github.com/${user}/${repo}.git`); console.log(`  remote origin -> github.com/${user}/${repo}`); }
  console.log(`\n  Launcher now points at github.com/${user}/${repo}\n  Next: run "4 - Ship.cmd" once to put the first build up.\n`);
}

function status() {
  console.log('\n  shipped build  ' + (highestShipped() || '(nothing shipped yet)'));
  console.log('  next ship      ' + nextVersion());
  const dirty = gitSoft('status', '--porcelain');
  console.log('  uncommitted    ' + (dirty ? dirty.split('\n').length + ' file(s)' : 'none'));
  const u = /user:\s*'([^']*)'/.exec(read(LAUNCHER)), r = /repo:\s*'([^']*)'/.exec(read(LAUNCHER));
  console.log('  launcher       ' + (u && u[1] !== 'USER' ? `${u[1]}/${r[1]}` : 'NOT CONFIGURED - run 5 - First time setup.cmd') + '\n');
}

/* ---------- ship ---------- */
function ship(notes, local) {
  const html = build();
  const version = nextVersion();
  const out = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + TAG(version));
  if (out === html) die('Could not find <meta charset="utf-8"> to stamp the version next to.');
  fs.mkdirSync(DIST, { recursive: true });
  write(path.join(DIST, 'lanternfall.html'), out);
  write(path.join(DIST, 'version.json'), JSON.stringify({ version, notes: notes || '', bytes: Buffer.byteLength(out), at: new Date().toISOString() }, null, 2) + '\n');
  console.log(`\n  built ${version}  (${(Buffer.byteLength(out) / 1024).toFixed(0)} KB)`);
  if (local) { console.log('  --local: stopped before git. dist/ is up to date.\n'); return; }

  if (!fs.existsSync(path.join(ROOT, '.git'))) die('No git repo yet. Run "5 - First time setup.cmd" first.');
  ensureTrusted();
  if (!gitSoft('config', 'user.email')) {
    const u = (/user:\s*'([^']*)'/.exec(read(LAUNCHER)) || [])[1] || 'lanternfall';
    git('config', 'user.name', u); git('config', 'user.email', u + '@users.noreply.github.com');
    console.log('  git identity for this repo -> ' + u + ' (GitHub no-reply email)');
  }
  git('add', '-A');
  if (!gitSoft('diff', '--cached', '--name-only')) { console.log('  nothing changed since the last ship.\n'); return; }
  git('commit', '-m', `${version}${notes ? ' - ' + notes : ''}`);
  try { git('push', '-u', 'origin', gitSoft('rev-parse', '--abbrev-ref', 'HEAD') || 'main'); }
  catch (e) { die('Commit made, but the push failed:\n  ' + String(e.stderr || e.message).trim() + '\n\n  Usually: the GitHub repo does not exist yet, or git is not signed in.'); }
  console.log(`  pushed ${version}. Everyone gets it next time they open launcher.html.\n`);
}

const [cmd, ...rest] = process.argv.slice(2);
if (cmd === 'setup') setup(rest[0], rest[1]);
else if (cmd === 'status') status();
else if (cmd === '--local') ship(rest.join(' '), true);
else if (!cmd) die('Say what changed:  node ship.js "new storm chapter"');
else ship([cmd, ...rest].join(' '), false);
