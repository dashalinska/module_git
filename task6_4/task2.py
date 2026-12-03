# Завдання 2
words = input("Введіть слова через пробіл: ")
words = words.split()
emails = []

for word in words:
    email = word + "@gmail.com"
    emails.append(email)

for email in emails:
    print(email)
