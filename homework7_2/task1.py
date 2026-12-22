# Завдання 1
# Напишіть програму менеджера витрат
def show_options() -> None:
    """Показує меню опцій програми"""
    print("\nОберіть дію:")
    print("1. Показати всі витрати")
    print("2. Додати нову витрату")
    print("3. Показати найбільшу витрату")
    print("4. Показати відсоток витрат, більших за певне число")
    print("5. Вихід")


def get_positive_number() -> float:
    """Отримує від користувача додатне число"""
    while True:
        number = float(input("Введіть суму витрати: "))
        if number > 0:
            return number
        else:
            print("Введіть число більше за 0.")


def show_expenses(expenses: list[float]) -> None:
    """Показує список витрат"""
    print(expenses)


def add_expense(expenses: list[float]) -> None:
    """Додає нову витрату."""
    amount = get_positive_number()
    expenses.append(amount)


def show_max_expense(expenses: list[float]) -> None:
    if expenses:
        print(max(expenses))
    else:
        print("Список порожній")


def show_percent_above(expenses: list[float]) -> None:
    if not expenses:
        print("Список порожній")
        return

    limit = get_positive_number()
    big = []
    for x in expenses:
        if x > limit:
            big.append(x)

    percent = len(big) / len(expenses) * 100
    print(f"{percent}%")


def main() -> None:
    """Головна функція програми"""
    expenses = []

    while True:
        show_options()
        choice = input("Ваш вибір: ")

        if choice == "1":
            show_expenses(expenses)
        elif choice == "2":
            add_expense(expenses)
        elif choice == "3":
            show_max_expense(expenses)
        elif choice == "4":
            show_percent_above(expenses)
        elif choice == "5":
            print("До побачення")
            break
        else:
            print("Невірний вибір. Введіть число від 1 до 5.")


main()
