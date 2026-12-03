# Завдання 2
bad_passwords = [
    "1234 5678 9012 3456",  # ОК
    " 4444-3333-2222-1111",  # OK
    "abcd efgh ijkl mnop",  # wrong
    "000011112222333",  # wrong(15 цифр)
    "9999-8888-7777-6666",  # OK
    "1111 2222 3333 4444 extra",  # wrong(є літери)
    "5555-6666-7777-8888",  # OK
]

hidden_passwords = []

for card in bad_passwords:
    clean_card = card.replace(" ", "").replace("-", "")
    if clean_card.isdigit() and len(clean_card) == 16:
        masked = clean_card[:4] + "********" + clean_card[-4:]
        hidden_passwords.append(masked)

print(hidden_passwords)
