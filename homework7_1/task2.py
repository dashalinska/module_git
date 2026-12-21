# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі або заповнений квадрат.
def draw_square(size: int, symbol: str, is_full: bool) -> None:
    """Малює заповнений або порожній (лише межі) квадрат."""
    if is_full:
        for i in range(size):
            print(size * symbol)
    else:
        print(size * symbol)
        middle = size - 2
        spaces = " " * middle
        for i in range(middle):
            print(symbol + spaces + symbol)
        print(size * symbol)


draw_square(4, "*", True)
print()
draw_square(4, "*", False)
