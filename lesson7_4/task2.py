# П'ятнашки
import random

BOARD_SIZE = 4
EMPTY = 0


def create_board() -> list[list[int]]:
    """Створює перемішане ігрове поле 4x4."""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, EMPTY]
    random.shuffle(numbers)

    board = [
        numbers[0:4],
        numbers[4:8],
        numbers[8:12],
        numbers[12:16],
    ]
    return board


def find_position(board, number):
    """Шукає рядок і стовпець числа на полі."""
    for row in range(4):
        for col in range(4):
            if board[row][col] == number:
                return row, col


def move_tile(board, number):
    """Міняє місцями число і порожню клітинку, якщо вони сусіди."""
    r1, c1 = find_position(board, number)
    r2, c2 = find_position(board, EMPTY)
    same_row = r1 == r2 and c1 == c2 + 1 or c1 == c2 - 1
    same_col = c1 == c2 and r1 == r2 + 1 or r1 == r2 - 1

    if same_row or same_col:
        board[r1][c1] = EMPTY
        board[r2][c2] = number


def is_solved(board: list[list[int]]) -> bool:
    """Перевіряє, чи складені всі числа по порядку."""
    win_board = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, EMPTY],
    ]
    return board == win_board


def main() -> None:
    """Головна функція гри «П'ятнашки»."""
    board = create_board()

    while True:
        create_board(board)

        if is_solved(board):
            print("Вітаємо")
            break

        move = input("Введіть число або 0 для виходу: ")
        if move == "0":
            print("Гру завершено")
            break

        if move.isdigit():
            move_tile(board, int(move))
        else:
            print("Введіть число")


main()
