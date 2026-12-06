# Connect 4 AI

A Connect 4 game written in Python, where you play against an AI opponent powered by the **Minimax** algorithm. It comes in two versions: a terminal version and a graphical version.

## Overview

Connect 4 is played on a 6×7 board. Players take turns dropping a piece into a column, and the piece falls to the lowest empty cell. The first player to connect four pieces in a row, horizontally, vertically, or diagonally, wins. If the board fills up with no winner, the game is a draw.

## Features

- Human vs AI gameplay (terminal version and graphical version)
- Three difficulty levels (Easy, Medium, Hard)
- Input validation (invalid or full columns are rejected)
- Win and draw detection
- The terminal version needs no external libraries (the GUI version needs `pygame-ce`)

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

### Terminal version

```bash
python connect-4-game.py
```

Choose a difficulty level (1-3), then enter a column number from 0 to 6 on your turn. You are `X` and the AI is `O`.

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

### Graphical version

```bash
pip install pygame-ce
python connect4_gui.py
```

Pick a difficulty from the menu, then click a column to drop your piece. You are red and the AI is yellow.

## Project Structure

```
connect-4-game.py   # Terminal version: game logic, Minimax AI, and main loop
connect4_gui.py     # Graphical version (pygame): same game and AI with a window
README.md           # Project documentation
```