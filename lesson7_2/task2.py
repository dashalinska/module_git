# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які починаються на певну літеру
def find_names(names, letter):
    correct_names = []

    for name in names:
        if name[0].lower() == letter.lower():
            correct_names.append(name)

    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
filtered_names = find_names(names, "а")

print(filtered_names)
