# Завдання 5
# Напишіть функцію, яка відображає горизонтальну або вертикальну лінію
def draw_line(length, symbol, is_horizontal):
    if is_horizontal:
        print(symbol * length)
    else:
        for _ in range(length):
            print(symbol)


draw_line(7, "*", True)
draw_line(5, "|", False)
