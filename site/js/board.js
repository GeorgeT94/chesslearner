// A small click-to-move chess board built on chess.js.
import { Chess } from '../vendor/chess.js';

const GLYPH = { k: '♚', q: '♛', r: '♜', b: '♝', n: '♞', p: '♟' };
const FILES = 'abcdefgh';

export class Board {
  /**
   * @param {HTMLElement} el container
   * @param {object} opts { fen, orientation: 'w'|'b', interactive, onMove(move) -> void }
   */
  constructor(el, opts = {}) {
    this.el = el;
    this.el.classList.add('board');
    this.chess = new Chess(opts.fen);
    this.orientation = opts.orientation || this.chess.turn();
    this.interactive = !!opts.interactive;
    this.onMove = opts.onMove || (() => {});
    this.selected = null;
    this.lastMove = null;
    this.marks = {}; // square -> css class
    this.squares = {};
    this.build();
    this.render();
  }

  build() {
    this.el.innerHTML = '';
    this.squares = {};
    const ranks = this.orientation === 'w' ? [8, 7, 6, 5, 4, 3, 2, 1] : [1, 2, 3, 4, 5, 6, 7, 8];
    const files = this.orientation === 'w' ? FILES.split('') : FILES.split('').reverse();
    ranks.forEach((rank, ri) => {
      files.forEach((file, fi) => {
        const sq = file + rank;
        const d = document.createElement('button');
        d.type = 'button';
        d.className = 'sq ' + ((FILES.indexOf(file) + rank) % 2 === 1 ? 'light' : 'dark');
        d.dataset.sq = sq;
        d.setAttribute('aria-label', sq);
        if (fi === 0) d.dataset.rank = rank;
        if (ri === 7) d.dataset.file = file;
        d.addEventListener('click', () => this.click(sq));
        this.el.appendChild(d);
        this.squares[sq] = d;
      });
    });
  }

  setOrientation(color) {
    if (color === this.orientation) return;
    this.orientation = color;
    this.build();
    this.render();
  }

  setPosition(fen) {
    this.chess.load(fen);
    this.selected = null;
    this.lastMove = null;
    this.marks = {};
    this.render();
  }

  setInteractive(v) {
    this.interactive = v;
    this.selected = null;
    this.render();
  }

  mark(square, cls) {
    this.marks[square] = cls;
    this.render();
  }

  clearMarks() {
    this.marks = {};
    this.render();
  }

  /** Play a move given in UCI (e2e4, e7e8q). Returns the chess.js move or null. */
  play(uci) {
    const m = { from: uci.slice(0, 2), to: uci.slice(2, 4) };
    if (uci.length > 4) m.promotion = uci[4];
    let move;
    try { move = this.chess.move(m); } catch { return null; }
    this.lastMove = [move.from, move.to];
    this.selected = null;
    this.render();
    return move;
  }

  undo() {
    this.chess.undo();
    const h = this.chess.history({ verbose: true });
    const last = h[h.length - 1];
    this.lastMove = last ? [last.from, last.to] : null;
    this.render();
  }

  click(sq) {
    if (!this.interactive) return;
    const piece = this.chess.get(sq);
    if (this.selected) {
      if (sq === this.selected) { this.selected = null; this.render(); return; }
      const legal = this.chess.moves({ square: this.selected, verbose: true }).filter(m => m.to === sq);
      if (legal.length) {
        const from = this.selected;
        if (legal.some(m => m.promotion)) {
          this.askPromotion(this.chess.turn()).then(p => {
            if (p) this.onMove(from + sq + p);
          });
        } else {
          this.onMove(from + sq);
        }
        this.selected = null;
        this.render();
        return;
      }
    }
    this.selected = piece && piece.color === this.chess.turn() ? sq : null;
    this.render();
  }

  askPromotion(color) {
    return new Promise(resolve => {
      const box = document.createElement('div');
      box.className = 'promo';
      box.innerHTML = '<p>Promote to</p>';
      ['q', 'r', 'b', 'n'].forEach(p => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'piece ' + color;
        b.textContent = GLYPH[p] + '︎';
        b.setAttribute('aria-label', { q: 'queen', r: 'rook', b: 'bishop', n: 'knight' }[p]);
        b.onclick = () => { box.remove(); resolve(p); };
        box.appendChild(b);
      });
      const c = document.createElement('button');
      c.type = 'button';
      c.className = 'cancel';
      c.textContent = 'Cancel';
      c.onclick = () => { box.remove(); resolve(null); };
      box.appendChild(c);
      this.el.appendChild(box);
    });
  }

  render() {
    const targets = this.selected
      ? new Set(this.chess.moves({ square: this.selected, verbose: true }).map(m => m.to))
      : new Set();
    const checkSq = this.chess.inCheck() ? this.kingSquare(this.chess.turn()) : null;
    for (const [sq, d] of Object.entries(this.squares)) {
      const p = this.chess.get(sq);
      d.innerHTML = p ? `<span class="piece ${p.color}">${GLYPH[p.type]}︎</span>` : '';
      d.classList.toggle('selected', sq === this.selected);
      d.classList.toggle('target', targets.has(sq));
      d.classList.toggle('capture', targets.has(sq) && !!p);
      d.classList.toggle('last', !!this.lastMove && this.lastMove.includes(sq));
      d.classList.toggle('check', sq === checkSq);
      d.classList.remove('good', 'bad', 'hint');
      if (this.marks[sq]) d.classList.add(this.marks[sq]);
      d.classList.toggle('clickable', this.interactive);
    }
  }

  kingSquare(color) {
    for (const row of this.chess.board()) for (const c of row) if (c && c.type === 'k' && c.color === color) return c.square;
    return null;
  }
}
