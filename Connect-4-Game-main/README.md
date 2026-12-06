# Connect-4 AI

A console Connect 4 game in Python where a human plays against an AI opponent that uses the **Minimax** algorithm.



## How the AI works
- **Minimax** looks several moves ahead, assuming the human plays the best possible move.
- The search depth depends on the difficulty level you choose.
- At the depth limit, a **heuristic** scores the board by looking at every group of 4 cells:
  - 4 in a row: +100
  - 3 in a row with an empty cell: +5
  - 2 in a row with two empty cells: +2
  - Opponent has 3 with an empty cell: -8 (encourages blocking)
  - Each piece in the center column: +3

## Our modifications
- Fixed the draw case (the original crashed or hung when the board filled up).
- Added three difficulty levels (Easy, Medium, Hard).
- Tuned the defense weight from -4 to -8.
- Cleaned and simplified the code.

## How to run
```bash
python connect-4-game.py
```
Choose a level (1-3), then enter a column number (0-6) on your turn.
You are `X`, the AI is `O`.

## Credits
Based on [abdelrahman470/Connect-4-Game](https://github.com/abdelrahman470/Connect-4-Game).