# Chess Early Years

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Cards](https://img.shields.io/badge/cards-18-brightgreen.svg)]()
[![Verified](https://img.shields.io/badge/chess--verified-passing-brightgreen.svg)]()

> A gentle, playful, and **perfectly scaffolded** first step into chess for bright six-year-olds — one card, one concept, one real-board puzzle at a time.

**Chess Early Years** is a set of printable lesson cards. Each card introduces a single idea, shows the starting position as a picture, tells a short story, and ends with a problem set that a child and grown-up can work through together on a **real chess board**. Every move has been checked with `python-chess` so the notation on the page matches the pieces on the board.

The piece characters — **Poppy the Pawn**, **Rex the Rook**, **Bella the Bishop**, **Quinn the Queen**, **King Charlie**, and **Ned the Knight** — come from the piece-persona system used in [Chess Scholar](https://github.com/drwjkirkpatrick-web/chess-scholar), re-imagined here for younger learners.

---

## How to use the cards

1. **Pick one card.** Read the short description and teacher tip.
2. **Set up the position** on a real board using the diagram and the FEN string.
3. **Read the story** out loud.
4. **Work through the problem set.** The child moves the pieces; the grown-up reads the notation.
5. **Say the moves in kid words** first, then point to the grown-up notation. Example: "Poppy goes from e2 to e4" matches `1. e4`.

No screen is required — the cards are designed for lap reading, kitchen tables, and classroom rugs.

---

## The 18-card journey

| # | Card | One-sentence idea |
|---|------|-------------------|
| 01 | Meet the Chessboard | Names of the squares and the "light on right" rule. |
| 02 | Poppy the Pawn — First Moves | Pawns march forward and get a two-step bonus on their first move. |
| 03 | Poppy's Diagonal Capture | Pawns capture one square diagonally, never straight ahead. |
| 04 | Rex the Rook — Straight Lines | Rooks zoom along ranks and files. |
| 05 | Bella the Bishop — Diagonal Lines | Bishops glide on diagonals and stay on one color. |
| 06 | Quinn the Queen — The Strongest Mover | The queen moves like a rook and bishop combined. |
| 07 | King Charlie — One Step Anywhere | The king moves one square in any direction and is the most important piece. |
| 08 | Ned the Knight — The Jumper | Knights hop in an L-shape and can jump over pieces. |
| 09 | The King and the Castle — Castling | Once per game, king and rook do a special safety dance. |
| 10 | Capturing Practice — Take the Piece! | Capturing means moving onto an enemy square and removing the piece. |
| 11 | Poppy's Race to the End | Pawns race to promote into a new queen. |
| 12 | Check! Attack the King | When a piece attacks the king, we say "Check!" |
| 13 | Checkmate! Queen and King | The king is trapped: no escape, no block, no capture. |
| 14 | Ladder Mate with Two Rooks | Two rooks chase the king to the edge and finish together. |
| 15 | Stalemate — No Moves, No Check | No legal moves and not in check means a draw. |
| 16 | Pawn Promotion — New Queen! | A pawn that reaches the last rank becomes a new piece. |
| 17 | Find the Fastest Mate — Mate in 1 | Three puzzles where one move ends the game. |
| 18 | Mini Game — Scholar's Mate | A famous four-move game to play through on a real board. |

---

## Repository structure

```
chess-early-years/
├── README.md                 # You are here
├── LICENSE                   # MIT
├── .gitignore
├── cards/                    # One printable lesson card per file
│   ├── images/               # SVG board diagrams for each card and problem
│   ├── card-01-meet-the-chessboard.md
│   ├── card-02-poppy-the-pawn-first-moves.md
│   └── ...
├── scripts/
│   ├── generate.py           # Builds cards and images from the source data
│   └── verify.py             # Machine-checks every FEN and move in the cards
└── data/                     # Generated JSON index (created by generate.py)
    └── cards.json
```

---

## Verification

Every position and move in the cards has been checked. To re-run the checker:

```bash
cd chess-early-years
/usr/bin/python3.10 scripts/verify.py
```

You should see:

```
  ✓ card-01-meet-the-chessboard.md
  ✓ card-02-poppy-the-pawn-first-moves.md
  ...
18 card(s) passed, 0 failed.
```

If you change a card, run `verify.py` before sharing it with a child. The checker uses `python-chess` to confirm every FEN loads and every notation line is a legal move.

---

## Regenerating the cards

The cards and images were generated from `scripts/generate.py`. To rebuild after editing the source data:

```bash
cd chess-early-years
/usr/bin/python3.10 scripts/generate.py
```

This also re-creates `data/cards.json` for anyone who wants to build an app or printable PDF around the card set.

---

## Pedagogy

* **One concept per card.** A six-year-old's working memory is small; each card stops after one new rule.
* **Physical board first.** The diagram is only a starting picture — the learning happens by moving real pieces.
* **Piece personas.** Each piece has a name and personality so rules stick as stories, not abstractions.
* **Puzzles before theory.** Children meet a position, try it, and then hear why it works.
* **Teacher-in-the-loop.** Every card has a grown-up tip because the best chess teacher is still a patient human.

---

## Printing tips

Open any card file in your browser (for example, on GitHub) and use the browser print dialog. For a physical deck:

1. Print each card on its own page.
2. Use cardstock if possible.
3. Keep a small zip bag of pieces or a travel set nearby so setup is instant.

---

## Contributing

Found a clearer way to explain a rule, a prettier diagram, or a new puzzle? Open an issue or pull request at `drwjkirkpatrick-web/chess-early-years`. All changes should keep the cards verified by `scripts/verify.py`.
