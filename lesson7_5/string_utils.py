# Завдання 1
def remove_punctuation(text):
    punctuation = ",.?!;:"
    result = ""

    for char in text:
        if char not in punctuation:
            result += char

    return result


def count_vowels(text):
    vowels = "аеєиіїоуюяАЕЄИІЇОУЮЯaeiouAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count += 1

    return count


def is_palindrome(text):
    text = remove_punctuation(text)
    text = text.replace(" ", "")
    text = text.lower()
    return text == text[::-1]


if __name__ == "__main__":
    func_name = input("Введіть назву функції: ").strip()
    user_text = input("Введіть рядок: ")

    if func_name == "remove_punctuation":
        print("Результат:", remove_punctuation(user_text))
    elif func_name == "count_vowels":
        print("Результат:", count_vowels(user_text))
    elif func_name == "is_palindrome":
        print("Результат:", is_palindrome(user_text))
    else:
        print("Невідома назва")
