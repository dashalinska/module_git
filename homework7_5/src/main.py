from config import EMPTY, PLAYER_X, PLAYER_O
from utils import create_board, print_board


def make_move(board: list[list[str]]) -> None:
    """Запитує координати та символ і вносить хід у поле."""
    while True:
        row = int(input("Введіть номер рядка (0-2): "))
        col = int(input("Введіть номер стовпця (0-2): "))

        if board[row][col] != EMPTY:
            print("Ця клітинка вже зайнята")
        else:
            symbol = input(f"Введіть символ ({PLAYER_X} або {PLAYER_O}): ").upper()
            board[row][col] = symbol
            break


def check_winner(board: list[list[str]]) -> str:
    """Перевіряє, чи хтось виграв. Повертає 'X', '0' або ''."""
    top_left = board[0][0]
    center = board[1][1]
    bottom_right = board[2][2]

    for row in board:
        if row[0] == row[1] == row[2] and row[0] != EMPTY:
            return row[0]

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != EMPTY:
            return board[0][col]

    if top_left == center == bottom_right and top_left != EMPTY:
        return top_left

    top_right = board[0][2]
    bottom_left = board[2][0]

    if top_right == center == bottom_left and top_right != EMPTY:
        return top_right

    return ""


def is_draw(board: list[list[str]]) -> bool:
    """Перевіряє, чи закінчилися вільні клітинки на полі (нічия)."""
    for row in board:
        if EMPTY in row:
            return False
    return True


def main() -> None:
    """Головна функція, яка запускає гру 'Хрестики-нулики'."""
    board = create_board()

    while True:
        print_board(board)
        make_move(board)
        winner = check_winner(board)
        if winner != "":
            print_board(board)
            print(f"Переміг гравець {winner}")
            break

        if is_draw(board):
            print_board(board)
            print("Нічия")
            break


main()
