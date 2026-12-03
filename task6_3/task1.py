# Завдання 1
# Ви з другом йдете до магазину за покупками. Кожен із
# вас має власний список товарів, які потрібно придбати.
# Деякі товари можуть повторюватися в обох списках.
my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

all_items = my_list + friend_list

unique_items = []
for item in all_items:
    if item not in unique_items:
        unique_items.append(item)

common_items = []
for item in my_list:
    if item in friend_list:
        common_items.append(item)

only_my_items = []
for item in my_list:
    if item not in friend_list:
        only_my_items.append(item)

print("Усі товари:", all_items)
print("Унікальні товари:", unique_items)
print("Спільні товари:", common_items)
print("Тільки мої товари:", only_my_items)
