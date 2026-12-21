# Sudoku as a Constraint Satisfaction Problem
# Variables: 81 cells | Domain: 1-9
# Constraint: no repeats in a row, column or 3x3 box
import random
from flask import Flask, render_template, request

app = Flask(__name__)
LEVELS = {"easy": 36, "medium": 45, "hard": 52}   # number of blank cells


def domain(board, i):
    """Values cell i can take without breaking a constraint."""
    row, col = divmod(i, 9)
    used = set(board[row * 9:row * 9 + 9])           # same row
    used |= set(board[col::9])                       # same column
    for r in range(row // 3 * 3, row // 3 * 3 + 3):  # same box
        used |= set(board[r * 9 + col // 3 * 3: r * 9 + col // 3 * 3 + 3])
    return [v for v in range(1, 10) if v not in used]


def solve(board, solutions, limit):
    """Backtracking search. Collects up to `limit` solutions."""
    empty = [i for i in range(81) if board[i] == 0]
    if not empty:
        solutions.append(board[:])
        return
    # pick the cell with the fewest possible values (MRV heuristic)
    cell = min(empty, key=lambda i: len(domain(board, i)))
    values = domain(board, cell)
    random.shuffle(values)
    for v in values:
        board[cell] = v
        solve(board, solutions, limit)
        board[cell] = 0                              # backtrack
        if len(solutions) >= limit:
            return


def solutions_of(board, limit):
    found = []
    solve(board[:], found, limit)
    return found


def new_puzzle(blanks=45):
    """Fill a grid, then remove numbers while the answer stays unique."""
    board = solutions_of([0] * 81, 1)[0]
    removed = 0
    for i in random.sample(range(81), 81):
        value, board[i] = board[i], 0
        if len(solutions_of(board, 2)) == 1:
            removed += 1
        else:
            board[i] = value
        if removed == blanks:
            break
    return board


@app.route("/", methods=["GET", "POST"])
def home():
    level = request.args.get("level", "medium")
    if level not in LEVELS:
        level = "medium"

    if request.method == "GET":
        return render_template("index.html", puzzle=new_puzzle(LEVELS[level]),
                               answers=None, level=level, levels=LEVELS)

    puzzle = [int(ch) for ch in request.form["puzzle"]]
    solution = solutions_of(puzzle, 1)[0]
    answers = [request.form.get(f"c{i}", "") for i in range(81)]
    blanks = [i for i in range(81) if puzzle[i] == 0]
    score = sum(answers[i] == str(solution[i]) for i in blanks)
    return render_template("index.html", puzzle=puzzle, answers=answers,
                           solution=solution, score=score, total=len(blanks),
                           level=level, levels=LEVELS)


if __name__ == "__main__":
    app.run(debug=True)
