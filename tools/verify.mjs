// Checks lesson content: every move is legal, and every puzzle move the player
// must find is clearly the best one (Stockfish, MultiPV 2).
// Usage: node verify.mjs ../site/content/w1.json [depth]
import { readFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import { Chess } from 'chess.js';

const require = createRequire(import.meta.url);
const enginePath = require.resolve('stockfish/bin/stockfish-19-lite-single.js');
const file = process.argv[2];
const depth = Number(process.argv[3] || 18);
const week = JSON.parse(readFileSync(file, 'utf8'));

const engine = spawn(process.execPath, [enginePath]);
let buf = '';
const waiters = [];
engine.stdout.on('data', d => {
  buf += d.toString();
  let i;
  while ((i = buf.indexOf('\n')) >= 0) {
    const line = buf.slice(0, i).trim();
    buf = buf.slice(i + 1);
    waiters.forEach(w => w(line));
  }
});
const send = s => engine.stdin.write(s + '\n');
const until = pred => new Promise(res => {
  const lines = [];
  const w = line => { lines.push(line); if (pred(line)) { waiters.splice(waiters.indexOf(w), 1); res(lines); } };
  waiters.push(w);
});

async function analyse(fen) {
  send('ucinewgame');
  send('position fen ' + fen);
  send(`go depth ${depth}`);
  const lines = await until(l => l.startsWith('bestmove'));
  const pv = {};
  for (const l of lines) {
    const m = l.match(/ depth (\d+) .*multipv (\d) score (cp|mate) (-?\d+).* pv (\S+)/);
    if (m && Number(m[1]) === depth) pv[m[2]] = { kind: m[3], v: Number(m[4]), move: m[5] };
  }
  return pv;
}

// Convert a score to a single number from the mover's side (mates dominate).
const val = s => !s ? -1e9 : s.kind === 'mate' ? (s.v > 0 ? 100000 - s.v : -100000 - s.v) : s.v;
const fmt = s => !s ? 'none' : s.kind === 'mate' ? `#${s.v}` : (s.v / 100).toFixed(2);

send('uci');
await until(l => l === 'uciok');
send('setoption name MultiPV value 2');
send('isready');
await until(l => l === 'readyok');

let problems = 0;
const fail = msg => { problems++; console.log('  FAIL ' + msg); };

for (const day of week.days) {
  console.log(`\n${day.concept}`);
  // Worked example: legality only.
  const ex = new Chess(day.example.fen);
  for (const [i, m] of day.example.moves.entries()) {
    try { ex.move({ from: m.uci.slice(0, 2), to: m.uci.slice(2, 4), promotion: m.uci[4] }); }
    catch { fail(`example move ${i + 1} ${m.uci} is illegal`); break; }
  }
  for (const [pi, pz] of day.puzzles.entries()) {
    const c = new Chess(pz.fen);
    const notes = [];
    for (let ply = 0; ply < pz.solution.length; ply++) {
      const uci = pz.solution[ply];
      const fen = c.fen();
      if (ply % 2 === 0) {
        const a = await analyse(fen);
        const best = a['1'], second = a['2'];
        let ok = best && best.move === uci;
        // A different mating move is fine too: the site accepts any checkmate.
        const isMateIn1 = best && best.kind === 'mate' && best.v === 1;
        if (!ok && isMateIn1) {
          const t = new Chess(fen); t.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci[4] });
          ok = t.isCheckmate();
        }
        const gap = val(best) - val(second);
        const unique = isMateIn1 || !second || gap >= 150 || (best.kind === 'mate' && second.kind !== 'mate');
        notes.push(`${uci}: best ${best?.move} ${fmt(best)}, 2nd ${second?.move} ${fmt(second)}`);
        if (!ok) fail(`puzzle ${pi + 1} ply ${ply + 1}: expected ${uci}, engine prefers ${best?.move} (${fmt(best)})`);
        else if (!unique) fail(`puzzle ${pi + 1} ply ${ply + 1}: ${uci} is not clearly better than ${second.move} (${fmt(best)} vs ${fmt(second)})`);
      } else {
        const a = await analyse(fen);
        if (a['1'] && a['1'].move !== uci) notes.push(`(reply ${uci}; engine's best defence is ${a['1'].move} ${fmt(a['1'])})`);
      }
      try { c.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci[4] }); }
      catch { fail(`puzzle ${pi + 1}: move ${uci} is illegal`); break; }
    }
    const end = c.isCheckmate() ? 'checkmate' : 'final position';
    if (!c.isCheckmate()) {
      const a = await analyse(c.fen());
      const s = a['1'];
      // Score is from the side to move, i.e. the opponent of the solver.
      notes.push(`${end}: solver ${s ? fmt({ ...s, v: -s.v }) : '?'}`);
      if (s && val(s) > -150) fail(`puzzle ${pi + 1}: solver is not clearly winning at the end (${fmt(s)} for opponent)`);
    } else notes.push(end);
    console.log(`  puzzle ${pi + 1}: ` + notes.join(' | '));
  }
}
send('quit');
console.log(problems ? `\n${problems} problem(s) found.` : '\nAll puzzles verified.');
process.exit(problems ? 1 : 0);
