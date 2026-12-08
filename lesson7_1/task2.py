# Завдання 2
# Напишіть функцію, яка розраховує вартість доставки
def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80
    return result


delivery = calculate_delivery(1500)
print(delivery)
