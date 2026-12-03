# Завдання 3
answers = [
    "негативно",
    "скоріше негативно",
    "нейтрально",
    "скоріше позитивно",
    "позитивно",
]
counts = [0, 0, 0, 0, 0]

while True:
    answer = input("Введіть відповідь: ")
    if answer == "END":
        break
    if answer in answers:
        idx = answers.index(answer)
        counts[idx] += 1
    else:
        print("Невідомий варіант")

    for i in range(len(answers)):
        print(f"{counts[i]} - {answers[i]}")
