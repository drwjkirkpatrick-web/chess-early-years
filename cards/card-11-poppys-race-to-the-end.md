---
card: '11'
title: Poppy's Race to the End
description: Pawns race to the other side; if a pawn reaches the last rank, it can
  become a new queen.
teacher_tip: Use two pawns on far-apart files first so the race is clear, then try
  adjacent files to show captures.
setup_fen: 8/7p/8/8/8/8/P7/8 w - - 0 1
problems:
- name: Run, pawns, run!
  question: Both pawns march straight ahead. Play the race to the end.
  moves: 1. a4 h5 2. a5 h4 3. a6 h3 4. a7 h2 5. a8=Q h1=Q
  answer_text: Both pawns promote! White makes a queen on a8, and Black makes a queen
    on h1. It is a tied race.
- name: Blocked pawn
  setup_fen: 8/8/8/8/8/p7/P7/8 w - - 0 1
  question: A black pawn sits right in front of the White pawn on the same file. Can
    White's pawn ever move?
  answer_text: '**No.** The White pawn on a2 is blocked by the Black pawn on a3. Pawns
    cannot capture straight ahead, and there is no diagonal pawn to capture.'
- name: Side by side
  setup_fen: 8/1p6/8/8/8/8/P7/8 w - - 0 1
  question: White has a pawn on a2 and Black has a pawn on b7, on adjacent files.
    Can they capture each other?
  answer_text: '**Yes, when they meet diagonally.** For example, if White plays to
    a5 and Black plays to b5, White can later capture **axb6** if the black pawn is
    on b6.'
---

# Poppy's Race to the End

**Pawns race to the other side; if a pawn reaches the last rank, it can become a new queen.**

**Teacher tip:** *Use two pawns on far-apart files first so the race is clear, then try adjacent files to show captures.*

## Board setup

![Card 11 setup](images/card-11-setup.svg)

**FEN:** `8/7p/8/8/8/8/P7/8 w - - 0 1`

## Story

Pawns love to race. Their dream is to reach the other end of the board.

When a pawn reaches the last rank, the player can turn it into another piece — usually a **queen**! This is called **promotion**.

In this race, the White pawn on a2 and the Black pawn on h7 are far apart. They each try to run to the other side. Who will win?

## Problem set

### Problem 1: Run, pawns, run!

Both pawns march straight ahead. Play the race to the end.

**Play on the board:** `1. a4 h5 2. a5 h4 3. a6 h3 4. a7 h2 5. a8=Q h1=Q`

**Teacher explains:** Both pawns promote! White makes a queen on a8, and Black makes a queen on h1. It is a tied race.

### Problem 2: Blocked pawn

A black pawn sits right in front of the White pawn on the same file. Can White's pawn ever move?

![Problem 2 setup](images/card-11-problem-02.svg)

**FEN:** `8/8/8/8/8/p7/P7/8 w - - 0 1`

**Teacher explains:** **No.** The White pawn on a2 is blocked by the Black pawn on a3. Pawns cannot capture straight ahead, and there is no diagonal pawn to capture.

### Problem 3: Side by side

White has a pawn on a2 and Black has a pawn on b7, on adjacent files. Can they capture each other?

![Problem 3 setup](images/card-11-problem-03.svg)

**FEN:** `8/1p6/8/8/8/8/P7/8 w - - 0 1`

**Teacher explains:** **Yes, when they meet diagonally.** For example, if White plays to a5 and Black plays to b5, White can later capture **axb6** if the black pawn is on b6.

---

*Remember: every grandmaster was once a beginner. Take your time, use a real board, and have fun!*
