# Завдання 1
# Створіть список кольорів [“black”,“yellow”,“blue”]
colors = ["black", "yellow", "blue"]
for color in colors:
    print(color)

for color in colors:
    if color[0] == "b":
        print(color)

for color in colors:
    if len(color) > 5:
        print(color)

colors.extend(["red", "green", "purple"])
for i in range(len(colors)):
    colors[i] = colors[i].upper()
    colors.remove("BLUE")
    colors.sort()

number = 1
for color in colors:
    print(f"{number}, {color}")
    number += 1
