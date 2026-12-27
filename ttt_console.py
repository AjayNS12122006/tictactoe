import random


def new_board():
    # A 2D list with 3 rows and 3 columns.
    return [[" ", " ", " "] for _ in range(3)]


def check_winner(board):
    # Check each row and column.
    for i in range(3):
        if board[i][0] != " " and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]
        if board[0][i] != " " and board[0][i] == board[1][i] == board[2][i]:
            return board[0][i]

    # Check both diagonals.
    if board[0][0] != " " and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] != " " and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    # If every space is filled, the game is a draw.
    for row in board:
        if " " in row:
            return None
    return "draw"


def computer_move(board):
    # First, try to win.
    move = find_move(board, "O")
    if move:
        return move

    # Otherwise, block the player's winning move.
    move = find_move(board, "X")
    if move:
        return move

    # Take the centre if it is empty.
    if board[1][1] == " ":
        return 1, 1

    # Otherwise choose a random empty space.
    empty = []
    for r in range(3):
        for c in range(3):
            if board[r][c] == " ":
                empty.append((r, c))
    return random.choice(empty)


def find_move(board, mark):
    # Try each empty space and see if this mark would win.
    for r in range(3):
        for c in range(3):
            if board[r][c] == " ":
                board[r][c] = mark
                if check_winner(board) == mark:
                    board[r][c] = " "
                    return r, c
                board[r][c] = " "
    return None


def show(board):
    print()
    for r in range(3):
        cells = []
        for c in range(3):
            # Show the move number in empty spaces.
            cells.append(board[r][c] if board[r][c] != " " else str(r * 3 + c + 1))
        print(" " + " | ".join(cells))
        if r < 2:
            print("---+---+---")
    print()


def main():
    score = {"player": 0, "computer": 0, "draw": 0}

    while True:
        board = new_board()
        while True:
            show(board)
            move = input("You are X. Enter 1-9: ").strip()

            if move not in [str(n) for n in range(1, 10)]:
                print("Invalid input. Enter a number from 1 to 9.")
                continue

            row, col = divmod(int(move) - 1, 3)
            if board[row][col] != " ":
                print("That space is taken. Try again.")
                continue

            board[row][col] = "X"
            result = check_winner(board)
            if result:
                break

            row, col = computer_move(board)
            board[row][col] = "O"
            result = check_winner(board)
            if result:
                break

        show(board)
        if result == "draw":
            print("It's a draw!")
            score["draw"] += 1
        elif result == "X":
            print("You win!")
            score["player"] += 1
        else:
            print("The computer wins!")
            score["computer"] += 1

        print(f"Score - You: {score['player']}, Computer: "
              f"{score['computer']}, Draws: {score['draw']}")
        again = input("Play another game? (y/n): ").strip().lower()
        if again != "y":
            break


if __name__ == "__main__":
    main()
