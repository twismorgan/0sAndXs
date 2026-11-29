# Python 0s and Xs game

b = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "],
]  # b[0] top row, b[0][0] top-left
turn = "o"


def won():
    for i in range(3):
        if (
            (b[i][0] == turn and b[i][1] == turn and b[i][2] == turn)
            or (b[0][i] == turn and b[1][i] == turn and b[2][i] == turn)
            or (b[0][0] == turn and b[1][1] == turn and b[2][2] == turn)
            or (b[0][2] == turn and b[1][1] == turn and b[2][0] == turn)
        ):
            return True
    return False


def space():
    for row in b:
        for col_val in row:
            if col_val == " ":
                return True
    return False


def valid_move(r, c, v):
    return b[r][c] == " " and (v == "o" or v == "x")


def show_board(b):
    print("  c0 c1 c2")
    print(f"r0{b[0][0]}  {b[0][1]}  {b[0][2]}")
    print(f"r1{b[1][0]}  {b[1][1]}  {b[1][2]}")
    print(f"r2{b[2][0]}  {b[2][1]}  {b[2][2]}")


while True:
    show_board(b)
    print(f"Your move {turn}-s")
    r = int(input("input row: "))
    c = int(input("input col: "))
    if not valid_move(r, c, turn):
        print(f"Try again, filthy, cheating {turn}!")
        continue
    b[r][c] = turn
    if won():
        show_board(b)
        print(f"Hooray - {turn} wins!")
        break
    if not space():
        show_board(b)
        print("Draw - everyone loses :-()")
        break
    if turn == "o":
        turn = "x"
    elif turn == "x":
        turn = "o"
print("Game over - play me again soon.")
