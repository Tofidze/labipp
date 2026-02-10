import re
import requests

WINDOWS_PATH_REGEX = re.compile(
    r'^[A-Z]:\\(?:[^\\/:*?"<>|\r\n]+\\)*[^\\/:*?"<>|\r\n]+$'
)

def is_valid_windows_path(path: str) -> bool:
    return bool(WINDOWS_PATH_REGEX.match(path))


def search_in_text(text: str):
    return WINDOWS_PATH_REGEX.findall(text)


def search_in_file(filepath: str):
    with open(filepath, encoding="utf-8") as f:
        return search_in_text(f.read())

if __name__ == "__main__":
    path = input("Введите полный путь Windows: ")
    if is_valid_windows_path(path):
        print("Путь корректен")
    else:
        print("Путь некорректен")

