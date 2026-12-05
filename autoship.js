#!/usr/bin/env node
/* autoship.js — run by a Claude Code Stop hook at the end of every turn.
   If anything in this folder changed since the last commit, it ships it (ship.js:
   rebuild, syntax check, stamp, commit, push). Quiet when there is nothing to do.
   Never throws: a failed ship is logged to .autoship.log and nothing is published. */
const fs = require('fs'), path = require('path'), os = require('os');
const { execFileSync } = require('child_process');
const ROOT = __dirname, LOG = path.join(ROOT, '.autoship.log'), LOCK = path.join(os.tmpdir(), 'lanternfall-autoship.lock');
const log = m => { try { fs.appendFileSync(LOG, `[${new Date().toISOString()}] ${m}\n`); } catch (e) {} };

try {
  if (!fs.existsSync(path.join(ROOT, '.git'))) process.exit(0);
  // one ship at a time (two sessions can stop together); a lock older than 5 min is stale
  try { const st = fs.statSync(LOCK); if (Date.now() - st.mtimeMs < 300000) process.exit(0); } catch (e) {}
  fs.writeFileSync(LOCK, String(process.pid));
  try {
    const dirty = execFileSync('git', ['-c', 'safe.directory=*', 'status', '--porcelain'], { cwd: ROOT, encoding: 'utf8' }).trim();
    if (!dirty) process.exit(0);
    const files = dirty.split('\n').map(l => l.slice(3).trim()).filter(f => !f.startsWith('dist/'));
    if (!files.length) process.exit(0);
    const notes = 'auto: ' + files.slice(0, 4).map(f => path.basename(f)).join(', ') + (files.length > 4 ? ` +${files.length - 4} more` : '');
    const out = execFileSync(process.execPath, ['ship.js', notes], { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
    log('shipped - ' + notes + ' :: ' + (out.match(/pushed (\S+)/) || out.match(/nothing changed/) || ['?'])[0]);
  } finally { try { fs.unlinkSync(LOCK); } catch (e) {} }
} catch (e) {
  log('FAILED - ' + String(e.stderr || e.message).trim().split('\n').slice(-6).join(' | '));
}
process.exit(0);
