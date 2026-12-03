# Завдання 1
# Є список з іменами. Видаліть лишні пробіли і переведіть їх у формат “Прізвище Ім’я”
bad_names = [
    " іванов пЕТРО",
    "сидорЕНКО марія ",
    " Коваленко    АНДРІЙ",
    " мИХАЙЛЕНКО оЛЕНА   ",
]

corrected_names = []
for name in bad_names:
    clean_name = " ".join(name.split())
    clean_name = clean_name.title()
    corrected_names.append(clean_name)

print(corrected_names)
