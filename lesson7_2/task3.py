# Завдання 3
# Напишіть функцію яка видаляє певний елемент зі списку.
def remove_item(items, item_to_remove):
    if item_to_remove in items:
        items.remove(item_to_remove)


products = ["Молоко", "Хліб", "Яйця", "Сир"]
remove_item(products, "Хліб")
print(products)
