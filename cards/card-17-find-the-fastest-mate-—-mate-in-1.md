---
card: '17'
title: Find the Fastest Mate — Mate in 1
description: A problem set of three puzzles where one move ends the game with checkmate.
teacher_tip: For each puzzle, ask the child to point to every square the enemy king
  could run to before announcing the answer.
setup_fen: k7/2Q5/1K6/8/8/8/8/8 w - - 0 1
problems:
- name: Queen mate
  setup_fen: k7/2Q5/1K6/8/8/8/8/8 w - - 0 1
  question: White to move. Mate in one.
  solution: Qb7#
  expected: checkmate
  answer_text: '**Qb7#**. The queen covers every escape and is protected by the White
    king.'
- name: Rook ladder mate
  setup_fen: 8/8/8/8/8/R7/1R6/k7 w - - 0 1
  question: White to move. Mate in one with a rook.
  solution: R3a2#
  expected: checkmate
  answer_text: '**R3a2#**. The rook from a3 goes to a2. The other rook on b2 protects
    the checking rook and guards b1.'
- name: Back-rank mate
  setup_fen: 6k1/6pp/5Q2/8/8/8/8/5R1K w - - 0 1
  question: White to move. Mate in one on the back rank.
  solution: Qf8#
  expected: checkmate
  answer_text: '**Qf8#**. The queen slides from f6 to the back rank. The White rook
    on f1 protects her, so the Black king cannot capture.'
---

# Find the Fastest Mate — Mate in 1

**A problem set of three puzzles where one move ends the game with checkmate.**

**Teacher tip:** *For each puzzle, ask the child to point to every square the enemy king could run to before announcing the answer.*

## Board setup

![Card 17 setup](images/card-17-setup.svg)

**FEN:** `k7/2Q5/1K6/8/8/8/8/8 w - - 0 1`

## Story

Now you are ready for real puzzles! In each position, **one move** gives checkmate.

Look at the whole board. Ask:

1. Can my piece attack the king?
2. Can the king escape?
3. Can the king capture my piece?

If the answer to 2 and 3 is **no**, you have found checkmate!

## Problem set

### Problem 1: Queen mate

White to move. Mate in one.

**Answer move:** `Qb7#`

**Teacher explains:** **Qb7#**. The queen covers every escape and is protected by the White king.

### Problem 2: Rook ladder mate

White to move. Mate in one with a rook.

![Problem 2 setup](images/card-17-problem-02.svg)

**FEN:** `8/8/8/8/8/R7/1R6/k7 w - - 0 1`

**Answer move:** `R3a2#`

**Teacher explains:** **R3a2#**. The rook from a3 goes to a2. The other rook on b2 protects the checking rook and guards b1.

### Problem 3: Back-rank mate

White to move. Mate in one on the back rank.

![Problem 3 setup](images/card-17-problem-03.svg)

**FEN:** `6k1/6pp/5Q2/8/8/8/8/5R1K w - - 0 1`

**Answer move:** `Qf8#`

**Teacher explains:** **Qf8#**. The queen slides from f6 to the back rank. The White rook on f1 protects her, so the Black king cannot capture.

---

*Remember: every grandmaster was once a beginner. Take your time, use a real board, and have fun!*
