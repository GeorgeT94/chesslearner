import { Board } from './board.js';

// Week 1, Monday of the curriculum. Every date maps to a week and a day from here.
const ANCHOR = Date.UTC(2026, 11, 7);
const DAY_MS = 86400000;
const DAY_NAMES = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

const mod = (a, n) => ((a % n) + n) % n;
const $ = sel => document.querySelector(sel);

function todayISO() {
  const d = new Date();
  return isoOf(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
}
function isoOf(ms) { return new Date(ms).toISOString().slice(0, 10); }
function msOf(iso) { const [y, m, d] = iso.split('-').map(Number); return Date.UTC(y, m - 1, d); }
const linkFor = (iso, today) => (iso === today ? './' : '?date=' + iso);

function slotFor(iso, weekCount) {
  const n = Math.round((msOf(iso) - ANCHOR) / DAY_MS);
  return { weekday: mod(n, 7), contentWeek: mod(Math.floor(n / 7), weekCount) };
}

// Progress is stored per date so each day's puzzles can be ticked off.
const store = {
  key: iso => 'chesslearner:' + iso,
  get(iso) { try { return JSON.parse(localStorage.getItem(this.key(iso))) || {}; } catch { return {}; } },
  set(iso, v) { try { localStorage.setItem(this.key(iso), JSON.stringify(v)); } catch { /* private mode */ } },
};

async function loadJSON(path) {
  const r = await fetch(path, { cache: 'no-cache' });
  if (!r.ok) throw new Error('Could not load ' + path);
  return r.json();
}

let board, lesson, iso, progress;
let view = null; // 'lesson' or a puzzle index
let busy = false;
let ply = 0;
let exStep = 0;

async function main() {
  const params = new URLSearchParams(location.search);
  const today = todayISO();
  iso = /^\d{4}-\d{2}-\d{2}$/.test(params.get('date') || '') ? params.get('date') : today;
  if (iso > today) iso = today;

  const index = await loadJSON('content/index.json');
  const { weekday, contentWeek } = slotFor(iso, index.weeks.length);
  const week = await loadJSON('content/' + index.weeks[contentWeek] + '.json');
  lesson = week.days[weekday];
  progress = store.get(iso);

  renderHeader(today, week, weekday);
  renderLessonText();
  board = new Board($('#board'), { fen: lesson.example.fen, orientation: lesson.example.orientation, onMove: uci => attempt(uci) });

  document.querySelectorAll('.tab').forEach(t => t.addEventListener('click', () => show(t.dataset.tab === 'lesson' ? 'lesson' : Number(t.dataset.tab))));
  $('#ex-next').onclick = () => {
    if (exStep >= lesson.example.moves.length) { show(firstUnsolved()); return; }
    board.play(lesson.example.moves[exStep].uci); exStep++; updateExample();
  };
  $('#ex-back').onclick = () => { if (exStep > 0) { board.undo(); exStep--; updateExample(); } };
  $('#ex-reset').onclick = () => { board.setPosition(lesson.example.fen); exStep = 0; updateExample(); };
  $('#pz-hint').onclick = hint;
  $('#pz-solution').onclick = showSolution;
  $('#pz-reset').onclick = () => show(view, true);
  $('#pz-next').onclick = () => show(view < 2 ? view + 1 : 'lesson');

  const start = params.get('p');
  show(start && /^[123]$/.test(start) ? Number(start) - 1 : 'lesson');
}

const firstUnsolved = () => [0, 1, 2].find(i => !progress[i]) ?? 0;

function renderHeader(today, week, weekday) {
  const date = new Date(msOf(iso));
  $('#date').textContent = date.toLocaleDateString(undefined, { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' }) + ` · Week ${week.week}`;
  $('#level').textContent = lesson.level;
  $('#concept').textContent = lesson.concept;
  document.title = `${lesson.concept} · Chess Learner`;

  $('#prev').href = '?date=' + isoOf(msOf(iso) - DAY_MS);
  if (iso >= today) $('#next').setAttribute('aria-disabled', 'true');
  else $('#next').href = linkFor(isoOf(msOf(iso) + DAY_MS), today);

  const strip = $('#strip');
  strip.innerHTML = '';
  const monday = msOf(iso) - weekday * DAY_MS;
  week.days.forEach((d, i) => {
    const dIso = isoOf(monday + i * DAY_MS);
    const done = Object.values(store.get(dIso)).filter(Boolean).length;
    const a = document.createElement(dIso <= today ? 'a' : 'span');
    if (dIso <= today) a.href = linkFor(dIso, today);
    a.className = 'strip-day' + (i === weekday ? ' current' : '') + (done >= 3 ? ' done' : '');
    a.innerHTML = `<span class="dname">${DAY_NAMES[i]}</span><span class="dconcept">${d.concept}</span>`;
    a.title = d.concept + (done ? ` (${done}/3 solved)` : '');
    strip.appendChild(a);
  });
}

function renderLessonText() {
  $('#idea').textContent = lesson.idea;
  $('#explanation').innerHTML = lesson.explanation.map(p => `<p>${p}</p>`).join('');
  $('#spot').innerHTML = lesson.spot.map(s => `<li>${s}</li>`).join('');
  $('#takeaway').textContent = lesson.takeaway;
}

function markTabs() {
  document.querySelectorAll('.tab').forEach(t => {
    const key = t.dataset.tab === 'lesson' ? 'lesson' : Number(t.dataset.tab);
    t.setAttribute('aria-selected', String(key === view));
    t.classList.toggle('done', key !== 'lesson' && !!progress[key]);
  });
}

function show(which, restart = false) {
  if (busy && !restart && which === view) return;
  busy = false;
  view = which;
  markTabs();
  $('.panel').scrollTop = 0;
  if (which === 'lesson') {
    $('#lesson-view').hidden = false;
    $('#puzzle-view').hidden = true;
    const ex = lesson.example;
    board.setOrientation(ex.orientation || ex.fen.split(' ')[1]);
    board.setPosition(ex.fen);
    board.setInteractive(false);
    exStep = 0;
    updateExample();
    return;
  }
  $('#lesson-view').hidden = true;
  $('#puzzle-view').hidden = false;
  const pz = lesson.puzzles[which];
  const side = pz.fen.split(' ')[1];
  board.setOrientation(side);
  board.setPosition(pz.fen);
  board.setInteractive(true);
  ply = 0;
  $('#pz-side').textContent = `${side === 'w' ? 'White' : 'Black'} to move.`;
  $('#pz-rating').textContent = pz.rating ? `Rating ${pz.rating}` : '';
  $('#pz-explain').hidden = true;
  $('#pz-next').hidden = true;
  $('#pz-source').innerHTML = pz.source ? `Puzzle from <a href="${pz.source.url}" target="_blank" rel="noopener">${pz.source.name} #${pz.source.id}</a>` : '';
  setStatus(progress[which] ? 'Solved before. Try it again!' : 'Find the best move.');
}

function updateExample() {
  const ex = lesson.example;
  $('#note').textContent = exStep === 0 ? ex.intro : ex.moves[exStep - 1].note;
  $('#ex-back').disabled = exStep === 0;
  $('#ex-next').innerHTML = exStep === ex.moves.length ? 'Puzzles &rarr;' : 'Next move';
  $('#ex-step').textContent = `${exStep}/${ex.moves.length}`;
}

function setStatus(text, cls) {
  const s = $('#pz-status');
  s.textContent = text;
  s.className = 'status ' + (cls || '');
}

function finish(how) {
  const pz = lesson.puzzles[view];
  board.setInteractive(false);
  setStatus(how === 'shown' ? 'Here is the solution.' : 'Solved! Well done.', how === 'shown' ? '' : 'good');
  $('#pz-explain').hidden = !pz.explanation;
  $('#pz-explain').textContent = pz.explanation || '';
  $('#pz-next').hidden = false;
  $('#pz-next').innerHTML = view < 2 ? 'Next puzzle &rarr;' : 'Back to lesson';
  if (how !== 'shown') {
    progress[view] = true;
    store.set(iso, progress);
    markTabs();
  }
}

function attempt(uci) {
  if (busy || view === 'lesson') return;
  const pz = lesson.puzzles[view];
  const expected = pz.solution[ply];
  const move = board.play(uci);
  if (!move) return;
  const isMate = board.chess.isCheckmate();
  const at = view;
  if (uci === expected || isMate) {
    board.mark(move.to, 'good');
    ply++;
    if (isMate || ply >= pz.solution.length) { finish('solved'); return; }
    setStatus('Good move! Keep going.', 'good');
    busy = true;
    setTimeout(() => {
      if (view !== at) return;
      board.play(pz.solution[ply]);
      ply++;
      busy = false;
      setStatus('Your move.');
    }, 600);
  } else {
    board.mark(move.to, 'bad');
    setStatus('Not quite. Try again.', 'bad');
    busy = true;
    setTimeout(() => { if (view !== at) return; board.undo(); board.clearMarks(); busy = false; }, 700);
  }
}

function hint() {
  if (view === 'lesson') return;
  const pz = lesson.puzzles[view];
  setStatus(pz.hint || 'Look for the most forcing move.');
  const exp = pz.solution[ply];
  if (exp) board.mark(exp.slice(0, 2), 'hint');
}

function showSolution() {
  if (busy || view === 'lesson') return;
  const pz = lesson.puzzles[view];
  board.setInteractive(false);
  busy = true;
  const at = view;
  const step = () => {
    if (view !== at) return;
    if (ply >= pz.solution.length) { busy = false; finish('shown'); return; }
    board.play(pz.solution[ply]);
    ply++;
    setTimeout(step, 700);
  };
  step();
}

main().catch(err => {
  $('#concept').textContent = 'Something went wrong';
  $('#idea').textContent = err.message;
});
