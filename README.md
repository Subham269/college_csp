# Sudoku: A Constraint Satisfaction Game

A browser-based Sudoku game built with Python (Flask), HTML and CSS.
Pick a level, fill the grid and submit it to see your score and the solution.

**Live demo:** https://college-csp-1.onrender.com/

## Contents
- [Features](#features)
- [How to play](#how-to-play)
- [Sudoku as a CSP](#sudoku-as-a-csp)
- [How the solver works](#how-the-solver-works)
- [Tech stack](#tech-stack)
- [Project structure](#project-structure)
- [Run locally](#run-locally)
- [Deploy on Render](#deploy-on-render)
- [Future scope](#future-scope)

## Features
- Three difficulty levels
- A newly generated puzzle for each game
- Every puzzle has exactly one solution
- Score out of the number of blank cells
- Correct answers in green, wrong or empty cells in red
- Full solution shown after submitting

## How to play
1. Choose Easy, Medium or Hard.
2. Fill the empty cells with numbers from 1 to 9.
3. Do not repeat a number in any row, column or 3x3 box.
4. Press **Submit** to see your score and the solution.

| Level | Blank cells | Given numbers |
|---|---|---|
| Easy | 36 | 45 |
| Medium | 45 | 36 |
| Hard | 52 | 29 |

## Sudoku as a CSP
A constraint satisfaction problem has variables, domains and constraints.

| Part | In Sudoku |
|---|---|
| Variables | The 81 cells |
| Domains | 1 to 9 for each empty cell |
| Constraints | All numbers in a row, column or 3x3 box must differ |
| Solution | A full grid that satisfies every constraint |

## How the solver works
1. Find the empty cells.
2. Pick the one with the fewest allowed values (Minimum Remaining Values).
3. Try one of those values.
4. Solve the rest of the grid recursively.
5. Undo the value and try the next one (backtracking), until enough solutions are found.

To create a puzzle, the program first fills a complete grid. It then removes
numbers one at a time, putting a number back if removing it allows a second solution.

| Function | Job |
|---|---|
| `domain()` | Returns the values allowed in a cell |
| `solve()` | Backtracking search |
| `solutions_of()` | Collects solutions up to a limit |
| `new_puzzle()` | Generates a puzzle with one solution |
| `home()` | Shows the puzzle and checks answers |

## Tech stack
- **Frontend:** HTML, CSS, Jinja templates
- **Backend:** Python, Flask
- **Server for deployment:** Gunicorn

## Project structure
```
.
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run locally
```
pip install flask
python app.py
```
Open http://127.0.0.1:5000

## Deploy on Render
| Setting | Value |
|---|---|
| Language | Python 3 |
| Build command | `pip install -r requirements.txt` |
| Start command | `gunicorn app:app` |

## Future scope
- Timer and best scores
- Hints that explain which values are still possible
- Comparing backtracking with and without MRV
