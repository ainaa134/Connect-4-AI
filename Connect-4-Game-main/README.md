# Connect-4 AI

A console-based Connect 4 game written in Python, where you play against an AI opponent powered by the **Minimax** algorithm.

## Overview

Connect 4 is played on a 6×7 board. Players take turns dropping a piece into a column, and the piece falls to the lowest empty cell. The first player to connect four pieces in a row, horizontally, vertically, or diagonally, wins. If the board fills up with no winner, the game is a draw.

## Features

- Human vs AI gameplay in the terminal
- Three difficulty levels (Easy, Medium, Hard)
- Input validation (invalid or full columns are rejected)
- Win and draw detection
- No external libraries required

## How the AI Works

The AI uses the **Minimax** algorithm:

1. It simulates every possible move, then every possible reply, up to a fixed number of moves ahead (the search depth).
2. It assumes the human always plays the best possible move.
3. It picks the move that guarantees the best outcome under that assumption.

When the search reaches its depth limit without a winner, the board is evaluated with a heuristic. Every group of 4 adjacent cells (horizontal, vertical, and diagonal) is scored as follows:

| Pattern | Score |
|---|---|
| 4 AI pieces in a row | +100 |
| 3 AI pieces and 1 empty cell | +5 |
| 2 AI pieces and 2 empty cells | +2 |
| 3 opponent pieces and 1 empty cell | -8 |
| Each AI piece in the center column | +3 |

The negative score for opponent threats encourages the AI to block them, and the center column bonus reflects its strategic value.

## Difficulty Levels

| Level | Search Depth |
|---|---|
| Easy | 2 |
| Medium | 4 |
| Hard | 5 |

A higher depth makes the AI stronger but slower.

## Getting Started

**Requirements:** Python 3

**Run the game:**

```bash
python connect-4-game.py
```

## How to Play

1. Choose a difficulty level (1-3).
2. On your turn, enter a column number from 0 to 6.
3. You are `X` and the AI is `O`.

```
  0 1 2 3 4 5 6
----------------
| - - - - - - - |
| - - - - - - - |
| - - - - - - - |
| - - - O - - - |
| - - X X - - - |
| X O O X - - - |
----------------
```

## Project Structure

```
connect-4-game.py   # Game logic, Minimax AI, and main loop
README.md           # Project documentation
```

## Run the GUI version

```bash
pip install pygame-ce
python connect4_gui.py
```