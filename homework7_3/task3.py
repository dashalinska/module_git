# Завдання 3
# Напишіть функцію, яка отримує назву свята та список
# гостей(за замовчуванням порожній).
def invite_guests(holiday, guests=None):
    if not guests:
        print("No guestes")
        return

    for guest in guests:
        print(f"{guest}, you are invited to {holiday}")


invite_guests("Birthday")
invite_guests("New Year", ["Андрій", "Іра", "Дана"])
