# Завдання 4
# Напишіть програму для плейлисту
import random


def show_options():
    print("1. Показати плейлист")
    print("2. Додати пісню")
    print("3. Видалити пісню")
    print("4. Знайти пісню")
    print("5. Перемішати плейлист")
    print("6. Вихід")


def show_playlist(playlist):
    if not playlist:
        print("Плейлист порожній")
    else:
        for song in playlist:
            print(f"    {song}")


def get_song():
    return input("Введіть назву пісні: ").strip().lower()


def add_song(playlist, song):
    if song in playlist:
        print("Ця пісня вже є в плейлісті")
    else:
        playlist.append(song)
        print("Пісню додано")


def remove_song(playlist, song):
    if song in playlist:
        playlist.remove(song)
        print("Пісню видалено")
    else:
        print("Такої пісні немає")


def find_songs(playlist, part):
    found = []
    for song in playlist:
        if part in song:
            found.append(song)
    show_playlist(found)


def shuffle_playlist(playlist):
    """Перемішує плейлист на місці."""
    random.shuffle(playlist)
    print("Плейлист перемішано")


playlist = []

while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()
    if choice == "1":
        show_playlist(playlist)
    elif choice == "2":
        song = get_song()
        add_song(playlist, song)
    elif choice == "3":
        song = get_song()
        remove_song(playlist, song)
    elif choice == "4":
        part = input("Введіть частину назви: ").strip().lower()
        find_songs(playlist, part)
    elif choice == "5":
        shuffle_playlist(playlist)
    elif choice == "6":
        print("Вихід з програми")
        break
    else:
        print("Невірна опція")
