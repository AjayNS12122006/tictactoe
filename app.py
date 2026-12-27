from flask import Flask, redirect, render_template_string, request, session

from ttt_console import check_winner, computer_move, new_board

app = Flask(__name__)
app.secret_key = "classroom-demo-key"  # Change this before publishing online.

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tic Tac Toe</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #1e293b;
      color: #f8fafc;
      text-align: center;
      padding: 20px 10px;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(3, min(26vw, 90px));
      gap: 8px;
      justify-content: center;
      margin: 20px 0;
    }
    .grid button {
      width: min(26vw, 90px);
      height: min(26vw, 90px);
      font-size: clamp(28px, 10vw, 40px);
      background: #38bdf8;
    }
    button {
      border: 0;
      border-radius: 10px;
      cursor: pointer;
    }
    button:disabled {
      cursor: default;
      color: #0f172a;
    }
    .action {
      font-size: 16px;
      padding: 12px 20px;
      background: #cbd5e1;
      margin: 5px;
    }
    .score {
      display: flex;
      justify-content: center;
      gap: 20px;
      flex-wrap: wrap;
    }
  </style>
</head>
<body>
  <h1>Tic Tac Toe</h1>
  <h2>
    {% if result == "draw" %}
      It's a draw!
    {% elif result == "X" %}
      You win!
    {% elif result == "O" %}
      The computer wins!
    {% else %}
      Your turn
    {% endif %}
  </h2>

  <div class="score">
    <span>You: {{ score.player }}</span>
    <span>Computer: {{ score.computer }}</span>
    <span>Draws: {{ score.draw }}</span>
  </div>

  <form method="post" action="/move">
    <div class="grid">
      {% for row in board %}
        {% set r = loop.index0 %}
        {% for cell in row %}
          <button name="cell" value="{{ r * 3 + loop.index0 }}"
                  {% if cell != " " or result %}disabled{% endif %}>
            {{ cell }}
          </button>
        {% endfor %}
      {% endfor %}
    </div>
  </form>

  <form method="post" action="/new" style="display:inline">
    <button class="action">New Game</button>
  </form>
  <form method="post" action="/reset" style="display:inline">
    <button class="action">Reset Score</button>
  </form>
</body>
</html>
"""


@app.route("/")
def home():
    board = session.get("board", new_board())
    score = session.get("score", {"player": 0, "computer": 0, "draw": 0})
    return render_template_string(PAGE, board=board, score=score,
                                  result=check_winner(board))


@app.route("/move", methods=["POST"])
def move():
    board = session.get("board", new_board())
    score = session.get("score", {"player": 0, "computer": 0, "draw": 0})
    cell = request.form.get("cell", "")

    # Accept only an empty cell from 0 to 8 while the game is active.
    if cell in [str(n) for n in range(9)] and not check_winner(board):
        row, col = divmod(int(cell), 3)
        if board[row][col] == " ":
            board[row][col] = "X"
            result = check_winner(board)

            if not result:
                row, col = computer_move(board)
                board[row][col] = "O"
                result = check_winner(board)

            if result == "X":
                score["player"] += 1
            elif result == "O":
                score["computer"] += 1
            elif result == "draw":
                score["draw"] += 1

            session["board"] = board
            session["score"] = score

    return redirect("/")


@app.route("/new", methods=["POST"])
def new_game():
    session.pop("board", None)
    return redirect("/")


@app.route("/reset", methods=["POST"])
def reset_score():
    session["score"] = {"player": 0, "computer": 0, "draw": 0}
    session.pop("board", None)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
