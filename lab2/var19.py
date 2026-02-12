import re
import requests

WINDOWS_PATH_REGEX = re.compile(
    r'^[A-Z]:\\(?:[^\\/:*?"<>|\r\n]+\\)*[^\\/:*?"<>|\r\n]+$',
    re.MULTILINE
)

def is_valid_windows_path(path: str) -> bool:
    return bool(WINDOWS_PATH_REGEX.match(path))


def search_in_text(text: str):
    return WINDOWS_PATH_REGEX.findall(text)


def search_in_file(filepath: str):
    with open(filepath, encoding="utf-8") as f:
        return search_in_text(f.read())

def main():
    while True:
        print("\nВыберите действие:")
        print("1 — Проверка одного пути")
        print("2 — Поиск путей в txt файле")
        print("0 — Выход")

        choice = input("Ваш выбор: ")

        if choice == "1":
            path = input("Введите полный путь Windows: ")
            if is_valid_windows_path(path):
                print("Путь корректен")
            else:
                print("Путь некорректен")

        elif choice == "2":
            filename = input("Введите имя txt файла: ")
            try:
                results = search_in_file(filename)
                if results:
                    print("Найденные пути:")
                    for r in results:
                        print(r)
                else:
                    print("Пути не найдены")
            except FileNotFoundError:
                print("Файл не найден")

        elif choice == "0":
            print("Выход")
            break

        else:
            print("Некорректный выбор")


if __name__ == "__main__":
    main()
