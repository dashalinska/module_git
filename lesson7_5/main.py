from string_utils import remove_punctuation, count_vowels, is_palindrome


def analyse_text(text):
    clean_text = remove_punctuation(text)
    vowels_count = count_vowels(clean_text)
    palindrome_status = is_palindrome(clean_text)
    print(f"Текст без пунктуації: {clean_text}")
    print(f"Кількість голосних: {vowels_count}")
    if palindrome_status:
        print("Паліндром: Так")
    else:
        print("Паліндром: Ні")


if __name__ == "__main__":
    text = input("Введіть текст")
    analyse_text(text)
