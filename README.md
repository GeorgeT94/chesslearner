# Chess Learner

A daily chess lesson site. Every day has one concept: a short lesson with a
worked example, then three puzzles on that concept. Concepts run from beginner
for club players on Monday to advanced on Sunday. Each day fits on one phone screen. See [CURRICULUM.md](CURRICULUM.md) for the plan.

## Layout

- `site/` is the whole website: plain HTML, CSS and JavaScript, no build step.
  - `site/content/index.json` lists the weeks in rotation.
  - `site/content/w1.json` is Week 1: seven lessons with three Lichess puzzles each.
  - `site/vendor/chess.js` handles move rules (BSD-2 licence, see its LICENSE file).
- `tools/` holds the content sources and the puzzle checker.
  - `tools/week1.py` is the source for Week 1 (lesson text plus Lichess puzzles). Run `python3 week1.py > ../site/content/w1.json`.
  - `tools/data/sel.json` lists the Lichess puzzles picked for Week 1; `tools/show.mjs` prints them as boards.
  - `tools/verify.mjs` runs every puzzle through Stockfish and fails if a move is
    illegal, the expected move is not the engine's best, or a second move is
    nearly as good.

## Running locally

    cd site && python3 -m http.server 8000

Then open http://localhost:8000. Add `?date=2026-12-09` to view an earlier day, and `&p=2` to open puzzle 2.

## Checking puzzles

    cd tools && npm install && node verify.mjs ../site/content/w1.json 16

## Schedule

Monday 7 December 2026 is Week 1, Monday. Each later week moves to the next week
listed in `content/index.json`, and the list loops when it runs out.

## Deploying

Pushing to `main` deploys `site/` to GitHub Pages with the workflow in
`.github/workflows/pages.yml`.
