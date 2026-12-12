
# fetch_profile.py
# Получение профиля пользователя GitHub через HTTP

import json
import socket

from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    """Получает профиль пользователя GitHub."""

    if not isinstance(login, str) or not login.strip():
        raise ValueError("Логин не должен быть пустым")

    url = "https://api.github.com/users/" + quote(
        login.strip(),
        safe=""
    )

    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "python-course-lab11"
        }
    )

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict):
        raise ValueError("Неверная структура ответа")

    if not isinstance(data.get("login"), str):
        raise ValueError("Ответ не содержит корректный login")

    return data


def main():
    try:
        login = input("Введите логин GitHub: ")

        data = fetch_profile(login)

        folder = Path(__file__).resolve().parent
        output = folder / "profile.json"

        with open(output, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print("Профиль успешно получен!")
        print("Логин:", data["login"])
        print("Имя:", data.get("name"))
        print("Профиль сохранен в profile.json")

    except HTTPError as error:
        print(f"Ошибка HTTP: {error.code}")

    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети.")

    except (ValueError, UnicodeError) as error:
        print(f"Ошибка данных: {error}")

    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")


if __name__ == "__main__":
    main()
