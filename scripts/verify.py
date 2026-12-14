#!/usr/bin/env python3
"""
Verify the chess-early-years card set.

Usage:
    /usr/bin/python3.10 scripts/verify.py

This script reads each card markdown file, extracts its YAML frontmatter,
and checks:
  - the setup FEN is valid
  - every problem's setup FEN is valid
  - every listed move/solution is legal from that position
  - expected results (checkmate, check, stalemate, promotion) are correct
"""

import os
import re
import sys

import yaml
import chess

CARDS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cards")


def strip_token(token: str) -> str:
    """Drop move numbers and PGN result markers from a token."""
    token = token.strip()
    if not token:
        return ""
    if token in ("*", "1-0", "0-1", "1/2-1/2"):
        return ""
    if token[0].isdigit():
        return ""
    return token


def apply_moves(board: chess.Board, movetext: str) -> None:
    """Play a SAN movetext from the given board."""
    if not movetext:
        return
    for token in movetext.split():
        san = strip_token(token)
        if not san:
            continue
        try:
            move = board.parse_san(san)
        except Exception as exc:
            raise ValueError(f"Illegal move '{san}' in: {movetext}\nBoard:\n{board}") from exc
        if move not in board.legal_moves:
            raise ValueError(f"Move '{san}' is not legal.\nBoard:\n{board}")
        board.push(move)


def parse_frontmatter(path: str) -> dict:
    """Extract YAML frontmatter from a markdown file."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        raise ValueError(f"No YAML frontmatter found in {path}")
    return yaml.safe_load(match.group(1))


def verify_card(path: str) -> None:
    """Verify one card and raise a ValueError on any problem."""
    card = parse_frontmatter(path)
    card_id = card.get("card", os.path.basename(path))

    # Main setup FEN must load.
    try:
        chess.Board(card["setup_fen"])
    except Exception as exc:
        raise ValueError(f"Card {card_id}: invalid setup FEN {card['setup_fen']}: {exc}")

    for problem in card.get("problems", []):
        fen = problem.get("setup_fen", card["setup_fen"])
        try:
            board = chess.Board(fen)
        except Exception as exc:
            raise ValueError(f"Card {card_id} '{problem.get('name', '?')}': invalid FEN {fen}: {exc}")

        apply_moves(board, problem.get("moves", ""))
        apply_moves(board, problem.get("solution", ""))

        expected = problem.get("expected")
        if expected == "checkmate" and not board.is_checkmate():
            raise ValueError(f"Card {card_id} '{problem.get('name')}' expected checkmate.\n{board}")
        if expected == "check" and not board.is_check():
            raise ValueError(f"Card {card_id} '{problem.get('name')}' expected check.\n{board}")
        if expected == "stalemate" and not board.is_stalemate():
            raise ValueError(f"Card {card_id} '{problem.get('name')}' expected stalemate.\n{board}")
        if expected == "promotion":
            if not board.move_stack or board.peek().promotion is None:
                raise ValueError(f"Card {card_id} '{problem.get('name')}' expected a promotion move.")


def main() -> int:
    """Run verification across all card files."""
    errors = []
    passed = 0
    for filename in sorted(os.listdir(CARDS_DIR)):
        if not filename.endswith(".md"):
            continue
        path = os.path.join(CARDS_DIR, filename)
        try:
            verify_card(path)
            print(f"  ✓ {filename}")
            passed += 1
        except Exception as exc:
            print(f"  ✗ {filename}")
            errors.append((filename, str(exc)))

    print(f"\n{passed} card(s) passed, {len(errors)} failed.")
    if errors:
        print("\nFailures:")
        for filename, msg in errors:
            print(f"\n{filename}:\n{msg}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
