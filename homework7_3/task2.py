# Завдання 2
# Напишіть функцію, яка отримує два числа як
# параметри та тип операції, що з ними можна зробити:
def calculate(a, b, operation="add"):
    if operation == "add":
        return a + b
    elif operation == "diff":
        return a - b
    elif operation == "mult":
        return a * b
    else:
        print("Помилка")
        return None


print(calculate(5, 3))
print(calculate(5, 3, "diff"))
print(calculate(5, 3, "mult"))
