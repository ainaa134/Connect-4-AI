[ainaa134](https://github.com/ainaa134)
[Connect-4-AI](https://github.com/ainaa134/Connect-4-AI)
Repository navigation
[Code](https://github.com/ainaa134/Connect-4-AI)
[Issues](https://github.com/ainaa134/Connect-4-AI/issues)
[Pull requests](https://github.com/ainaa134/Connect-4-AI/pulls)
[Agents](https://github.com/ainaa134/Connect-4-AI/agents?author=ainaa134)
[Actions](https://github.com/ainaa134/Connect-4-AI/actions)
[Projects](https://github.com/ainaa134/Connect-4-AI/projects)
[Wiki](https://github.com/ainaa134/Connect-4-AI/wiki)
[Security and quality](https://github.com/ainaa134/Connect-4-AI/security)
[Connect-4-AI](https://github.com/ainaa134/Connect-4-AI/tree/main)
/Connect-4-Game-main/
[ainaa134](https://github.com/ainaa134)
[ainaa134](https://github.com/ainaa134/Connect-4-AI/commits?author=ainaa134)
[Add pygame GUI version](https://github.com/ainaa134/Connect-4-AI/commit/b4ab5a4063c67fd957dc1f8f0c0e12e20695fbe4)
[b4ab5a4](https://github.com/ainaa134/Connect-4-AI/commit/b4ab5a4063c67fd957dc1f8f0c0e12e20695fbe4)
 · 
now
Name	Last commit message	Last commit date
[..](https://github.com/ainaa134/Connect-4-AI/tree/main)
[README.md](https://github.com/ainaa134/Connect-4-AI/blob/main/Connect-4-Game-main/README.md)
[Add pygame GUI version](https://github.com/ainaa134/Connect-4-AI/commit/b4ab5a4063c67fd957dc1f8f0c0e12e20695fbe4)
now
[connect-4-game.py](https://github.com/ainaa134/Connect-4-AI/blob/main/Connect-4-Game-main/connect-4-game.py)
[Fix draw, add difficulty levels, tune defense weight](https://github.com/ainaa134/Connect-4-AI/commit/9ffcbdc01dc00668db29b5f9a27f0c165b74389f)
21 minutes ago
[connect4_gui.py](https://github.com/ainaa134/Connect-4-AI/blob/main/Connect-4-Game-main/connect4_gui.py)
[Add pygame GUI version](https://github.com/ainaa134/Connect-4-AI/commit/4804ffa6516e06ca9e574d3e9c3123d9c0845645)
now
[README.md](https://github.com/ainaa134/Connect-4-AI/tree/main/Connect-4-Game-main#readme)
Connect-4 AI
A console-based Connect 4 game written in Python, where you play against an AI opponent powered by the Minimax algorithm.

Overview
Connect 4 is played on a 6×7 board. Players take turns dropping a piece into a column, and the piece falls to the lowest empty cell. The first player to connect four pieces in a row, horizontally, vertically, or diagonally, wins. If the board fills up with no winner, the game is a draw.

Features
Human vs AI gameplay in the terminal
Three difficulty levels (Easy, Medium, Hard)
Input validation (invalid or full columns are rejected)
Win and draw detection
No external libraries required
How the AI Works
The AI uses the Minimax algorithm:

It simulates every possible move, then every possible reply, up to a fixed number of moves ahead (the search depth).
It assumes the human always plays the best possible move.
It picks the move that guarantees the best outcome under that assumption.
When the search reaches its depth limit without a winner, the board is evaluated with a heuristic. Every group of 4 adjacent cells (horizontal, vertical, and diagonal) is scored as follows:

Pattern	Score
4 AI pieces in a row	+100
3 AI pieces and 1 empty cell	+5
2 AI pieces and 2 empty cells	+2
3 opponent pieces and 1 empty cell	-8
Each AI piece in the center column	+3
The negative score for opponent threats encourages the AI to block them, and the center column bonus reflects its strategic value.

Difficulty Levels
Level	Search Depth
Easy	2
Medium	4
Hard	5
A higher depth makes the AI stronger but slower.

Getting Started
Requirements: Python 3

Run the game:

python connect-4-game.py
How to Play
Choose a difficulty level (1-3).
On your turn, enter a column number from 0 to 6.
You are X and the AI is O.
  0 1 2 3 4 5 6
----------------
| - - - - - - - |
| - - - - - - - |
| - - - - - - - |
| - - - O - - - |
| - - X X - - - |
| X O O X - - - |
----------------
Project Structure
connect-4-game.py   # Game logic, Minimax AI, and main loop
README.md           # Project documentation
Run the GUI version
pip install pygame-ce
python connect4_gui.py