import os

def clear_screen():
    # Clear console screen for better UX
    os.system('cls' if os.name == 'nt' else 'clear')

def print_welcome():
    print("Welcome to Tic Tac Toe!")
    print("Player 1: X")
    print("Player 2: O\n")

def print_board(board):
    # Display the board with positions or marks
    display = []
    for i, cell in enumerate(board):
        display.append(cell if cell != '-' else str(i+1))
    print("Current Board:")
    print(f" {display[0]} | {display[1]} | {display[2]}")
    print("---+---+---")
    print(f" {display[3]} | {display[4]} | {display[5]}")
    print("---+---+---")
    print(f" {display[6]} | {display[7]} | {display[8]}\n")

def check_win(board, player_mark):
    # Winning combinations indices
    wins = [
        (0,1,2), (3,4,5), (6,7,8),  # rows
        (0,3,6), (1,4,7), (2,5,8),  # columns
        (0,4,8), (2,4,6)            # diagonals
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] == player_mark:
            return True
    return False

def check_draw(board):
    return '-' not in board

def save_game(board, player_turn):
    try:
        with open("game_state.txt", "w") as f:
            # Write board rows
            for i in range(0, 9, 3):
                f.write(",".join(board[i:i+3]) + "\n")
            f.write(f"Player Turn: {player_turn}\n")
        print("Game state saved!")
        print("(Current board and player turn recorded in game_state.txt)\n")
    except Exception as e:
        print(f"Error saving game: {e}")

def load_game():
    if not os.path.exists("game_state.txt"):
        return None, None
    try:
        with open("game_state.txt", "r") as f:
            lines = f.read().strip().splitlines()
            if len(lines) < 4:
                return None, None
            board = []
            for i in range(3):
                row = lines[i].split(",")
                if len(row) != 3:
                    return None, None
                board.extend(row)
            player_turn_line = lines[3]
            if not player_turn_line.startswith("Player Turn:"):
                return None, None
            player_turn = int(player_turn_line.split(":")[1].strip())
            return board, player_turn
    except Exception as e:
        print(f"Error loading game: {e}")
        return None, None

def get_player_move(board, player_num):
    while True:
        try:
            move = input(f"Player {player_num}, enter your move (1-9) or 's' to save: ").strip()
            if move.lower() == 's':
                return 'save'
            move = int(move)
            if move < 1 or move > 9:
                print("Invalid input. Please enter a number between 1 and 9.")
                continue
            if board[move-1] != '-':
                print("That position is already taken. Choose another.")
                continue
            return move - 1
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9 or 's' to save.")

def main():
    clear_screen()
    print_welcome()

    # Ask if user wants to load a saved game
    board, player_turn = None, None
    if os.path.exists("game_state.txt"):
        choice = input("Load saved game? (y/n): ").strip().lower()
        if choice == 'y':
            board, player_turn = load_game()
            if board is None or player_turn is None:
                print("Failed to load saved game. Starting new game.\n")
                board = ['-'] * 9
                player_turn = 1
            else:
                print("Saved game loaded!\n")
        else:
            board = ['-'] * 9
            player_turn = 1
    else:
        board = ['-'] * 9
        player_turn = 1

    player_marks = {1: 'X', 2: 'O'}

    while True:
        clear_screen()
        print_welcome()
        print_board(board)

        move = get_player_move(board, player_turn)
        if move == 'save':
            save_game(board, player_turn)
            input("Press Enter to continue...")
            continue

        board[move] = player_marks[player_turn]

        # Check for win
        if check_win(board, player_marks[player_turn]):
            clear_screen()
            print_board(board)
            print(f"Player {player_turn} ({player_marks[player_turn]}) wins! Congratulations!\n")
            # Remove saved game after win
            if os.path.exists("game_state.txt"):
                os.remove("game_state.txt")
            break

        # Check for draw
        if check_draw(board):
            clear_screen()
            print_board(board)
            print("It's a draw!\n")
            if os.path.exists("game_state.txt"):
                os.remove("game_state.txt")
            break

        # Switch player
        player_turn = 2 if player_turn == 1 else 1

if __name__ == "__main__":
    main()
