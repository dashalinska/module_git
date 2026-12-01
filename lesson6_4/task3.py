# Завдання 3
# Виправіть помилку в коді
products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

product = input("Введіть назву товару: ")

if product in products:
    index = products.index(product)
    price = prices[index]
    print(f"Ціна товару {product}: {price} грн")
else:
    print("Такого товару немає в списку.")
