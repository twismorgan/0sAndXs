# import os

from . import next_move, show_board, space, valid_move, won

if __name__ == "__main__":
    b = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "],
    ]  # b[0] top row, b[0][0] top-left
    turn = "o"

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
            if not valid_move(b, r, c, turn):
                print(f"Try again, filthy, cheating {turn}!")
                continue
        else:
            r, c = next_move(b, turn)
        b[r][c] = turn
        if won(b):
            show_board(b)
            print(f"Hooray - {turn} wins!")
            break
        if not space(b):
            show_board(b)
            print("Draw - everyone loses :-()")
            break
        if turn == "o":
            turn = "x"
        elif turn == "x":
            turn = "o"

    print("Game over - play me again soon.")
