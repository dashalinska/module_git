from config import EMPTY


def create_board() -> list[list[str]]:
    """Створює та повертає порожнє ігрове поле 3x3."""
    return [
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
    ]


def print_board(board: list[list[str]]) -> None:
    """Виводить ігрове поле 3x3 у зручному для читання форматі."""
    for row in board:
        print(row[0], "|", row[1], "|", row[2])
        print("-" * 9)
