"""Source for Week 1 content. Run: python3 week1.py > ../site/content/w1.json"""
import json

def ex(fen, intro, moves, start=None, orientation=None):
    d = {"fen": fen, "intro": intro, "moves": [{"uci": u, "note": n} for u, n in moves]}
    if start: d["start"] = start
    if orientation: d["orientation"] = orientation
    return d

def pz(fen, solution, hint, explanation):
    return {"fen": fen, "solution": solution, "hint": hint, "explanation": explanation}

days = [
  {
    "concept": "Checkmate in one",
    "level": "Beginner",
    "idea": "Look at every check. One of them might end the game.",
    "explanation": [
      "Checkmate happens when the king is attacked and has no way out. The defender has exactly three ways to escape a check: move the king, block the attack, or capture the attacking piece. If none of these work, it is checkmate.",
      "The best habit a beginner can build is to look at every check you can give, every move. Checks are forcing: your opponent must answer them, so they are easy to calculate.",
      "For each check, ask the three questions. Can the king run? Can something block? Can the checking piece be taken? If the answer to all three is no, you have found mate.",
    ],
    "example": ex(
      "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
      "The most famous beginner trap: an early attack on the weak f7 square, which only the king defends.",
      [
        ("e2e4", "White opens lines for the queen and bishop."),
        ("e7e5", "Black replies in the centre."),
        ("f1c4", "The bishop aims straight at f7."),
        ("b8c6", "A natural developing move."),
        ("d1h5", "Now the queen also attacks f7. Two attackers, one defender (the king)."),
        ("g8f6", "A mistake. Black attacks the queen but ignores the threat."),
        ("h5f7", "Checkmate. The king cannot take the queen because the bishop protects it, nothing can block, and every escape square is covered."),
      ],
    ),
    "spot": [
      "List every check you can give, including ones that look like they lose material.",
      "Look for kings boxed in by their own pawns or pieces.",
      "A piece that is protected can safely give check right next to the king.",
    ],
    "takeaway": "Checks first: before any other move, look at every check on the board.",
    "puzzles": [
      pz("6k1/8/6K1/8/8/8/8/R7 w - - 0 1", ["a1a8"],
         "The black king can only move along its back rank, and your king covers the seventh rank.",
         "Ra8 is mate. The rook controls the whole eighth rank and your king covers f7, g7 and h7."),
      pz("rnbqkbnr/pppp1ppp/8/4p3/6P1/5P2/PPPPP2P/RNBQKBNR b KQkq - 0 2", ["d8h4"],
         "White has weakened the diagonal leading to their king.",
         "Qh4 is mate: the fastest checkmate possible. White's f- and g-pawn moves opened the e1 to h4 diagonal, and nothing can block or capture the queen."),
      pz("r2q1rk1/ppp2ppp/2n5/8/6Q1/8/PB3PPP/R4RK1 w - - 0 1", ["g4g7"],
         "Your bishop on b2 is pointing at something.",
         "Qxg7 is mate. The queen is protected by the bishop on the long diagonal, so the king cannot take it, and the rook on f8 blocks the only escape square."),
    ],
  },
  {
    "concept": "Hanging pieces",
    "level": "Beginner",
    "idea": "Before every move, ask: what is undefended?",
    "explanation": [
      "A hanging piece is one that can be captured for free because nothing defends it. Most games between beginners are decided not by brilliant combinations but by pieces left hanging.",
      "The check is simple: count the attackers and defenders of a piece. If a piece is attacked more times than it is defended, or attacked by something less valuable, it is in danger.",
      "Do this for both sides. Look for your opponent's loose pieces to win, and look for your own so you do not lose them. Pieces far from the action, on the edge of the board or the back rank, are the ones most often forgotten.",
    ],
    "example": ex(
      "r1bqkb1r/pppp1ppp/2n5/1B2p3/4P1n1/5Q2/PPPP1PPP/RNB1K1NR w KQkq - 4 5",
      "Black's knight jumped to g4 to attack, but it has no defenders.",
      [
        ("f3g4", "White simply takes the knight. Nothing can recapture: the bishop on c8 is blocked by its own pawn on d7."),
        ("d7d6", "Black opens the bishop's diagonal to attack the queen. Always check your piece is safe after capturing."),
        ("g4g3", "The queen steps away. White is a whole piece ahead."),
      ],
    ),
    "spot": [
      "For each enemy piece, ask: is it defended? Pieces on the rim are often loose.",
      "Count attackers against defenders, not just whether a defender exists.",
      "When a piece looks free, check what your opponent can do after you take it.",
    ],
    "takeaway": "Free pieces win games. Scan the board for anything undefended, yours and theirs, every move.",
    "puzzles": [
      pz("r5k1/5ppp/8/3b4/8/7P/5PP1/1N1R2K1 w - - 0 1", ["d1d5"],
         "Look along the d-file.",
         "Rxd5 wins the bishop for free. Nothing defends it."),
      pz("rn1q1rk1/pp3p1p/6p1/6N1/Q7/7P/PP3PP1/5RK1 b - - 0 1", ["d8g5"],
         "White's knight has wandered forward. What protects it?",
         "Qxg5 wins the knight. It had no defenders and was a long way from home."),
      pz("r1b2rk1/2q2ppp/p7/4p3/3n4/2N2B2/PP1Q1PPP/R4RK1 w - - 0 1", ["f3a8"],
         "One black piece looks protected but isn't, and one looks free but isn't. Don't take the knight on d4.",
         "Bxa8 wins a whole rook: the bishop on c8 blocks the other rook from defending it. Taking on d4 with the queen would lose it to exd4."),
    ],
  },
  {
    "concept": "The fork",
    "level": "Improving",
    "idea": "One move, two threats. Your opponent can only answer one.",
    "explanation": [
      "A fork is a move that attacks two (or more) enemy pieces at once. Your opponent can usually save only one of them, so you win the other.",
      "Any piece can fork, but knights are the specialists because they jump and attack in an unusual pattern that is easy to miss. Pawn forks are also powerful, because a pawn attacking two pieces costs you almost nothing.",
      "The strongest forks include a check. The king must deal with the check, so the second piece falls next move.",
    ],
    "example": ex(
      "r3k2r/pp3ppp/2n5/1N6/8/8/PPP2PPP/R3K2R w KQkq - 0 1",
      "White's knight is eyeing the c7 square.",
      [
        ("b5c7", "Check, and the knight also attacks the rook on a8. This is a fork."),
        ("e8d7", "Black must get out of check first."),
        ("c7a8", "White takes the rook."),
        ("h8a8", "The knight is trapped and taken, but White has won a rook for a knight: a gain known as winning the exchange."),
      ],
    ),
    "spot": [
      "Look for two enemy pieces, especially the king and queen, a knight's jump apart from one square.",
      "Unprotected pieces and the king are the best targets.",
      "Check whether the forking square is safe. If it isn't, can you make it safe?",
    ],
    "takeaway": "Find the square that attacks two things at once, especially with check.",
    "puzzles": [
      pz("5rk1/pp1q1p1p/6p1/3N4/8/8/PP3PPP/4R1K1 w - - 0 1", ["d5f6", "g8g7", "f6d7"],
         "A knight check would also hit the queen.",
         "Nf6+ forks the king and queen. After the king moves, Nxd7 wins the queen."),
      pz("r1b2rk1/pp3ppp/2n5/3pp3/8/2PB1N2/PP3PPP/R4RK1 b - - 0 1", ["e5e4"],
         "Your pawn can attack two pieces at once.",
         "e4 forks the bishop and knight. The pawn is protected by d5, so White will lose a piece."),
      pz("r5k1/p2bq1pp/1p6/8/8/8/PP3PPP/2RQ2K1 w - - 0 1", ["d1d5", "g8h8", "d5a8"],
         "Find a queen check that also lands on the same diagonal as an undefended rook.",
         "Qd5+ checks the king and attacks the loose rook on a8. After the king moves, Qxa8+ wins the rook."),
    ],
  },
  {
    "concept": "The pin",
    "level": "Improving",
    "idea": "A pinned piece cannot move without exposing something more valuable behind it.",
    "explanation": [
      "A pin happens when a bishop, rook or queen attacks a piece that has a more valuable piece behind it on the same line. If the front piece moves, the one behind is captured.",
      "When the piece behind is the king, the pin is absolute: the front piece is not allowed to move at all. When it is the queen or a rook, the pin is relative: moving is legal, but costly.",
      "A pin alone often wins nothing. The trick is to attack the pinned piece again, ideally with a pawn. It cannot run away, so it falls.",
    ],
    "example": ex(
      "r1bqk2r/ppp2ppp/2n2n2/1B6/3P4/8/PPP1PPPP/RNBQK1NR w KQkq - 0 1",
      "The bishop on b5 pins the knight on c6 to the black king.",
      [
        ("d4d5", "The pawn attacks the pinned knight. It is not allowed to move, because that would expose the king."),
        ("c8d7", "Black adds a defender, but this only limits the damage."),
        ("d5c6", "White captures the knight."),
        ("d7c6", "Black recaptures."),
        ("b5c6", "Check, and White takes again."),
        ("b7c6", "When the dust settles, White has won a knight for a pawn."),
      ],
    ),
    "spot": [
      "Look for an enemy piece standing in front of its king or queen on a line.",
      "Once a piece is pinned, attack it again, with a pawn if possible.",
      "Pieces on the same file, rank or diagonal as the enemy king are always worth a look.",
    ],
    "takeaway": "Pin it, then attack it. A piece that cannot move is a piece you can win.",
    "puzzles": [
      pz("r5k1/pp4pp/8/3q4/8/1P6/P4PPP/2R2BK1 w - - 0 1", ["f1c4"],
         "The black queen and king are on the same diagonal.",
         "Bc4 pins the queen to the king. It can take the bishop, but the pawn on b3 recaptures, and White has won the queen for a bishop."),
      pz("r1b1k2r/ppp2ppp/3p4/4n3/8/2N5/PPP2PPP/R1B1R1K1 w kq - 0 1", ["f2f4"],
         "The knight on e5 is pinned by your rook. Attack it.",
         "f4 attacks the pinned knight. It cannot move without exposing the king, so White wins it for a pawn."),
      pz("r7/pppb1kpp/3q4/8/8/8/PPPPQPPP/R1B1K3 b Q - 0 1", ["a8e8"],
         "White's queen and king share an open file.",
         "Re8 pins the queen to the king. The rook is protected by the king, so White can only give up the queen for the rook."),
    ],
  },
  {
    "concept": "The skewer",
    "level": "Intermediate",
    "idea": "A pin in reverse: the valuable piece is in front, and when it moves, you take what is behind.",
    "explanation": [
      "A skewer attacks a valuable piece that has a less valuable piece behind it on the same line. The valuable piece must move, and you capture the one behind.",
      "Skewers are most deadly when the front piece is the king. A check forces it to move, and whatever was hiding behind it is lost.",
      "Like pins, skewers use the long-range pieces: bishops, rooks and queens. In endgames, with an open board, they appear all the time.",
    ],
    "example": ex(
      "8/8/3k3r/8/8/6P1/5PK1/R7 w - - 0 1",
      "The black king and rook are both on the sixth rank.",
      [
        ("a1a6", "Check along the sixth rank. The king is in front, the rook behind."),
        ("d6e5", "The king has to step off the line."),
        ("a6h6", "White takes the rook. That is a skewer."),
      ],
    ),
    "spot": [
      "Look for the enemy king or queen on the same line as another undefended piece.",
      "Kings in the open, especially in endgames, are prime skewer targets.",
      "Check which squares let your rook, bishop or queen hit both pieces in one line.",
    ],
    "takeaway": "Line up the king and the piece behind it, then check.",
    "puzzles": [
      pz("r7/7p/6p1/3k4/8/8/5PPP/3B2K1 w - - 0 1", ["d1f3", "d5c5", "f3a8"],
         "The king and the rook are on the same diagonal.",
         "Bf3+ checks along the long diagonal. Once the king steps aside, Bxa8 wins the rook."),
      pz("r2q2k1/5ppp/1p6/8/1P5P/2P3P1/2K4Q/5R2 b - - 0 1", ["a8a2", "c2b3", "a2h2"],
         "White's king and queen are on the same rank.",
         "Ra2+ skewers the king and queen along the second rank. The king moves and Rxh2 wins the queen."),
      pz("8/pp1r1p2/5k2/8/8/6PQ/5PK1/q7 w - - 0 1", ["h3h8", "f6e6", "h8a1"],
         "Look at the longest diagonal on the board.",
         "Qh8+ checks the king along the long diagonal, with the black queen on a1 behind it. After the king moves, Qxa1 wins the queen."),
    ],
  },
  {
    "concept": "Discovered attack",
    "level": "Intermediate",
    "idea": "Move one piece out of the way to unleash another.",
    "explanation": [
      "A discovered attack happens when you move a piece that was blocking one of your own long-range pieces. Suddenly two of your pieces are attacking: the one that moved, and the one behind it.",
      "If the hidden piece gives check, it is a discovered check, one of the most powerful tactics in chess. The opponent must deal with the check, so the piece that moved can capture or attack almost anything.",
      "To set one up, look for your bishop, rook or queen lined up with an enemy king or queen, with one of your own pieces in between.",
    ],
    "example": ex(
      "r1bqkb1r/ppp2ppp/8/4N3/8/8/PPP2PPP/4R1K1 w kq - 0 1",
      "The rook on e1 is aimed at the black king, but White's own knight is in the way.",
      [
        ("e5c6", "The knight moves, uncovering check from the rook, and attacks the queen."),
        ("c8e6", "Black must block the check and has no time to save the queen."),
        ("c6d8", "White takes the queen."),
        ("a8d8", "Black wins the knight back, but has lost the queen for it."),
      ],
    ),
    "spot": [
      "Look for one of your pieces standing between your long-range piece and an enemy target.",
      "Ask: where can the front piece go to make a second threat?",
      "A discovered check gives you a free move: use it to capture the biggest thing you can.",
    ],
    "takeaway": "When your piece blocks your own attack, move it with a threat of its own.",
    "puzzles": [
      pz("r1bq2k1/pp3ppp/4pn2/8/8/2NB4/PP3PPP/3R1RK1 w - - 0 1", ["d3h7", "g8h7", "d1d8"],
         "Your bishop is blocking your rook's view of the black queen.",
         "Bxh7+ moves the bishop with check, uncovering the rook's attack on the queen. After Kxh7, Rxd8 wins the queen."),
      pz("4r1k1/ppp2pp1/7p/8/4n3/8/PPP1Q1PP/3R3K b - - 0 1", ["e4g3", "h2g3", "e8e2"],
         "Your knight is blocking your rook's attack on the white queen. Move it with check.",
         "Ng3+ forces White to deal with the check, and the rook on e8 now attacks the queen. After hxg3, Rxe2 wins it."),
      pz("3q1r1k/p4p1p/1pP3p1/1P6/3N4/8/PB3PPP/2R3K1 w - - 0 1", ["d4e6", "h8g8", "e6d8"],
         "Your knight blocks the bishop on b2. Where can it go to make a big threat with discovered check?",
         "Ne6+ uncovers check from the bishop, and the knight lands on a square attacking both the queen and the rook. After the king steps to g8, Nxd8 wins the queen."),
    ],
  },
  {
    "concept": "Deflection",
    "level": "Advanced",
    "idea": "Force a defender away from the job it is doing.",
    "explanation": [
      "Many pieces have important jobs: guarding the back rank, protecting another piece, covering a mating square. Deflection forces such a defender to leave its post, usually by offering it something it must take or by attacking it.",
      "The key question is: what is holding my opponent's position together? Find the piece that does the defending, then find a way to drag it away.",
      "Often the defender has two jobs at once. This is called overloading. Give it a reason to do one job, and the other one is left undone.",
    ],
    "example": ex(
      "6k1/pp3ppp/1nq5/2b5/8/8/PPQ2PPP/4R1K1 w - - 0 1",
      "Black's queen has two jobs: protecting the bishop on c5 and guarding the e8 square on the back rank.",
      [
        ("c2c5", "White takes the bishop. If Black recaptures, the queen leaves its post."),
        ("c6c5", "Black takes back, but the queen no longer guards e8."),
        ("e1e8", "Checkmate on the back rank."),
      ],
    ),
    "spot": [
      "Find the defenders that are holding everything together.",
      "Ask whether a defender has two jobs at once. If so, it is overloaded.",
      "Captures and checks that a defender must answer are the best ways to deflect it.",
    ],
    "takeaway": "Identify the key defender and give it something else to do.",
    "puzzles": [
      pz("2r3k1/ppq2ppp/8/Q7/8/7P/PP3PP1/4R1K1 w - - 0 1", ["a5c7"],
         "Black's rook on c8 is the only piece guarding the back rank.",
         "Qxc7 wins the queen. If Black recaptures with Rxc7, the rook is deflected from the back rank and Re8 is checkmate."),
      pz("3qr1k1/pp3ppp/1b1p4/8/3N4/7Q/PP3PPP/3R2K1 b - - 0 1", ["b6d4"],
         "White's rook on d1 has two jobs: guarding the knight and the back rank.",
         "Bxd4 wins the knight. If Rxd4, the rook leaves the back rank and Re1 is checkmate."),
      pz("3q1rk1/pp3ppp/5n2/8/6PQ/3B4/PPP2P1P/4R1K1 w - - 0 1", ["g4g5"],
         "The knight on f6 is the only thing stopping mate on h7.",
         "g5 attacks the knight. If it moves, Qxh7 is mate, so Black loses a piece."),
    ],
  },
]

print(json.dumps({"week": 1, "title": "Basic tactics", "days": days}, indent=2))
