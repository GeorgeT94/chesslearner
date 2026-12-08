"""Source for Week 1 content. Run: python3 week1.py > ../site/content/w1.json

Puzzles come from the Lichess puzzle database (CC0). Each has its Lichess id.
"""
import json

def ex(fen, intro, moves, start=None, orientation=None):
    d = {"fen": fen, "intro": intro, "moves": [{"uci": u, "note": n} for u, n in moves]}
    if start: d["start"] = start
    if orientation: d["orientation"] = orientation
    return d

def lp(pid, rating, fen, solution, hint, explanation):
    return {"fen": fen, "solution": solution.split(), "hint": hint, "explanation": explanation,
            "rating": rating, "source": {"name": "Lichess", "id": pid, "url": f"https://lichess.org/training/{pid}"}}

days = [
  {
    "concept": "Deflection",
    "level": "Club player",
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
      lp("3b3CL", 1677, "r3r1k1/1b1p1pp1/p2N3p/1p3q2/5P2/P1PQP3/2B4P/R4RK1 b - - 1 1", "f5g4 g1f2 g4f3 f2e1 e8e3 e1d2 e3d3",
         "White's queen on d3 is the only guard of the e3 pawn. Start with checks.",
         "Qg4+ and Qf3+ chase the king into the centre. Then Rxe3+ drags it further, and Rxd3+ picks up the queen, which was overloaded guarding e3."),
      lp("ToX2g", 1713, "8/2k4p/Q1p1p3/2qpNb1p/8/1P5r/P2N1PK1/4R3 b - - 1 1", "h3h2 g2h2 c5f2 h2h1 f2e1",
         "The white king is the only defender of f2.",
         "Rh2+! deflects the king from guarding f2. After Kxh2, Qxf2+ and Qxe1+ win the rook back with interest, and the knights are left loose."),
      lp("uY2RO", 2087, "4r3/5p2/5qk1/6p1/1pRp2Qp/1B1P3P/P4PP1/6K1 b - - 1 1", "e8e1 g1h2 f6f2 c4c6 f7f6 g4e4 e1e4",
         "Drive the king to h2, then hit the pawn that shields it.",
         "Re1+ Kh2 Qxf2 threatens Qg1 mate. White can only throw in checks, and after Qe4+ Rxe4 Black is a queen up."),
    ],
  },
  {
    "concept": "Discovered attack",
    "level": "Club player",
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
      lp("IW4el", 1627, "r4rk1/6pp/1qp1b3/pp1nP1b1/4N3/1P3B1P/2Q3P1/R4R1K w - - 0 1", "e4g5 e6f5 f3d5 c6d5 f1f5",
         "Your knight on e4 blocks the bishop on f3 from the knight on d5.",
         "Nxg5 grabs a piece and uncovers the bishop's attack on d5 and the queen's on h7. After Bf5, Bxd5+ and Rxf5 leave White two pieces up."),
      lp("bgh8B", 1842, "8/3b2k1/n2P2p1/2p5/ppP1n2q/5PN1/P4QB1/6K1 w - - 0 1", "g3f5 g6f5 f2h4",
         "Your queen on f2 and Black's queen on h4 are on the same diagonal. What is in the way?",
         "Nf5+ moves the knight with check and opens the diagonal. After gxf5, Qxh4 wins the queen."),
      lp("jr86N", 1960, "rr6/p1pq2p1/2Np1pk1/8/Q3P2p/3PP2P/6P1/1R5K w - - 1 1", "b1b8 a8b8 c6e5 d6e5 a4d7",
         "Your knight on c6 stands between your queen and Black's. First deal with the rook that guards b8.",
         "Rxb8 Rxb8 removes a defender, then Ne5+ moves the knight with check, uncovering Qa4 on the queen. Qxd7 wins it."),
    ],
  },
  {
    "concept": "Attraction",
    "level": "Club player",
    "idea": "Sacrifice to lure a piece, often the king, onto a fatal square.",
    "explanation": [
      "Attraction is the mirror image of deflection. Instead of pulling a defender away, you pull an enemy piece onto a specific square, usually with a sacrifice it cannot refuse.",
      "The king is the most common target. Once it is dragged to the square you chose, a fork, skewer or mating pattern appears that was not there before.",
      "Ask: which square would I like the king (or queen) to stand on? Then look for a check or capture that forces it there.",
    ],
    "example": ex(
      "1rb2rk1/p1Np1ppp/3Q4/2p3q1/1pPn4/1B6/P1P2PPP/R3R1K1 w - - 1 1",
      "White would love the black king on f8, where a rook check on e8 is mate.",
      [
        ("d6f8", "The queen sacrifices itself on f8 with check. Black must take."),
        ("g8f8", "The king has been attracted to f8."),
        ("e1e8", "Checkmate. The rook is protected by the knight on c7, and the king's own pawns block every escape."),
      ],
    ),
    "spot": [
      "Picture the enemy king or queen one square over: does a fork or mate appear?",
      "Checks and captures the opponent must accept are your tools.",
      "Count what you get back. A sacrifice that ends in a fork or mate is worth it.",
    ],
    "takeaway": "Decide where you want the enemy piece, then make it go there.",
    "puzzles": [
      lp("ULR42", 1786, "r1b3k1/ppR5/4p1p1/4B3/2B5/8/PPP2rP1/3K4 w - - 0 1", "c7c8 a8c8 c4e6 g8h7 e6c8",
         "If the rook on a8 were on c8, your bishop could take e6 with check and win it.",
         "Rxc8+! attracts the a8 rook to c8. Then Bxe6+ forks the king and that rook, and Bxc8 wins it."),
      lp("pZ0vQ", 1913, "4r3/q4kr1/p1p2p1Q/Pp3B2/2b2p2/3R1P2/6P1/5K1R w - - 1 1", "h6g7 f7g7 h1h7 g7f8 h7a7",
         "Bring the king onto the seventh rank, the same line as Black's queen.",
         "Qxg7+! Kxg7 attracts the king to the seventh rank. Rh7+ then skewers it against the queen on a7, and Rxa7 wins it."),
      lp("kxogG", 1947, "3r4/4b1k1/2p3r1/p6Q/PpN1P1qP/8/1PP3P1/5R1K w - - 1 1", "f1f7 g7f7 c4e5 f7g7 e5g4",
         "Your knight would love to check the king and hit the queen on g4 at the same time.",
         "Rf7+! Kxf7 pulls the king to f7. Ne5+ then forks the king and the queen on g4, and Nxg4 wins it."),
    ],
  },
  {
    "concept": "Interference",
    "level": "Strong club player",
    "idea": "Put a piece between two enemy pieces to cut the line that connects them.",
    "explanation": [
      "Long-range pieces protect each other along lines. Interference means dropping one of your pieces onto that line, so the defender is suddenly cut off.",
      "The piece you put in the way is often offered as a sacrifice, but taking it costs time or opens something else. Best of all is when the interfering move comes with check or a threat of its own.",
      "Look for a defended piece, trace the line back to its defender, and ask whether any of your pieces can land in between.",
    ],
    "example": ex(
      "r7/pp2nkp1/2pq1r2/3p1p2/3P1b2/2N2N1R/PPP2QP1/4R2K w - - 1 1",
      "Black's bishop on f4 looks safe: the queen on d6 guards it along the diagonal.",
      [
        ("f3e5", "Check from the knight, which also lands on e5, between the black queen and the bishop. The knight's move also opens the f-file for White's queen."),
        ("f7g8", "Black must answer the check."),
        ("f2f4", "With its defender cut off, the bishop falls. White is a piece up."),
      ],
    ),
    "spot": [
      "For each defended enemy piece, trace the line to its defender.",
      "Find a square on that line your piece can reach, ideally with check or a threat.",
      "Interference often hides in plain sight: the piece looks like it is just walking into danger.",
    ],
    "takeaway": "Cut the line between a defender and what it defends.",
    "puzzles": [
      lp("jAKMc", 1907, "r2q1r1k/pp4pp/3n4/3B1n1Q/3P4/P3B3/1P3PPP/2R1R1K1 b - - 1 1", "f5e3 f2e3 f8f5 h5d1 f5d5",
         "Your knight on f5 stands between White's queen and the bishop on d5. Move it with a capture, then put a different piece back on that line.",
         "Nxe3 fxe3 opens the f-file. Rf5! lands between the queen and the bishop it would defend, attacking the queen. It retreats and Rxd5 wins the bishop."),
      lp("2H1K8", 1999, "2q4r/1p2bkp1/r1n1pn2/pN1p2P1/P7/2Pb3P/1P3QB1/R1B2RK1 w - - 0 1", "g5f6 g7f6 b5d6 e7d6 f2f6 f7e8 f6h8",
         "After the capture on f6, only the bishop on e7 guards f6. Give it something else to do.",
         "gxf6 gxf6 opens the f-file. Nd6+! forces Bxd6, so the bishop no longer guards f6. Qxf6+ and Qxh8+ win the rook."),
      lp("dkjLd", 2006, "r4bk1/p4p1p/4pBp1/3qP1Q1/B7/1n1r4/5PPP/2R2R1K w - - 0 1", "a4c6 d5d4 c6a8 h7h6 g5h4 d4h4 f6h4",
         "Black's queen on d5 protects the rook on a8 along the long diagonal.",
         "Bc6! blocks the diagonal and attacks the queen. It moves away, Bxa8 wins the rook, and the queen trade on h4 leaves White a rook up."),
    ],
  },
  {
    "concept": "Clearance",
    "level": "Strong club player",
    "idea": "Get your own piece out of the way, with tempo, to open a line or a square.",
    "explanation": [
      "Sometimes the square or line you need is blocked by one of your own pieces. A clearance move moves it away, ideally with a capture, check or threat so the opponent has no time to react.",
      "Clearance sacrifices are common: you give up the blocking piece simply to vacate its square for something stronger.",
      "When you see a great idea that does not quite work because your own piece is in the way, look for a forcing way to move that piece first.",
    ],
    "example": ex(
      "1r2Rr1k/p1p3pp/bbQ2q2/5p2/3p4/6N1/PPP2PPP/4R1K1 w - - 1 1",
      "White's rooks are doubled on the e-file, but the rook on e8 is blocking its partner.",
      [
        ("e8b8", "The front rook captures on b8 to get out of the way, with a threat of its own."),
        ("f8b8", "Black recaptures. The rook on f8 has left the back rank."),
        ("e1e8", "The second rook arrives on e8 with check."),
        ("f6f8", "Black blocks with the queen."),
        ("e8f8", "Rxf8 is mate."),
      ],
    ),
    "spot": [
      "Notice when your own piece blocks a line or a key square.",
      "Move it with check, capture or a threat so the opponent cannot respond.",
      "Do not be afraid to sacrifice the blocking piece: what replaces it may be worth more.",
    ],
    "takeaway": "If your own piece is in the way, move it with force.",
    "puzzles": [
      lp("H3I97", 2087, "3k3r/Q1p3p1/3p4/4pq2/6n1/P2P2Br/1PP1R2P/5RK1 b - - 1 1", "h3g3 h2g3 h8h1 g1h1 f5f1 a7g1 f1e2",
         "Your rook on h3 is blocking the h-file for the rook on h8.",
         "Rxg3+! clears the h-file with check. After hxg3, Rh1+! Kxh1 draws the king into the corner, and Qxf1+ followed by Qxe2 leaves Black a rook up."),
      lp("RpZgF", 2122, "5rk1/1pr3b1/p3p2p/P2pP2R/1P1B1qP1/2P1Q2K/2R5/8 b - - 1 1", "f4e3 d4e3 f8f3 h3g2 f3e3",
         "Your queen is in front of your rook on the f-file. Trade it off with check.",
         "Qxe3+ Bxe3 clears the f-file with tempo. Rf3+ then forks the king and the bishop on e3, and Rxe3 leaves Black a piece up."),
      lp("AegHN", 2204, "4k1r1/1b1qn1Qp/4p3/3pP3/3P4/3p4/1P1B2PP/5RK1 w - - 1 1", "g7f7 e8d8 d2a5 d8c8 f7g8 e7g8 f1f8 d7e8 f8e8",
         "Check from f7, then bring the bishop in with check too.",
         "Qf7+ Kd8 Ba5+ Kc8 drives the king back. Qxg8+! clears the f-file for the rook: after Nxg8, Rf8+ Qe8 Rxe8+ wins the queen and leaves White a rook up."),
    ],
  },
  {
    "concept": "Intermezzo",
    "level": "Advanced",
    "idea": "Before making the expected move, insert a stronger one.",
    "explanation": [
      "An intermezzo (or in-between move, zwischenzug in German) is a move played before the obvious recapture or reply. Usually it is a check, a capture or a big threat that the opponent must answer first.",
      "Most players calculate in pairs: I take, you take back. Strong players stop at every step and ask whether there is something better to play first.",
      "An intermezzo often wins material outright, because the opponent's expected reply suddenly no longer works.",
    ],
    "example": ex(
      "6k1/3b3p/3Pp1p1/2B5/p3BP2/bR6/6PP/6K1 b - - 0 1",
      "Black's bishop on a3 is attacked twice, and Black's pawn attacks the rook on b3. Taking the rook straight away lets White take the bishop.",
      [
        ("a3c5", "First, Bxc5+ takes White's bishop with check."),
        ("g1f1", "White has to deal with the check."),
        ("a4b3", "Only now does Black take the rook. The in-between move won a whole bishop."),
      ],
    ),
    "spot": [
      "Before recapturing, look at every check and capture available to you.",
      "Check whether your opponent's threat can wait one move.",
      "When the opponent expects a recapture, the in-between move is the surprise.",
    ],
    "takeaway": "Before the obvious move, ask: is there a check, capture or threat to play first?",
    "puzzles": [
      lp("o5ZBm", 1888, "2k2b2/pp6/q4N2/1n1r4/2pB1Pp1/P1P5/1PQ3PP/2K4R b - - 0 1", "b5d4 c3d4 a6f6 c2c4 f6c6 c4c6 b7c6",
         "Take something first, then deal with the knight on f6.",
         "Nxd4! cxd4 and only then Qxf6. White's check on c4 is met by Qc6, and Black comes out a piece ahead."),
      lp("P0VLl", 2112, "r4rk1/pbn3b1/1p2p1N1/2p3P1/3pP3/6N1/PPPQ1q2/2KR3R w - - 0 1", "g6e7 g8f7 d2f2",
         "Black's queen on f2 is protected by the rook on f8. A check could change that.",
         "Ne7+! saves the knight with check. After Kf7 the king itself stands between the rook on f8 and the queen on f2, so Qxf2 wins the queen."),
      lp("bCaVu", 2139, "6k1/ppp2p1R/2n1qBp1/6Q1/3P4/2P4P/P1P2KP1/4r3 b - - 0 1", "e6e2 f2g3 g8h7 g5h4 e2h5",
         "White threatens mate, but you have checks. And the rook on h7 is loose.",
         "Qe2+ first gains time. After Kg3, Black can take the rook with Kxh7, because Qh4+ is now answered by Qh5, and Black is winning."),
    ],
  },
  {
    "concept": "Quiet moves",
    "level": "Advanced",
    "idea": "The strongest move is not always a check or a capture.",
    "explanation": [
      "Most tactics start with forcing moves. The hardest to find are the quiet ones: a move that checks nothing and captures nothing, yet leaves the opponent with no good reply.",
      "Quiet moves often set up two threats at once, cut off an escape, or put the opponent in a position where every move loses.",
      "When forcing moves do not quite work, look for a calm move that makes them work next turn.",
    ],
    "example": ex(
      "8/8/pK6/8/Pk6/8/8/8 w - - 1 1",
      "White wants to win the a6 pawn, but taking it straight away is not possible.",
      [
        ("a4a5", "A quiet pawn push. The pawn is protected by the king, and Black's king must now move away."),
        ("b4c4", "Black's king steps aside."),
        ("b6a6", "White picks up the a6 pawn."),
        ("c4c5", "Black tries to come back."),
        ("a6b7", "Too late: the a-pawn will run through to promote."),
      ],
    ),
    "spot": [
      "When checks and captures fail, look for moves that create two threats.",
      "Ask what your opponent wants to do next, and whether a calm move stops it.",
      "In endgames, a single tempo move often decides the game.",
    ],
    "takeaway": "When forcing moves fall short, look for the calm move that makes them work.",
    "puzzles": [
      lp("aXZAm", 2017, "4R3/pb4kp/3b3r/1N3p2/2pP2p1/1B4P1/PPP2P2/4RK2 b - - 1 1", "b7f3 e1e7 d6e7",
         "Your attack on the h-file needs one more piece. No check is needed yet.",
         "Bf3! threatens Rh1 mate. White's only try is R1e7+, and after Bxe7 Black is a rook up with the attack still on."),
      lp("ZGYLi", 2204, "3qr2k/5p2/3p1p2/r7/pp3P1P/4B3/PPP1Q3/2K3R1 w - - 1 1", "f4f5 a5f5 e2g4 e8g8 g4f5 g8g1 e3g1",
         "Lure the rook to f5, then hit it and the back rank at the same time.",
         "f5! invites Rxf5. Then the quiet Qg4 threatens both Qg8 mate and the rook on f5. After Rg8, Qxf5 and the trade on g1 leave White a piece up."),
      lp("svRLZ", 1965, "8/pp3p2/4pk2/2p3PK/8/2P4P/PP6/8 b - - 0 1", "f6f5 h3h4 e6e5 h5h6 e5e4 h4h5 e4e3 g5g6 f7g6 h5g6 e3e2",
         "Box the white king in on the edge, then race your pawn.",
         "Kf5! keeps the white king trapped on the h-file. Black's e-pawn then runs down the board, and White's own breakthrough comes one move too late."),
    ],
  },
]

print(json.dumps({"week": 1, "title": "Tactics for club players", "days": days}, indent=2))
