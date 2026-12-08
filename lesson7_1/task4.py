# Завдання 4
# Використовуючи функції з завдання 2 та завдання 3, напишіть таку програму
# Користувач вводить вартість замовлення(якщо число від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати
def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80
    return result


def get_positive_number(prompt):
    while True:
        number = int(input(prompt))
        if number > 0:
            return number


price = get_positive_number("Введіть вартість замолення: ")
delivery = calculate_delivery(price)
total = price = delivery
print("Ціна доставки:", delivery)
print("Загальна ціна:", total)
