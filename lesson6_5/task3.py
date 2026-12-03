# Завдання 3
names = []
surnames = []
ages = []
specialties = []
grades = []

while True:
    print("1. додати нового студента")
    print("2. переглянути всіх студентів")
    print("3. знайти студента за прізвищем")
    print("4. додати оцінку студенту")
    print("5. показати середній бал студента")
    print("6. видалити студента")
    print("7. вихід")

    choice = input("Оберіть дію: ")

    if choice == "1":
        name = input("Введіть ім'я: ")
        surname = input("Введіть прізвище: ")
        age = int(input("Введіть вік: "))
        specialty = input("Введіть спеціальність: ")
        names.append(name)
        surnames.append(surname)
        ages.append(age)
        specialties.append(specialty)
        grades.append([])

    elif choice == "2":
        if len(names) == 0:
            print("Список порожній")
        else:
            for i in range(len(names)):
                print(
                    f"{i + 1}. {names[i]} {surnames[i]}, {ages[i]}, {specialties[i]}, {grades[i]}"
                )

    elif choice == "3":
        surname = input("Введіть прізвище для пошуку: ")
        for i in range(len(surnames)):
            if surnames[i] == surname:
                print(
                    f"{names[i]} {surnames[i]}, {ages[i]}, {specialties[i]}, {grades[i]}"
                )

    elif choice == "4":
        surname = input("Введіть прізвище студента: ")
        for i in range(len(surnames)):
            if surnames[i] == surname:
                grade = int(input("Введіть оцінку: "))
                grades[i].append(grade)

    elif choice == "5":
        surname = input("Введіть прізвище студента: ")
        for i in range(len(surnames)):
            if surnames[i] == surname:
                if len(grades[i]) > 0:
                    avg = sum(grades[i]) / len(grades[i])
                    print(f"Середній бал: {avg}")

    elif choice == "6":
        surname = input("Введіть прізвище студента для видалення: ")
        for i in range(len(surnames)):
            if surnames[i] == surname:
                names.pop(i)
                surnames.pop(i)
                ages.pop(i)
                specialties.pop(i)
                grades.pop(i)
                print("Студента видалено")
                break

    elif choice == "7":
        break
