# vЗавдання 4
# На основі попереднього завдання створіть консольну програму магазину.
products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]
counts = [0, 0, 0, 0, 0]

while True:
    print("1 - додати до кошика")
    print("2 - видалити з кошика")
    print("3 - загальна ціна")
    print("4 - очистити кошик")
    print("5 - додати товар у магазин")
    print("6 - вихід")
    choice = int(input("Оберіть дію: "))
    if choice == 1:
        name = input("Введіть назву товару: ")
        if name in products:
            idx = products.index(name)
            counts[idx] += 1
        else:
            print("Товару немає в наявності")
    elif choice == 2:
        name = input("Введіть назву товару: ")
        if name in products:
            idx = products.index(name)
            if counts[idx] > 0:
                counts[idx] -= 1
    elif choice == 3:
        total = 0
        for i in range(len(products)):
            total += prices[i] * counts[i]
        print(f"Загальна ціна: {total} грн")
    elif choice == 4:
        for i in range(len(counts)):
            counts[i] = 0
    elif choice == 5:
        new_product = input("Введіть назву: ")
        new_price = float(input("Введіть ціну"))
        products.append(new_product)
        prices.append(new_price)
        counts.append(0)
    elif choice == 6:
        break
