#!/usr/bin/env python3
"""
Generate the chess-early-years card set.

Usage:
    /usr/bin/python3.10 scripts/generate.py

This script:
  1. Defines every lesson card as a Python dictionary.
  2. Verifies every FEN and every move line with python-chess.
  3. Writes each card to cards/card-XX-slug.md with a board diagram SVG.
  4. Writes a machine-readable index to data/cards.json.
"""

import os
import json
import yaml
import chess
import chess.svg

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS_DIR = os.path.join(BASE_DIR, "cards")
IMAGES_DIR = os.path.join(CARDS_DIR, "images")
DATA_DIR = os.path.join(BASE_DIR, "data")

os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)


def slugify(title: str) -> str:
    """Turn a title into a URL-safe filename slug."""
    return title.lower().replace(" ", "-").replace("'", "").replace(",", "")[:60]


# ═══════════════════════════════════════════════════════════════════════
# Card data
# ═══════════════════════════════════════════════════════════════════════
CARDS = [
    {
        "card": "01",
        "title": "Meet the Chessboard",
        "description": "Learn the names of the squares and how to set the board with the light corner on the right.",
        "teacher_tip": "Have the child point to each square and say its name out loud before any piece moves.",
        "setup_fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
        "story": """Before any piece moves, we must learn the board's secret names.

* Files are the tall columns. They have letter names: **a, b, c, d, e, f, g, h**.
* Ranks are the flat rows. They have number names: **1, 2, 3, 4, 5, 6, 7, 8**.
* Every square is named by its file letter plus its rank number, like **e4** or **h1**.
* The rule to remember: **light on right**. Each player should have a light-colored square in the corner on their right side.

When you sit down to play, first make sure the board is turned the right way!""",
        "problems": [
            {
                "name": "Point to d4",
                "question": "Put your finger on the square where the d-file meets the 4th rank. What is its name?",
                "answer_text": "It is called **d4**. Say it out loud!",
            },
            {
                "name": "The right corner",
                "question": "You are playing White. Which corner square on your side should be a light color?",
                "answer_text": "**h1**. White's right-hand corner is always a light square.",
            },
            {
                "name": "Count the squares",
                "question": "How many little squares are on the whole chessboard?",
                "answer_text": "**64**. Eight files times eight ranks equals 64 squares.",
            },
        ],
    },
    {
        "card": "02",
        "title": "Poppy the Pawn — First Moves",
        "description": "Meet the pawn, the little foot soldier who marches straight forward and takes a special two-step on her first move.",
        "teacher_tip": "Let the child physically slide the pawn and call out the square name every time it lands.",
        "setup_fen": "8/8/8/8/8/8/4P3/8 w - - 0 1",
        "story": """This is **Poppy the Pawn**. She is the smallest piece, but every great army needs many Poppies.

Poppy has two rules for moving:

1. **First move:** from her starting square, she may move **one or two squares forward**.
2. **After that:** she moves **only one square forward**.

Poppy never moves sideways. She never moves backward. She is a slow but steady traveler.""",
        "problems": [
            {
                "name": "The big first step",
                "question": "Poppy is on e2. Show how far she can go on her very first move.",
                "moves": "1. e4",
                "answer_text": "Poppy moves from e2 all the way to **e4**. That is her two-square bonus!",
            },
            {
                "name": "One step at a time",
                "setup_fen": "8/8/8/8/8/4P3/8/8 w - - 0 1",
                "question": "Now Poppy is on e3. How far can she move this time?",
                "moves": "1. e4",
                "answer_text": "Only one square forward to **e4**. The two-step bonus is only on the first move.",
            },
            {
                "name": "Never backward",
                "setup_fen": "8/8/8/8/8/4P3/8/8 w - - 0 1",
                "question": "Can Poppy move from e3 back to e2?",
                "answer_text": "**No way!** Pawns only march forward. Backward is not allowed.",
            },
        ],
    },
    {
        "card": "03",
        "title": "Poppy's Diagonal Capture",
        "description": "Pawns capture one square diagonally forward — never straight ahead.",
        "teacher_tip": "Set the position on the board and ask: 'Can Poppy eat the piece in front of her?' The answer is always no.",
        "setup_fen": "8/8/8/3ppp2/4P3/8/8/8 w - - 0 1",
        "story": """Poppy marches straight, but she **captures like a brave little corner-cutter**.

Look at the board. White Poppy is on e4. Three black pawns sit in front of her on d5, e5, and f5.

* Poppy **cannot** capture the pawn straight ahead on e5.
* Poppy **can** capture the pawn on **d5** by moving one diagonal forward-left.
* Poppy **can** capture the pawn on **f5** by moving one diagonal forward-right.

This is the pawn's special trick: straight march, diagonal bite.""",
        "problems": [
            {
                "name": "Capture to the left",
                "question": "Which move lets Poppy capture the black pawn on d5?",
                "moves": "1. exd5",
                "answer_text": "**exd5**. Poppy slides diagonally to d5 and the black pawn is removed.",
            },
            {
                "name": "Capture to the right",
                "question": "Now try capturing the black pawn on f5.",
                "moves": "1. exf5",
                "answer_text": "**exf5**. Poppy slides diagonally to f5 and takes the pawn.",
            },
            {
                "name": "Not straight ahead",
                "question": "Can Poppy move straight forward to e5?",
                "answer_text": "**No.** The black pawn on e5 is in the way, and pawns never capture straight ahead.",
            },
        ],
    },
    {
        "card": "04",
        "title": "Rex the Rook — Straight Lines",
        "description": "Rooks move any number of squares up, down, left, or right, but they cannot jump over other pieces.",
        "teacher_tip": "Use a ruler on the board to show that the rook travels in a perfect straight line.",
        "setup_fen": "8/3p4/8/8/3R3p/8/8/8 w - - 0 1",
        "story": """This is **Rex the Rook**, the castle tower. Rex is a powerful runner.

* Rex moves any number of squares along a **file** (up and down) or a **rank** (left and right).
* Rex **cannot** move diagonally.
* Rex **cannot** jump over any piece, friend or enemy.

In this position, Rex on d4 can zoom up the d-file to capture the pawn on d7, or race right along the 4th rank to capture the pawn on h4.""",
        "problems": [
            {
                "name": "Zoom up the file",
                "question": "How does Rex capture the black pawn on d7?",
                "moves": "1. Rxd7",
                "answer_text": "**Rxd7**. Rex slides straight up the d-file and gobbles the pawn.",
            },
            {
                "name": "Zoom across the rank",
                "question": "How does Rex capture the black pawn on h4?",
                "moves": "1. Rxh4",
                "answer_text": "**Rxh4**. Rex slides straight right along the 4th rank.",
            },
            {
                "name": "Open road",
                "setup_fen": "8/8/8/8/8/8/8/3R4 w - - 0 1",
                "question": "If the board is empty except for Rex on d1, how many squares can he reach in one move?",
                "answer_text": "**14 squares.** Rex controls the entire d-file and the entire first rank.",
            },
        ],
    },
    {
        "card": "05",
        "title": "Bella the Bishop — Diagonal Lines",
        "description": "Bishops glide diagonally as far as they like and always stay on the same color they start on.",
        "teacher_tip": "Point out that the bishop started on a light square and every square she lands on is also light.",
        "setup_fen": "8/8/2p3p1/8/4B3/8/8/8 w - - 0 1",
        "story": """This is **Bella the Bishop**. She is fast and graceful.

* Bella moves any number of squares along a **diagonal**.
* She **cannot** jump over pieces.
* She **always stays on the same color square**. A light-squared bishop will always be on light squares.

Bella on e4 can slide to c6 and capture one pawn, or to g6 and capture the other.""",
        "problems": [
            {
                "name": "Slide to the left",
                "question": "How does Bella capture the black pawn on c6?",
                "moves": "1. Bxc6",
                "answer_text": "**Bxc6**. Bella glides along the diagonal from e4 to c6.",
            },
            {
                "name": "Slide to the right",
                "question": "How does Bella capture the black pawn on g6?",
                "moves": "1. Bxg6",
                "answer_text": "**Bxg6**. Bella glides along the other diagonal.",
            },
            {
                "name": "Same-color rule",
                "question": "Bella starts on e4, a light square. What color square is c6?",
                "answer_text": "**Dark.** Every diagonal step flips the square color, but because e4 to c6 is two steps, Bella lands on a dark square.",
            },
        ],
    },
    {
        "card": "06",
        "title": "Quinn the Queen — The Strongest Mover",
        "description": "The queen combines the powers of a rook and a bishop, making her the most powerful piece on the board.",
        "teacher_tip": "Let the child try every possible queen capture in the position; counting them builds confidence.",
        "setup_fen": "8/3p2p1/1p6/8/3Q3p/8/8/8 w - - 0 1",
        "story": """This is **Quinn the Queen**. She is the strongest piece in the whole kingdom.

* Quinn moves like a **rook** (straight lines) **and** like a **bishop** (diagonals).
* She can go up, down, left, right, or diagonally, any number of squares.
* She is worth 9 points — more than any other piece.

Look at Quinn on d4. She can capture in four different directions!""",
        "problems": [
            {
                "name": "Capture straight up",
                "question": "How does Quinn capture the pawn on d7?",
                "moves": "1. Qxd7",
                "answer_text": "**Qxd7**. Quinn slides straight up the d-file, just like Rex the Rook.",
            },
            {
                "name": "Capture straight across",
                "question": "How does Quinn capture the pawn on h4?",
                "moves": "1. Qxh4",
                "answer_text": "**Qxh4**. Quinn slides straight right along the 4th rank, just like Rex the Rook.",
            },
            {
                "name": "Capture diagonally left",
                "question": "How does Quinn capture the pawn on b6?",
                "moves": "1. Qxb6",
                "answer_text": "**Qxb6**. Quinn slides diagonally up and to the left, just like Bella the Bishop.",
            },
            {
                "name": "Capture diagonally right",
                "question": "How does Quinn capture the pawn on g7?",
                "moves": "1. Qxg7",
                "answer_text": "**Qxg7**. Quinn slides diagonally up and to the right, just like Bella the Bishop.",
            },
            {
                "name": "Count the captures",
                "question": "How many black pawns can Quinn capture from d4 in this position?",
                "answer_text": "**Four**: on d7, h4, b6, and g7. That is why the queen is so powerful!",
            },
        ],
    },
    {
        "card": "07",
        "title": "King Charlie — One Step Anywhere",
        "description": "The king is the most important piece: he can move one square in any direction, but he must never move into danger.",
        "teacher_tip": "Remind the child that the king is slow but royal — one step at a time, in any direction.",
        "setup_fen": "8/8/8/2p1p3/3K4/2p1p3/8/8 w - - 0 1",
        "story": """This is **King Charlie**, the most important piece in the whole game.

* The king can move **one square in any direction**: up, down, left, right, or diagonally.
* He is the **only piece the whole game is about**. If the king is trapped, the game ends.
* The king is slow — only one step per turn — but he is very special.

In this position, King Charlie on d4 is surrounded by black pawns. He can capture any of the diagonal pawns!""",
        "problems": [
            {
                "name": "Capture a pawn",
                "question": "How does King Charlie capture the black pawn on c5?",
                "moves": "1. Kxc5",
                "answer_text": "**Kxc5**. The king steps one diagonal square and removes the pawn.",
            },
            {
                "name": "Step sideways",
                "question": "Can you move King Charlie one square sideways to c4?",
                "moves": "1. Kc4",
                "answer_text": "**Yes! Kc4.** The king can move one square in any direction.",
            },
            {
                "name": "Only one step",
                "question": "Can King Charlie move from d4 all the way to d8 in one turn?",
                "answer_text": "**No.** The king moves only one square each turn. He is not a fast runner like Rex or Quinn.",
            },
        ],
    },
    {
        "card": "08",
        "title": "Ned the Knight — The Jumper",
        "description": "Knights move in an L-shape and are the only pieces that can jump over other pieces.",
        "teacher_tip": "Have the child trace the L with their finger: two squares one way, then one square to the side.",
        "setup_fen": "8/8/8/4p1pp/3p4/5N2/8/8 w - - 0 1",
        "story": """This is **Ned the Knight**. He does not run in straight lines. He hops!

* Ned moves in an **L-shape**: two squares in one direction, then one square to the side.
* Ned is the **only piece that can jump over other pieces**.
* He always lands on a square of the opposite color from where he started.

Look at Ned on f3. He can hop in many directions. Today he is surrounded by four black pawns, and he can capture every single one!""",
        "problems": [
            {
                "name": "Hop and capture left",
                "question": "How does Ned capture the pawn on d4?",
                "moves": "1. Nxd4",
                "answer_text": "**Nxd4**. Ned hops two squares left and one square down to land on d4.",
            },
            {
                "name": "Hop forward",
                "question": "How does Ned capture the pawn on e5?",
                "moves": "1. Nxe5",
                "answer_text": "**Nxe5**. Ned hops one square left and two squares up to land on e5.",
            },
            {
                "name": "Hop to the edge",
                "question": "How does Ned capture the pawn on h4?",
                "moves": "1. Nxh4",
                "answer_text": "**Nxh4**. Ned hops two squares right and one square down.",
            },
            {
                "name": "Hop the other way",
                "question": "How does Ned capture the pawn on g5?",
                "moves": "1. Nxg5",
                "answer_text": "**Nxg5**. Ned hops one square right and two squares up.",
            },
        ],
    },
    {
        "card": "09",
        "title": "The King and the Castle — Castling",
        "description": "Once per game, the king and a rook perform a special two-piece team move called castling.",
        "teacher_tip": "Demonstrate castling with your hand moving both pieces at the same time so the child sees it as one special move.",
        "setup_fen": chess.STARTING_FEN,
        "story": """Once in every game, King Charlie and Rex the Rook can do a **special team dance** called **castling**.

* The king moves **two squares toward the rook**.
* The rook **jumps over the king** to land right next to him.
* Castling tucks the king safely into a corner and brings the rook out to the center.

There are rules for when you can castle, but for now let's watch the move happen.""",
        "problems": [
            {
                "name": "Castle kingside",
                "question": "Follow this short opening and then watch White castle on the king side.",
                "moves": "1. e4 e5 2. Nf3 Nc6 3. Bc4 Nf6 4. O-O",
                "answer_text": "**O-O** is castling kingside. The White king goes from e1 to g1, and the rook hops from h1 to f1.",
            },
            {
                "name": "Where is the king?",
                "question": "After 4. O-O, what square is the White king on?",
                "answer_text": "**g1**. He is tucked safely in the corner.",
            },
            {
                "name": "Where is the rook?",
                "question": "After 4. O-O, what square is the White rook from h1 on now?",
                "answer_text": "**f1**. The rook jumped over the king to guard him.",
            },
        ],
    },
    {
        "card": "10",
        "title": "Capturing Practice — Take the Piece!",
        "description": "Practice spotting safe captures: move your piece onto an enemy square and remove it from the board.",
        "teacher_tip": "Ask before every capture: 'Will my piece be safe after it captures?'",
        "setup_fen": "8/6p1/7p/5N2/8/8/8/8 w - - 0 1",
        "story": """Capturing is one of the most fun parts of chess. When your piece moves onto a square held by an enemy piece, the enemy piece is removed from the board.

But be careful! Only capture when it helps you. Sometimes the piece you use to capture can be captured back!

In this position, White's knight on f5 can capture either of the two black pawns. Try both captures on your board.""",
        "problems": [
            {
                "name": "Capture the g-pawn",
                "question": "How does the knight on f5 capture the pawn on g7?",
                "moves": "1. Nxg7",
                "answer_text": "**Nxg7**. The knight hops from f5 to g7 and removes the pawn.",
            },
            {
                "name": "Capture the h-pawn",
                "question": "How does the knight capture the pawn on h6?",
                "moves": "1. Nxh6",
                "answer_text": "**Nxh6**. The knight hops from f5 to h6 and removes the pawn.",
            },
            {
                "name": "Pick one",
                "question": "Both captures are legal. Which one would you choose?",
                "answer_text": "Both are fine in this puzzle. In a real game, you would choose the capture that helps you the most. For now, practice both!",
            },
        ],
    },
    {
        "card": "11",
        "title": "Poppy's Race to the End",
        "description": "Pawns race to the other side; if a pawn reaches the last rank, it can become a new queen.",
        "teacher_tip": "Use two pawns on far-apart files first so the race is clear, then try adjacent files to show captures.",
        "setup_fen": "8/7p/8/8/8/8/P7/8 w - - 0 1",
        "story": """Pawns love to race. Their dream is to reach the other end of the board.

When a pawn reaches the last rank, the player can turn it into another piece — usually a **queen**! This is called **promotion**.

In this race, the White pawn on a2 and the Black pawn on h7 are far apart. They each try to run to the other side. Who will win?""",
        "problems": [
            {
                "name": "Run, pawns, run!",
                "question": "Both pawns march straight ahead. Play the race to the end.",
                "moves": "1. a4 h5 2. a5 h4 3. a6 h3 4. a7 h2 5. a8=Q h1=Q",
                "answer_text": "Both pawns promote! White makes a queen on a8, and Black makes a queen on h1. It is a tied race.",
            },
            {
                "name": "Blocked pawn",
                "setup_fen": "8/8/8/8/8/p7/P7/8 w - - 0 1",
                "question": "A black pawn sits right in front of the White pawn on the same file. Can White's pawn ever move?",
                "answer_text": "**No.** The White pawn on a2 is blocked by the Black pawn on a3. Pawns cannot capture straight ahead, and there is no diagonal pawn to capture.",
            },
            {
                "name": "Side by side",
                "setup_fen": "8/1p6/8/8/8/8/P7/8 w - - 0 1",
                "question": "White has a pawn on a2 and Black has a pawn on b7, on adjacent files. Can they capture each other?",
                "answer_text": "**Yes, when they meet diagonally.** For example, if White plays to a5 and Black plays to b5, White can later capture **axb6** if the black pawn is on b6.",
            },
        ],
    },
    {
        "card": "12",
        "title": "Check! Attack the King",
        "description": "When a piece attacks the enemy king, the king must get out of check — move, block, or capture.",
        "teacher_tip": "Teach children to say the word 'Check!' loudly and proudly when they attack the king.",
        "setup_fen": "8/8/k7/8/3Q4/8/8/8 w - - 0 1",
        "story": """When one of your pieces attacks the enemy king, you say **"Check!"**

The king is in danger, and he **must** escape. He has three choices:

1. **Move** to a safe square.
2. **Block** the attack by putting a piece in the way.
3. **Capture** the attacking piece.

In this position, White's queen on d4 looks at the Black king on a6 along a diagonal. Watch what happens when the queen slides closer.""",
        "problems": [
            {
                "name": "Give check",
                "question": "How does the White queen give check to the Black king?",
                "moves": "1. Qa4+",
                "expected": "check",
                "answer_text": "**Qa4+**. The queen slides to a4 and attacks the king. The '+' means check!",
            },
            {
                "name": "Run away",
                "question": "After 1. Qa4+, the Black king must move. Try moving him to b7.",
                "moves": "1. Qa4+ Kb7",
                "answer_text": "**1...Kb7** moves the king one square away to a safe place. The check is over.",
            },
            {
                "name": "Say it out loud",
                "question": "When you give check, what do you say?",
                "answer_text": "**Check!** Say it every time so everyone knows the king is under attack.",
            },
        ],
    },
    {
        "card": "13",
        "title": "Checkmate! Queen and King",
        "description": "Checkmate means the king is attacked and has no safe escape — the game ends right there.",
        "teacher_tip": "Celebrate every checkmate with a smile, then reset and try it from the other side.",
        "setup_fen": "k7/2Q5/1K6/8/8/8/8/8 w - - 0 1",
        "story": """**Checkmate** is the goal of chess. It means the enemy king is under attack and **cannot** escape, **cannot** block, and **cannot** capture the attacker.

White has a queen on c7 and a king on b6. The Black king is trapped in the corner on a8.

Can you find the one move that checkmates the black king?""",
        "problems": [
            {
                "name": "Deliver mate",
                "question": "White to move. Find the checkmate.",
                "moves": "1. Qb7#",
                "expected": "checkmate",
                "answer_text": "**Qb7#**! The queen moves to b7, attacking the king. The king has no safe squares, and the queen is guarded by the White king on b6. The '#' means checkmate.",
            },
            {
                "name": "No escape",
                "question": "After Qb7#, why can't the Black king capture the queen?",
                "answer_text": "Because the White king on b6 protects the queen on b7. The Black king would be moving into check if he tried to take her.",
            },
        ],
    },
    {
        "card": "14",
        "title": "Ladder Mate with Two Rooks",
        "description": "Two rooks can chase the enemy king to the edge of the board and deliver checkmate one row at a time.",
        "teacher_tip": "Show how the rooks take turns checking and guarding, like climbing down a ladder.",
        "setup_fen": "8/8/8/8/8/R7/1R6/k7 w - - 0 1",
        "story": """When two rooks work together, they can force the enemy king to the edge of the board. This is called a **ladder mate**.

* One rook gives check.
* The other rook guards the escape squares and protects the checking rook.
* Together they push the king to the edge until there is nowhere left to go.

In this position, the Black king is on a1 and the two White rooks on a3 and b2 are ready to finish the job.""",
        "problems": [
            {
                "name": "Ladder mate",
                "question": "White to move. Find the checkmate.",
                "moves": "1. R3a2#",
                "expected": "checkmate",
                "answer_text": "**R3a2#**! The rook from a3 slides to a2, giving check. The '3' tells us it is the rook on the 3rd rank. The rook on b2 protects a2 and guards b1, so the king cannot escape. Checkmate!",
            },
            {
                "name": "Guard and check",
                "question": "What does the rook on b2 do in the final position?",
                "answer_text": "It **protects the checking rook on a2** and **guards b1**. Without it, the Black king could capture the rook on a2.",
            },
        ],
    },
    {
        "card": "15",
        "title": "Stalemate — No Moves, No Check",
        "description": "Stalemate happens when a player has no legal move and their king is not in check — the game is a draw.",
        "teacher_tip": "This is a tricky rule! Remind children: 'no moves AND no check' means the game is tied, not a win.",
        "setup_fen": "k7/2Q5/K7/8/8/8/8/8 b - - 0 1",
        "story": """Sometimes a player is stuck but not in check. That is called **stalemate**, and it is a **draw**.

In this position, it is Black's turn. The Black king on a8 has no safe squares:

* **a7** is guarded by the White queen and the White king.
* **b8** is guarded by the White queen.
* **b7** is occupied by the White queen and guarded by the White king.

But the Black king is **not** in check right now! So it is stalemate: the game ends in a tie.""",
        "problems": [
            {
                "name": "Spot stalemate",
                "question": "It is Black to move. Is the Black king in check? Can he move anywhere?",
                "answer_text": "**No check, no moves.** That is stalemate. The game is a draw, even though White has a queen and a king.",
            },
            {
                "name": "Be careful when winning",
                "question": "If you are winning with lots of extra pieces, why is stalemate bad?",
                "answer_text": "Because stalemate turns a likely win into a tie. When you are ahead, make sure the enemy king still has a legal move before you try to trap him.",
            },
        ],
    },
    {
        "card": "16",
        "title": "Pawn Promotion — New Queen!",
        "description": "When a pawn reaches the last rank, it can become a queen, rook, bishop, or knight.",
        "teacher_tip": "Let the child physically replace the pawn with a queen when promoting; the swap makes the moment memorable.",
        "setup_fen": "8/P7/8/8/8/8/8/4k2K w - - 0 1",
        "story": """Remember Poppy the Pawn's big dream? If she reaches the very last rank, she can become a **brand-new piece**!

Most of the time we choose a **queen** because the queen is the strongest piece. That is called **promoting to a queen**.

But you can also promote to a rook, bishop, or knight — sometimes a knight promotion is a sneaky trick!""",
        "problems": [
            {
                "name": "Promote to a queen",
                "question": "White's pawn on a7 is one step from the end. How does it become a queen?",
                "moves": "1. a8=Q",
                "expected": "promotion",
                "answer_text": "**a8=Q**. Poppy moves to a8 and turns into a queen. In notation we write '=Q'.",
            },
            {
                "name": "Promote to a knight",
                "question": "Could the pawn promote to a knight instead?",
                "answer_text": "**Yes!** The move would be **a8=N**. A knight promotion is sometimes a clever trick, but a queen is usually best.",
            },
            {
                "name": "Pick the best piece",
                "question": "Which piece should you almost always choose when a pawn promotes?",
                "answer_text": "**A queen.** She is the strongest piece and helps you win faster.",
            },
        ],
    },
    {
        "card": "17",
        "title": "Find the Fastest Mate — Mate in 1",
        "description": "A problem set of three puzzles where one move ends the game with checkmate.",
        "teacher_tip": "For each puzzle, ask the child to point to every square the enemy king could run to before announcing the answer.",
        "setup_fen": "k7/2Q5/1K6/8/8/8/8/8 w - - 0 1",
        "story": """Now you are ready for real puzzles! In each position, **one move** gives checkmate.

Look at the whole board. Ask:

1. Can my piece attack the king?
2. Can the king escape?
3. Can the king capture my piece?

If the answer to 2 and 3 is **no**, you have found checkmate!""",
        "problems": [
            {
                "name": "Queen mate",
                "setup_fen": "k7/2Q5/1K6/8/8/8/8/8 w - - 0 1",
                "question": "White to move. Mate in one.",
                "solution": "Qb7#",
                "expected": "checkmate",
                "answer_text": "**Qb7#**. The queen covers every escape and is protected by the White king.",
            },
            {
                "name": "Rook ladder mate",
                "setup_fen": "8/8/8/8/8/R7/1R6/k7 w - - 0 1",
                "question": "White to move. Mate in one with a rook.",
                "solution": "R3a2#",
                "expected": "checkmate",
                "answer_text": "**R3a2#**. The rook from a3 goes to a2. The other rook on b2 protects the checking rook and guards b1.",
            },
            {
                "name": "Back-rank mate",
                "setup_fen": "6k1/6pp/5Q2/8/8/8/8/5R1K w - - 0 1",
                "question": "White to move. Mate in one on the back rank.",
                "solution": "Qf8#",
                "expected": "checkmate",
                "answer_text": "**Qf8#**. The queen slides from f6 to the back rank. The White rook on f1 protects her, so the Black king cannot capture.",
            },
        ],
    },
    {
        "card": "18",
        "title": "Mini Game — Scholar's Mate",
        "description": "Play through a tiny real game that ends with a famous four-move checkmate.",
        "teacher_tip": "After playing it once, ask the child to try moving the black pieces differently to stop the mate.",
        "setup_fen": chess.STARTING_FEN,
        "story": """Here is a **tiny real game**. It only lasts four moves, and it ends with checkmate!

This pattern is called **Scholar's Mate**. It is a famous trick that every young player learns to watch out for.

Set up a real board and play each move slowly. White brings the queen out early and aims at the weak f7 square.""",
        "problems": [
            {
                "name": "Play the mini game",
                "question": "Play these moves on your board. What is the final move?",
                "moves": "1. e4 e5 2. Qh5 Nc6 3. Bc4 Nf6 4. Qxf7#",
                "expected": "checkmate",
                "answer_text": "**Qxf7#**. White's queen captures the pawn on f7 and checkmates the Black king. The queen is protected by the bishop on c4.",
            },
            {
                "name": "Can Black defend?",
                "question": "What if Black plays 3...g6 instead of 3...Nf6? Can White still checkmate the same way?",
                "answer_text": "**No.** The pawn on g6 blocks the queen's path to f7. That is why it is important to defend the f7 square early.",
            },
            {
                "name": "Your turn",
                "question": "Now reset the board and try Scholar's Mate from the Black side. Can you stop it?",
                "answer_text": "Try playing **...g6** or **...Qe7** early to guard the f7 square. Defending is just as important as attacking.",
            },
        ],
    },
]


def strip_annotation(token: str) -> str:
    """Remove move numbers and PGN result markers from a SAN token."""
    token = token.strip()
    if not token:
        return ""
    # Drop result markers
    if token in ("*", "1-0", "0-1", "1/2-1/2"):
        return ""
    # Drop move numbers like 1. 2. 12.
    if token[0].isdigit():
        return ""
    # Drop check/mate/plus suffixes for legality probing? python-chess parse_san handles +/#.
    return token


def apply_moves(board: chess.Board, movetext: str, label: str) -> None:
    """Play a SAN movetext string from the given board, asserting legality."""
    if not movetext:
        return
    for token in movetext.split():
        san = strip_annotation(token)
        if not san:
            continue
        try:
            move = board.parse_san(san)
        except Exception as exc:
            raise ValueError(f"Illegal move '{san}' in '{label}': {exc}\nBoard:\n{board}") from exc
        if move not in board.legal_moves:
            raise ValueError(f"Move '{san}' is not legal in '{label}'")
        board.push(move)


def verify_problem(card_id: str, problem: dict, default_fen: str) -> None:
    """Verify a problem's FEN, moves, and expected result."""
    fen = problem.get("setup_fen", default_fen)
    try:
        board = chess.Board(fen)
    except Exception as exc:
        raise ValueError(f"Card {card_id} problem '{problem['name']}': invalid FEN {fen}: {exc}")

    apply_moves(board, problem.get("moves", ""), f"Card {card_id} / {problem['name']} moves")
    apply_moves(board, problem.get("solution", ""), f"Card {card_id} / {problem['name']} solution")

    expected = problem.get("expected")
    if expected == "checkmate":
        if not board.is_checkmate():
            raise ValueError(f"Card {card_id} '{problem['name']}' expected checkmate but got:\n{board}")
    elif expected == "check":
        if not board.is_check():
            raise ValueError(f"Card {card_id} '{problem['name']}' expected check but got:\n{board}")
    elif expected == "stalemate":
        if not board.is_stalemate():
            raise ValueError(f"Card {card_id} '{problem['name']}' expected stalemate but got:\n{board}")
    elif expected == "promotion":
        if not board.move_stack or board.peek().promotion is None:
            raise ValueError(f"Card {card_id} '{problem['name']}' expected a promotion move")


def render_setup_svg(card: dict) -> str:
    """Return the relative path to the generated setup SVG."""
    filename = f"card-{card['card']}-setup.svg"
    path = os.path.join(IMAGES_DIR, filename)
    board = chess.Board(card["setup_fen"])
    svg = chess.svg.board(board, size=400)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    return f"images/{filename}"


def render_problem_svg(card: dict, problem_index: int, problem: dict, default_fen: str) -> str | None:
    """If a problem has its own FEN, render that SVG too."""
    fen = problem.get("setup_fen")
    if not fen or fen == default_fen:
        return None
    filename = f"card-{card['card']}-problem-{problem_index:02d}.svg"
    path = os.path.join(IMAGES_DIR, filename)
    board = chess.Board(fen)
    svg = chess.svg.board(board, size=400)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    return f"images/{filename}"


def generate_markdown(card: dict) -> str:
    """Build the readable card markdown file."""
    setup_svg_path = render_setup_svg(card)

    # Front matter contains metadata and the structured problem set.
    frontmatter = {
        "card": card["card"],
        "title": card["title"],
        "description": card["description"],
        "teacher_tip": card["teacher_tip"],
        "setup_fen": card["setup_fen"],
        "problems": card.get("problems", []),
    }

    md = "---\n"
    md += yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True)
    md += "---\n\n"
    md += f"# {card['title']}\n\n"
    md += f"**{card['description']}**\n\n"
    md += f"**Teacher tip:** *{card['teacher_tip']}*\n\n"
    md += "## Board setup\n\n"
    md += f"![Card {card['card']} setup]({setup_svg_path})\n\n"
    md += f"**FEN:** `{card['setup_fen']}`\n\n"
    md += "## Story\n\n"
    md += card["story"].strip() + "\n\n"
    md += "## Problem set\n\n"

    for i, problem in enumerate(card.get("problems", []), start=1):
        problem_svg = render_problem_svg(card, i, problem, card["setup_fen"])
        md += f"### Problem {i}: {problem['name']}\n\n"
        md += f"{problem['question']}\n\n"
        if problem_svg:
            md += f"![Problem {i} setup]({problem_svg})\n\n"
            md += f"**FEN:** `{problem.get('setup_fen')}`\n\n"
        if problem.get("moves"):
            md += f"**Play on the board:** `{problem['moves']}`\n\n"
        if problem.get("solution"):
            md += f"**Answer move:** `{problem['solution']}`\n\n"
        md += f"**Teacher explains:** {problem['answer_text']}\n\n"
        if problem.get("note"):
            md += f"_{problem['note']}_\n\n"

    md += "---\n\n"
    md += "*Remember: every grandmaster was once a beginner. Take your time, use a real board, and have fun!*\n"
    return md


def main() -> None:
    """Generate and verify the whole card set."""
    for card in CARDS:
        # Verify the main setup FEN first.
        try:
            chess.Board(card["setup_fen"])
        except Exception as exc:
            raise ValueError(f"Card {card['card']} has invalid setup FEN: {exc}")

        # Verify every problem.
        for problem in card.get("problems", []):
            verify_problem(card["card"], problem, card["setup_fen"])

    # Write files after all verification passed.
    written = []
    for card in CARDS:
        md = generate_markdown(card)
        filename = f"card-{card['card']}-{slugify(card['title'])}.md"
        filepath = os.path.join(CARDS_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(md)
        written.append(filename)

    # Write the JSON index.
    with open(os.path.join(DATA_DIR, "cards.json"), "w", encoding="utf-8") as f:
        json.dump(CARDS, f, indent=2, ensure_ascii=False)

    print("All cards verified and generated.")
    print(f"Wrote {len(written)} markdown files and {len(os.listdir(IMAGES_DIR))} SVG diagrams.")


if __name__ == "__main__":
    main()
