# Завдання 3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо).
def get_positive_number(prompt):
    while True:
        number = int(input(prompt))
        if number > 0:
            return


age = get_positive_number("Введіть ваш вік: ")
print("Ваш вік:", age)
