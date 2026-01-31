"""
Noughts and Crosses (Tic-Tac-Toe)
Student Name: Airon Debb Pandey
Student ID: 2595242
"""

import random
import json
import os


def draw_board(board):
    # Prints the current board on screen
    print("      -----------")
    for row in board:
        print(f"      | {row[0]} | {row[1]} | {row[2]} |")
        print("      -----------")


def welcome(board):
    # Welcome message shown at the start of the program
    """

    Displays Welcome Message and Board Layout

    """
    print("Welcome to the Impossible Noughts and Crosses game!")
    print("This is how the board positions are arranged:")
    draw_board(board)


def initialise_board(board):
    # Clears the board before starting a new game
    """
    
    Resets the board 

    """
    for r in range(3):
        for c in range(3):
            board[r][c] = ' '
    return board


def get_player_move(board):
    """
    Asks the user to select a valid square(1-9)

    returns row and column
    """
    while True:
        move = input("Enter your move (1-9): ")

        if not move.isdigit():
            print("Please enter a number.")
            continue

        move = int(move)
        if move < 1 or move > 9:
            print("That number is out of range.")
            continue

        row = (move - 1) // 3
        col = (move - 1) % 3

        if board[row][col] != ' ':
            print("That square is already taken.")
            continue

        return row, col


def choose_computer_move(board):
    """
    Chooses the best move for computer

    """
    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                board[r][c] = 'O'
                if check_for_win(board, 'O'):
                    board[r][c] = ' '
                    return r, c
                board[r][c] = ' '

    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                board[r][c] = 'X'
                if check_for_win(board, 'X'):
                    board[r][c] = ' '
                    return r, c
                board[r][c] = ' '

    if board[1][1] == ' ':
        return 1, 1

    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    for r, c in corners:
        if board[r][c] == ' ':
            return r, c

    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                return r, c


def check_for_win(board, mark):
    """
    Return True If If the given mark has won
    """
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == mark:
            return True
        if board[0][i] == board[1][i] == board[2][i] == mark:
            return True

    if board[0][0] == board[1][1] == board[2][2] == mark:
        return True
    if board[0][2] == board[1][1] == board[2][0] == mark:
        return True

    return False


def check_for_draw(board):
    # If there are no empty spaces left, it's a draw
    """
    Return True if the board is filled
    """
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True


def play_game(board):
    """
    Play a full game
    Returns Result
    1 = Player Wins
    0 = Draw
    -1 = Computer Wins
    """
    # Runs one full game and returns the result
    initialise_board(board)
    draw_board(board)

    while True:
        print("\nYour turn (X)")
        r, c = get_player_move(board)
        board[r][c] = 'X'
        draw_board(board)

        if check_for_win(board, 'X'):
            print("You win!")
            return 1

        if check_for_draw(board):
            print("It's a draw.")
            return 0

        print("\nComputer's turn (O)")
        r, c = choose_computer_move(board)
        board[r][c] = 'O'
        draw_board(board)

        if check_for_win(board, 'O'):
            print("Computer wins.")
            return -1

        if check_for_draw(board):
            print("It's a draw.")
            return 0


def menu():
    # Displays menu options
    """
    Displays Menu and Returns Valid choice

    """
    print("1 - Play the game")
    print("2 - Save score")
    print("3 - View leaderboard")
    print("q - Quit")

    while True:
        choice = input("Choose an option: ").lower()
        if choice in ('1', '2', '3', 'q'):
            return choice
        print("Please enter a valid option.")


def load_scores():
    """
    Loads the score from the file leaderboard.txt
    """
    # Loads saved scores from file
    if not os.path.exists("leaderboard.txt"):
        return {}

    try:
        with open("leaderboard.txt", "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return {}


def save_score(score):
    """
    Asks the player if they want to save/update the score.
    """
    # Saves the player's score
    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    scores = load_scores()
    scores[name] = scores.get(name, 0) + score

    with open("leaderboard.txt", "w", encoding="utf-8") as file:
        json.dump(scores, file)

    print("Score saved successfully.")


def display_leaderboard(leaders):
    """
    Displays leaderboard scores by sorting them from
    highest score to lowest.
    """
    # Displays leaderboard scores
    if not leaders:
        print("No scores available yet.")
    else:
        for name, score in sorted(leaders.items(), key=lambda x: x[1], reverse=True):
            print(f"{name:<15}{score}")
