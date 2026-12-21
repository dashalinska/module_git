# Завдання 3
def show_menu() -> None:
    """Показує меню кав'ярні."""
    print("Меню кав'ярні:")
    print("1. Еспресо – 60 грн")
    print("2. Американо – 75 грн")
    print("3. Капучино – 90 грн")
    print("4. Латте – 100 грн")


def calculate_price(cups: int, coffee_name: str) -> int:
    """Повертає вартість замовлення."""
    name = coffee_name.lower()

    if name == "еспресо":
        return cups * 60
    if name == "американо":
        return cups * 75
    if name == "капучино":
        return cups * 90
    elif name == "латте":
        return cups * 100
    else:
        return 0


def main() -> None:
    """Головна функція програми з меню вибору."""
    while True:
        print("\nОберіть дію:")
        print("1. Показати меню")
        print("2. Замовити каву")
        print("3. Вихід")

        choice = input("Ваш вибір: ")
        if choice == "1":
            show_menu()
        elif choice == "2":
            coffee = input("Введіть назву кави: ")
            cups = int(input("Введіть кількість: "))
            total = calculate_price(cups, coffee)

            if total == 0:
                print("Такого напою немає")
            else:
                print(f"Вартість замовлення: {total} грн")
        elif choice == "3":
            print("До побачення")
            break
        else:
            print("Невірний вибір")


main()
