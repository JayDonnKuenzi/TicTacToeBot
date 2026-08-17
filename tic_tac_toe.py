import random


def display_board(board):
    print()
    for row in range(3):
        start = row * 3
        print(f" {board[start]} | {board[start + 1]} | {board[start + 2]} ")

        if row < 2:
            print("---+---+---")
    print()


def display_positions():
    print("\nBoard positions:")
    display_board([str(i) for i in range(1, 10)])


def get_available_moves(board):
    """Return indexes of empty cells."""
    return [index for index, cell in enumerate(board) if cell == " "]


def get_winner(board):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]

    for a, b, c in winning_combinations:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]

    return None


def is_board_full(board):
    return " " not in board


def is_terminal(board):
    return get_winner(board) is not None or is_board_full(board)


player_options = ["X","O"]
HUMAN = random.choice(player_options)
AI = "X" if HUMAN == "O" else "O"


search_stats = {
    "nodes_visited": 0,
    "terminal_nodes": 0,
    "max_depth": 0,
}


def reset_search_stats():
    search_stats["nodes_visited"] = 0
    search_stats["terminal_nodes"] = 0
    search_stats["max_depth"] = 0


def evaluate_board(board, depth):
    """Returns a score from the bots perspective."""
    winner = get_winner(board)

    if winner == AI:
        return 10 - depth
    elif winner == HUMAN:
        return depth - 10
    else:
        return 0


def minimax(board, depth, alpha, beta, is_maximizing):
# def minimax(board, depth, is_maximizing):

    search_stats["nodes_visited"] += 1
    search_stats["max_depth"] = max(search_stats["max_depth"], depth)

    if is_terminal(board):
        search_stats["terminal_nodes"] += 1
        return evaluate_board(board, depth)

    if is_maximizing:
        best_score = float("-inf")

        for move in get_available_moves(board):
            board[move] = AI
            score = minimax(board, depth + 1, alpha, beta,False)
            # score = minimax(board, depth + 1, False)
            board[move] = " "

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break

        return best_score

    else:
        best_score = float("inf")

        for move in get_available_moves(board):
            board[move] = HUMAN
            score = minimax(board, depth + 1,  alpha, beta,True)
            # score = minimax(board, depth + 1, True)
            board[move] = " "

            best_score = min(best_score, score)

            beta = min(beta, best_score)
            if beta <= alpha:
                break

        return best_score


def get_best_alpha_beta_move(board):

    reset_search_stats()


    best_score = float("-inf")
    best_move = None
    alpha = float("-inf")
    beta = float("inf")

    for move in get_available_moves(board):
        board[move] = AI
        score = minimax(board, depth=0, alpha=alpha, beta=beta, is_maximizing=False)
        # score = minimax(board, depth=0, is_maximizing=False)
        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

        alpha = max(alpha, best_score)

    print("\n--- Minimax search statistics ---")
    print(f"Best move: {best_move + 1}")
    print(f"Best score: {best_score}")
    print(f"Nodes visited: {search_stats['nodes_visited']:,}")
    print(f"Terminal boards evaluated: {search_stats['terminal_nodes']:,}")
    print(f"Maximum depth searched: {search_stats['max_depth']}")
    print("---------------------------------\n")

    return best_move


def get_player_move(board, player):
    while True:
        try:
            position = int(input(f"Player {player}, choose a position (1-9): "))
            index = position - 1

            if index not in range(9):
                print("Choose a number from 1 through 9.")
            elif board[index] != " ":
                print("That space is already taken.")
            else:
                return index

        except ValueError:
            print("Please enter a whole number from 1 through 9.")


def play_game():
    board = [" "] * 9
    current_player = HUMAN if HUMAN == "X" else AI

    print("Welcome to Tic-Tac-Toe!")
    print(f"You are {HUMAN}. The computer is {AI}.")
    display_positions()

    while not is_terminal(board):
        display_board(board)

        if current_player == HUMAN:
            move = get_player_move(board, current_player)
        else:
            print("Computer is thinking...")
            move = get_best_alpha_beta_move(board)

        board[move] = current_player
        current_player = AI if current_player == HUMAN else HUMAN

    display_board(board)

    winner = get_winner(board)

    if winner == HUMAN:
        print("You win!")
    elif winner == AI:
        print("Computer wins!")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    play_game()