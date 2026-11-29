# Python 0s and Xs game
import os

b = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "],
]  # b[0] top row, b[0][0] top-left
turn = "o"

# Along rows, Down columns, Diagonals
lines = (
    [[(r, c) for r in range(3)] for c in range(3)]
    + [[(r, c) for c in range(3)] for r in range(3)]
    + [[(0, 0), (1, 1), (2, 2)]]
    + [[(2, 0), (1, 1), (0, 2)]]
)


def won(b):
    for line in lines:
        cells = [b[r][c] for r, c in line]
        if all(cell == "x" for cell in cells) or all(cell == "o" for cell in cells):
            return True
    return False


assert won([["o", "o", "o"], ["", "", ""], ["", "", ""]])
assert won([["", "x", ""], ["", "x", ""], ["", "x", ""]])
assert won([["o", "", ""], ["", "o", ""], ["", "", "o"]])
assert not won([["", "", ""], ["", "", ""], ["", "", ""]])


def next_move(b, us):
    if us == "x":
        them = "o"
    if us == "o":
        them = "x"
    # if we have 2 in a row - fill in the third to win
    # if they have two in a fow - fill in the thrid to block
    for turn in [us, them]:
        for line in lines:
            cells = [b[r][c] for r, c in line]
            # They have 2 in a row
            if sum(cell == turn for cell in cells) == 2:
                # Get index of last one that isn't them
                # If it's aready us, we can't play there again
                rc = [(r, c) for r, c in line if b[r][c] == " "]
                if len(rc):
                    return rc[0]
    # open centre
    if b[1][1] == " ":
        return (1, 1)
    # open corner
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    for i in range(4):
        r, c = corners[i]
        if b[r][c] == " ":
            return (r, c)


assert (0, 2) == next_move([["o", "o", " "], [" ", " ", " "], [" ", " ", " "]], "x")
assert (1, 2) == next_move([[" ", " ", "x"], [" ", " ", " "], [" ", " ", "x"]], "o")
assert (1, 1) == next_move([[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]], "o")
assert (0, 0) == next_move([[" ", " ", " "], [" ", "o", " "], [" ", " ", " "]], "x")


def space():
    for row in b:
        for col_val in row:
            if col_val == " ":
                return True
    return False


def valid_move(r, c, v):
    return b[r][c] == " " and (v == "o" or v == "x")


def show_board(b):
    print("   c0 c1 c2")
    print(f"r0 {b[0][0]}  {b[0][1]}  {b[0][2]}")
    print(f"r1 {b[1][0]}  {b[1][1]}  {b[1][2]}")
    print(f"r2 {b[2][0]}  {b[2][1]}  {b[2][2]}")


computer = False
computer_str = input("Play against the computer? [y or other] ")
if computer_str == "y":
    computer = True
    player_str = input("Which side will you play? [o or x] ")
    if not player_str in ["o", "x"]:
        print("Invalid player")
        os.exit(0)

while True:
    show_board(b)
    if not computer or turn == player_str:
        print(f"Your move {turn}-s")
        try:
            r = int(input("input row: "))
            c = int(input("input col: "))
            if r not in range(3) or c not in range(3):
                raise ValueError()
        except ValueError:
            print("Erm, try r,c 0-2")
            continue
        if not valid_move(r, c, turn):
            print(f"Try again, filthy, cheating {turn}!")
            continue
    else:
        r, c = next_move(b, turn)
    b[r][c] = turn
    if won(b):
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
