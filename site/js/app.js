import { Board } from './board.js';

// Week 1, Monday of the curriculum. Every date maps to a week and a day from here.
const ANCHOR = Date.UTC(2026, 11, 7);
const DAY_MS = 86400000;
const DAY_NAMES = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];

const mod = (a, n) => ((a % n) + n) % n;
const $ = sel => document.querySelector(sel);

function todayISO() {
  const d = new Date();
  return isoOf(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
}
function isoOf(ms) { return new Date(ms).toISOString().slice(0, 10); }
function msOf(iso) { const [y, m, d] = iso.split('-').map(Number); return Date.UTC(y, m - 1, d); }

function slotFor(iso, weekCount) {
  const n = Math.round((msOf(iso) - ANCHOR) / DAY_MS);
  const weekday = mod(n, 7);
  const cycleWeek = Math.floor(n / 7);
  return { weekday, contentWeek: mod(cycleWeek, weekCount) };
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

async function main() {
  const params = new URLSearchParams(location.search);
  const today = todayISO();
  let iso = params.get('date') && /^\d{4}-\d{2}-\d{2}$/.test(params.get('date')) ? params.get('date') : today;
  if (iso > today) iso = today;

  const index = await loadJSON('content/index.json');
  const { weekday, contentWeek } = slotFor(iso, index.weeks.length);
  const week = await loadJSON('content/' + index.weeks[contentWeek] + '.json');
  const lesson = week.days[weekday];

  renderHeader(iso, today, week, weekday, index.weeks.length);
  renderLesson(lesson);
  renderPuzzles(lesson, iso);
}

function renderHeader(iso, today, week, weekday, weekCount) {
  const date = new Date(msOf(iso));
  $('#date').textContent = date.toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
  $('#week').textContent = `Week ${week.week}: ${week.title}`;

  const prev = isoOf(msOf(iso) - DAY_MS);
  const next = isoOf(msOf(iso) + DAY_MS);
  $('#prev').href = '?date=' + prev;
  const nextLink = $('#next');
  if (iso >= today) nextLink.setAttribute('aria-disabled', 'true');
  else nextLink.href = next === today ? './' : '?date=' + next;

  const strip = $('#strip');
  strip.innerHTML = '';
  const monday = msOf(iso) - weekday * DAY_MS;
  week.days.forEach((d, i) => {
    const dIso = isoOf(monday + i * DAY_MS);
    const done = Object.values(store.get(dIso)).filter(Boolean).length;
    const a = document.createElement(dIso <= today ? 'a' : 'span');
    if (dIso <= today) a.href = dIso === today ? './' : '?date=' + dIso;
    a.className = 'strip-day' + (i === weekday ? ' current' : '') + (done >= 3 ? ' done' : '');
    a.innerHTML = `<span class="dname">${DAY_NAMES[i].slice(0, 3)}</span><span class="dconcept">${d.concept}</span>`;
    a.title = d.concept + (done ? ` (${done}/3 solved)` : '');
    strip.appendChild(a);
  });
}

function renderLesson(lesson) {
  document.title = `${lesson.concept} · Chess Learner`;
  $('#level').textContent = lesson.level;
  $('#concept').textContent = lesson.concept;
  $('#idea').textContent = lesson.idea;
  $('#explanation').innerHTML = lesson.explanation.map(p => `<p>${p}</p>`).join('');
  $('#spot').innerHTML = lesson.spot.map(s => `<li>${s}</li>`).join('');
  $('#takeaway').textContent = lesson.takeaway;

  const ex = lesson.example;
  $('#example-intro').textContent = ex.intro;
  const board = new Board($('#example-board'), { fen: ex.fen, orientation: ex.orientation });
  let step = 0;
  const note = $('#example-note');
  const update = () => {
    note.textContent = step === 0 ? (ex.start || 'Press Next to play through the example.') : ex.moves[step - 1].note;
    $('#ex-back').disabled = step === 0;
    $('#ex-next').disabled = step === ex.moves.length;
    $('#ex-step').textContent = `${step} / ${ex.moves.length}`;
  };
  $('#ex-next').onclick = () => { if (step < ex.moves.length) { board.play(ex.moves[step].uci); step++; update(); } };
  $('#ex-back').onclick = () => { if (step > 0) { board.undo(); step--; update(); } };
  $('#ex-reset').onclick = () => { board.setPosition(ex.fen); step = 0; update(); };
  update();
}

function renderPuzzles(lesson, iso) {
  const wrap = $('#puzzles');
  wrap.innerHTML = '';
  const progress = store.get(iso);
  lesson.puzzles.forEach((pz, i) => wrap.appendChild(puzzleCard(pz, i, iso, progress)));
}

function puzzleCard(pz, i, iso, progress) {
  const card = document.createElement('article');
  card.className = 'puzzle card';
  card.innerHTML = `
    <header><h3>Puzzle ${i + 1}</h3><span class="stars" aria-label="difficulty ${i + 1} of 3">${'★'.repeat(i + 1)}${'☆'.repeat(2 - i)}</span></header>
    <p class="prompt"></p>
    <div class="board-wrap"><div class="pboard"></div></div>
    <p class="status" role="status"></p>
    <div class="controls">
      <button type="button" class="hint-btn">Hint</button>
      <button type="button" class="solution-btn">Show solution</button>
      <button type="button" class="reset-btn">Restart</button>
    </div>
    <p class="explain" hidden></p>`;
  const side = pz.fen.split(' ')[1] === 'w' ? 'White' : 'Black';
  card.querySelector('.prompt').textContent = pz.prompt || `${side} to move.`;
  const status = card.querySelector('.status');
  const explain = card.querySelector('.explain');
  let ply = 0;
  let busy = false;

  const board = new Board(card.querySelector('.pboard'), { fen: pz.fen, interactive: true, onMove: uci => attempt(uci) });

  const setStatus = (text, cls) => { status.textContent = text; status.className = 'status ' + (cls || ''); };
  const solved = how => {
    board.setInteractive(false);
    setStatus(how === 'shown' ? 'Here is the solution.' : 'Solved! Well done.', how === 'shown' ? '' : 'good');
    explain.hidden = !pz.explanation;
    explain.textContent = pz.explanation || '';
    if (how !== 'shown') {
      progress[i] = true;
      store.set(iso, progress);
      card.classList.add('solved');
    }
  };

  function attempt(uci) {
    if (busy) return;
    const expected = pz.solution[ply];
    const move = board.play(uci);
    if (!move) return;
    const isMate = board.chess.isCheckmate();
    if (uci === expected || isMate) {
      board.mark(move.to, 'good');
      ply++;
      if (isMate || ply >= pz.solution.length) { solved('solved'); return; }
      setStatus('Good move! Keep going.', 'good');
      busy = true;
      setTimeout(() => {
        board.play(pz.solution[ply]);
        ply++;
        busy = false;
        setStatus('Your move.');
      }, 600);
    } else {
      board.mark(move.to, 'bad');
      setStatus('Not quite. Try again.', 'bad');
      busy = true;
      setTimeout(() => { board.undo(); board.clearMarks(); busy = false; }, 700);
    }
  }

  card.querySelector('.hint-btn').onclick = () => {
    setStatus(pz.hint || 'Look for the most forcing move.');
    const exp = pz.solution[ply];
    if (exp) board.mark(exp.slice(0, 2), 'hint');
  };
  card.querySelector('.solution-btn').onclick = () => {
    if (busy) return;
    board.setInteractive(false);
    busy = true;
    const playNext = () => {
      if (ply >= pz.solution.length) { busy = false; solved('shown'); return; }
      board.play(pz.solution[ply]);
      ply++;
      setTimeout(playNext, 700);
    };
    playNext();
  };
  card.querySelector('.reset-btn').onclick = () => {
    if (busy) return;
    ply = 0;
    board.setPosition(pz.fen);
    board.setInteractive(true);
    explain.hidden = true;
    card.classList.remove('solved');
    setStatus(progress[i] ? 'You solved this one already. Try it again!' : 'Your move.');
  };

  setStatus(progress[i] ? 'You solved this one already. Try it again!' : 'Your move.');
  if (progress[i]) card.classList.add('solved');
  return card;
}

main().catch(err => {
  $('#concept').textContent = 'Something went wrong';
  $('#idea').textContent = err.message;
});
