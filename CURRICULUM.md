# Chess Learner curriculum

One new concept each day: a short lesson, then three puzzles on that concept.
The site is aimed at club players and up. Each week runs Monday to Sunday and
gets harder every day. Each week also starts higher than the one before. After
the last week the site loops back to Week 1.

## Difficulty

Puzzle ratings use the Lichess puzzle rating scale. Within a day, puzzles go
roughly from easiest to hardest.

| Day       | Level              | Week 1 puzzle band |
|-----------|--------------------|--------------------|
| Monday    | Club player        | 1650 to 2100       |
| Tuesday   | Club player        | 1650 to 2000       |
| Wednesday | Club player        | 1750 to 1950       |
| Thursday  | Strong club player | 1900 to 2050       |
| Friday    | Strong club player | 2050 to 2250       |
| Saturday  | Advanced           | 1900 to 2150       |
| Sunday    | Advanced           | 1950 to 2250       |

Later weeks add about 100 to each band.

## Weekly themes

The Lichess theme is the tag used to find matching puzzles in the Lichess puzzle
database (CC0 licensed, free to reuse).

### Week 1: Tactics for club players (built)

| Day | Concept            | Lichess theme      | Key idea |
|-----|--------------------|--------------------|----------|
| Mon | Deflection         | `deflection`       | Force a defender away from the job it is doing. |
| Tue | Discovered attack  | `discoveredAttack` | Move one piece to unleash another. |
| Wed | Attraction         | `attraction`       | Sacrifice to lure a piece onto a fatal square. |
| Thu | Interference       | `interference`     | Cut the line between a defender and what it defends. |
| Fri | Clearance          | `clearance`        | Move your own piece out of the way, with tempo. |
| Sat | Intermezzo         | `intermezzo`       | Before the expected move, insert a stronger one. |
| Sun | Quiet moves        | `quietMove`        | When forcing moves fall short, find the calm move. |

### Week 2: Attacking the king

| Day | Concept                         | Lichess theme                  | Key idea |
|-----|---------------------------------|--------------------------------|----------|
| Mon | Back rank and corridor mates    | `backRankMate`                 | Kings boxed in by their own pieces. |
| Tue | Smothered mate                  | `smotheredMate`                | Queen sacrifice, knight mate. |
| Wed | Arabian, Anastasia and hook mates | `arabianMate`, `anastasiaMate`, `hookMate` | Learn the shapes; the moves follow. |
| Thu | Greek gift sacrifice            | `kingsideAttack`, `sacrifice`  | Bxh7+, Ng5+, Qh5. |
| Fri | Double check                    | `doubleCheck`                  | The king must move, and nothing else helps. |
| Sat | Exposed king hunts              | `exposedKing`                  | Drag the king into the open. |
| Sun | Long mating combinations        | `mateIn4`, `mateIn5`           | Calculate forcing lines to the end. |

### Week 3: Endgame technique

| Day | Concept                 | Lichess theme         | Key idea |
|-----|-------------------------|-----------------------|----------|
| Mon | Opposition and key squares | `pawnEndgame`      | The king that does not have to move often wins. |
| Tue | Pawn breakthroughs      | `advancedPawn`        | Sacrifice pawns to create a passer. |
| Wed | Triangulation and zugzwang | `zugzwang`         | Lose a move on purpose. |
| Thu | Rook endgames           | `rookEndgame`         | Lucena, Philidor, rook behind the passed pawn. |
| Fri | Queen endgames          | `queenEndgame`        | Checks, shelter and perpetual. |
| Sat | Underpromotion          | `underPromotion`      | Sometimes a knight or rook is better. |
| Sun | Defensive resources     | `defensiveMove`, `equality` | Find the only move that holds. |

### Week 4: Calculation and defence

| Day | Concept               | Lichess theme      | Key idea |
|-----|-----------------------|--------------------|----------|
| Mon | X-ray attacks         | `xRayAttack`       | A piece's power reaches through another. |
| Tue | Trapped pieces        | `trappedPiece`     | Win a piece with no safe squares. |
| Wed | Desperado             | `capturingDefender`| A doomed piece sells itself for the most it can. |
| Thu | Overloading           | `deflection`       | One defender, two jobs. |
| Fri | Counter-attack        | `defensiveMove`    | Answer a threat with a bigger one. |
| Sat | Stalemate tricks      | `equality`         | Save lost positions with stalemate. |
| Sun | Very long combinations | `veryLong`        | Five or more accurate moves in a row. |

## Lesson format

Every day fits on one phone screen:

1. **Title, level and one-line idea.**
2. **Worked example** on the board, played through one move at a time with a
   short note on each move.
3. **Read the lesson** (collapsed by default): a short explanation, three signs
   that help you spot the idea, and one sentence to remember.
4. **Three puzzles**, each with its Lichess rating, a hint, the solution and a
   short explanation.

## Sources

Lesson text is written for this site. Puzzles come from the Lichess puzzle
database (CC0), each linked to its Lichess page. Every puzzle is checked with
Stockfish by `tools/verify.mjs` before it goes on the site.
