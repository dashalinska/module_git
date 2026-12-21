# Хрестики Нулики
def create_board() -> list[list[str]]:
    """Створює та повертає порожнє ігрове поле 3x3."""
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "],
    ]


def print_board(board: list[list[str]]) -> None:
    """Виводить ігрове поле 3x3 у зручному для читання форматі."""
    for row in board:
        print(row[0], "|", row[1], "|", row[2])
        print("-" * 9)


def make_move(board: list[list[str]]) -> None:
    """Запитує координати та символ і вносить хід у поле."""
    while True:
        row = int(input("Введіть номер рядка (0-2): "))
        col = int(input("Введіть номер стовпця (0-2): "))

        if board[row][col] != " ":
            print("Ця клітинка вже зайнята")
        else:
            symbol = input("Введіть символ (X або O): ").upper()
            board[row][col] = symbol
            break


def check_winner(board: list[list[str]]) -> str:
    """Перевіряє, чи хтось виграв. Повертає 'X', 'O' або ''."""
    top_left = board[0][0]
    center = board[1][1]
    bottom_right = board[2][2]

    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return board[0][col]

    if top_left == center == bottom_right and top_left != " ":
        return top_left

    top_right = board[0][2]
    bottom_left = board[2][0]

    if top_right == center == bottom_left and top_right != " ":
        return top_right

    return ""


def is_draw(board: list[list[str]]) -> bool:
    """Перевіряє, чи закінчилися вільні клітинки на полі (нічия)."""
    for row in board:
        if " " in row:
            return False
    return True


def main() -> None:
    """Головна функція, яка запускає гру 'Хрестики-нулики'."""
    board = create_board()

    while True:
        print_board(board)
        make_move(board)
        winner = check_winner(board)
        if winner != " ":
            print_board(board)
            print(f"Переміг гравець {winner}")
            break

        if is_draw(board):
            print_board(board)
            print("Нічия")
            break


main()
