# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді після чого показується статистика:
# скільки літер правильні і стоять в правильному місці
# скільки літер правильні, але стоять в неправильному місці

import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибір випадково слова зі списку
secret_word = random.choice(words)

while True:
    guess = input("Введіть слово з 5 літер або END для виходу: ")

    if guess == "END":
        print(f"Ви завершили гру. Загадане слово було: {secret_word}")
        break

    if guess == secret_word:
        print("Ви вгадали слово")
        break

    correct_place = 0
    wrong_place = 0

    for i in range(len(secret_word)):
        if guess[i] == secret_word[i]:
            correct_place += 1
        elif guess[i] in secret_word:
            wrong_place += 1

    print(f"На правильному місці: {correct_place}")
    print(f"Є в слові, але не на своєму місці: {wrong_place}")
