board = [" "] * 9

def print_board():
    print()
    for i in range(3):
        print(" | ".join(board[i * 3:i * 3 + 3]))
        if i < 2:
            print("--+---+--")
    print()

def check_winner(player):
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]
    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def is_full():
    for i in range(9):
        if board[i] == " ":
            return False
    return True

def minimax(computer_turn):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if is_full():
        return 0
    if computer_turn:
        best_score = -2
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = 2
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)
        return best_score

def computer_move():
    best_score = -2
    best_move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    board[best_move] = "O"

print("TIC-TAC-TOE")
print("You = X")
print("Computer = O")
print("Enter positions from 1 to 9")

while True:
    print_board()
    move = int(input("Enter your move: ")) - 1
    if move < 0 or move >= 9 or board[move] != " ":
        print("Invalid move!")
        continue
    board[move] = "X"
    if check_winner("X"):
        print_board()
        print("You win!")
        break
    if is_full():
        print_board()
        print("Draw!")
        break
    computer_move()
    if check_winner("O"):
        print_board()
        print("Computer wins!")
        break
    if is_full():
        print_board()
        print("Draw!")
        break
