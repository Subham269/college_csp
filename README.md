# Sudoku: A Constraint Satisfaction Game

A browser-based Sudoku game made with Python (Flask), HTML and CSS.
Fill the grid, submit it, see your score and view the solution.

**Live demo:** add your Render link here

## Features
- Three levels: Easy (36 blanks), Medium (45) and Hard (52)
- Every puzzle has exactly one solution
- Correct cells are shown in green, wrong or empty cells in red

## Sudoku as a constraint satisfaction problem
| Concept | In this game |
|---|---|
| Variables | The 81 cells |
| Domain | Numbers 1 to 9 |
| Constraints | No repeats in any row, column or 3x3 box |
| Search | Backtracking |
| Heuristic | Minimum Remaining Values (MRV) |

`domain()` finds the values allowed in a cell, `solve()` searches for solutions
and `new_puzzle()` removes numbers while the solution stays unique.

## Run locally
    pip install flask
    python app.py

Then open http://127.0.0.1:5000

## Project structure
    app.py              game logic and web routes
    templates/          HTML page
    static/             CSS
    requirements.txt    Python packages
