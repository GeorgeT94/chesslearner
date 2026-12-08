import { readFileSync } from 'node:fs';
import { Chess } from 'chess.js';
for (const p of JSON.parse(readFileSync('data/sel.json','utf8'))) {
  const c = new Chess(p.fen);
  const san = [];
  for (const u of p.sol) san.push(c.move({from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]}).san);
  const b = new Chess(p.fen);
  console.log(`\n== ${p.day} ${p.role} ${p.id} ${p.rating} ${p.fen.split(' ')[1]} to move: ${san.join(' ')}`);
  console.log(b.ascii());
}
