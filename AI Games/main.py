import random
from colorama import init, Fore, Style
init(autoreset=True)

# =========================================
# CONSTANTS
# =========================================
win_conditions = [
    (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)
]

def display_board(board):
    print()

    def colored(cell):
        if cell == 'X':
            return Fore.RED + cell + Style.RESET_ALL
        elif cell == 'O':
            return Fore.BLUE + cell + Style.RESET_ALL
        else:
            return Fore.YELLOW + cell + Style.RESET_ALL

    print(' ' + colored(board[0]) + ' | ' + colored(board[1]) + ' | ' + colored(board[2]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + colored(board[3]) + ' | ' + colored(board[4]) + ' | ' + colored(board[5]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + colored(board[6]) + ' | ' + colored(board[7]) + ' | ' + colored(board[8]))
    print()

def player_choice():
    symbol = ''
    while symbol not in ['X', 'O']:
        symbol = input(Fore.GREEN + "Do you want to be X or O? " + Style.RESET_ALL).strip().upper()
    return ('X', 'O') if symbol == 'X' else ('O', 'X')

# ==========================================================
# player_move
# ==========================================================
def player_move(board, symbol):

    while True:
        move = input(Fore.GREEN + "Choose a position (1-9): " + Style.RESET_ALL)

        if move.isdigit():
            pos = int(move) - 1

            if pos in range(9) and board[pos] not in ['X','O']:
                board[pos] = symbol
                break
            else:
                print("Spot already taken.")
        else:
            print("Invalid input. Enter number 1-9.")

# ==========================================================
# ai_move
# ==========================================================
def ai_move(board, ai_symbol, player_symbol):

    # Try to win
    for i in range(9):
        if board[i] not in ['X','O']:
            copy = board[:]
            copy[i] = ai_symbol
            if check_win(copy, ai_symbol):
                board[i] = ai_symbol
                return

    # Try to block player
    for i in range(9):
        if board[i] not in ['X','O']:
            copy = board[:]
            copy[i] = player_symbol
            if check_win(copy, player_symbol):
                board[i] = ai_symbol
                return

    # Otherwise random move
    empty = [i for i in range(9) if board[i] not in ['X','O']]
    move = random.choice(empty)
    board[move] = ai_symbol

# ==========================================================
# check_win
# ==========================================================
def check_win(board, symbol):

    for combo in win_conditions:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == symbol:
            return True

    return False

# ==========================================================
# check_full
# ==========================================================
def check_full(board):

    for cell in board:
        if cell not in ['X','O']:
            return False

    return True

# ==========================================================
# MAIN GAME
# ==========================================================
def tic_tac_toe():

    print("Welcome to Tic-Tac-Toe!")

    name = input(Fore.GREEN + "Enter your name: " + Style.RESET_ALL).strip()
    if name == "":
        name = "Player"

    while True:

        board = [str(i) for i in range(1,10)]

        player_symbol, ai_symbol = player_choice()

        turn = "Player"

        while True:

            display_board(board)

            if turn == "Player":

                player_move(board, player_symbol)

                if check_win(board, player_symbol):
                    display_board(board)
                    print(Fore.GREEN + f"{name} wins!")
                    break

                if check_full(board):
                    display_board(board)
                    print(Fore.YELLOW + "It's a tie!")
                    break

                turn = "AI"

            else:

                ai_move(board, ai_symbol, player_symbol)

                if check_win(board, ai_symbol):
                    display_board(board)
                    print(Fore.RED + "AI wins!")
                    break

                if check_full(board):
                    display_board(board)
                    print(Fore.YELLOW + "It's a tie!")
                    break

                turn = "Player"

        again = input("Play again? (yes/no): ").lower()

        if again != "yes":
            print("Thanks for playing!")
            return

if __name__ == "__main__":
    tic_tac_toe()