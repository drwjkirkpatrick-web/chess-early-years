---
card: '14'
title: Ladder Mate with Two Rooks
description: Two rooks can chase the enemy king to the edge of the board and deliver
  checkmate one row at a time.
teacher_tip: Show how the rooks take turns checking and guarding, like climbing down
  a ladder.
setup_fen: 8/8/8/8/8/R7/1R6/k7 w - - 0 1
problems:
- name: Ladder mate
  question: White to move. Find the checkmate.
  moves: 1. R3a2#
  expected: checkmate
  answer_text: '**R3a2#**! The rook from a3 slides to a2, giving check. The ''3''
    tells us it is the rook on the 3rd rank. The rook on b2 protects a2 and guards
    b1, so the king cannot escape. Checkmate!'
- name: Guard and check
  question: What does the rook on b2 do in the final position?
  answer_text: It **protects the checking rook on a2** and **guards b1**. Without
    it, the Black king could capture the rook on a2.
---

# Ladder Mate with Two Rooks

**Two rooks can chase the enemy king to the edge of the board and deliver checkmate one row at a time.**

**Teacher tip:** *Show how the rooks take turns checking and guarding, like climbing down a ladder.*

## Board setup

![Card 14 setup](images/card-14-setup.svg)

**FEN:** `8/8/8/8/8/R7/1R6/k7 w - - 0 1`

## Story

When two rooks work together, they can force the enemy king to the edge of the board. This is called a **ladder mate**.

* One rook gives check.
* The other rook guards the escape squares and protects the checking rook.
* Together they push the king to the edge until there is nowhere left to go.

In this position, the Black king is on a1 and the two White rooks on a3 and b2 are ready to finish the job.

## Problem set

### Problem 1: Ladder mate

White to move. Find the checkmate.

**Play on the board:** `1. R3a2#`

**Teacher explains:** **R3a2#**! The rook from a3 slides to a2, giving check. The '3' tells us it is the rook on the 3rd rank. The rook on b2 protects a2 and guards b1, so the king cannot escape. Checkmate!

### Problem 2: Guard and check

What does the rook on b2 do in the final position?

**Teacher explains:** It **protects the checking rook on a2** and **guards b1**. Without it, the Black king could capture the rook on a2.

---

*Remember: every grandmaster was once a beginner. Take your time, use a real board, and have fun!*
