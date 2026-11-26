import os
import secrets


def init_env():
    env_path = ".env"

    if os.path.exists(env_path):
        print(f"Файл {env_path} уже существует. Ничего не меняем.")
        return

    # Генерируем ключ
    secret_key = secrets.token_hex(32)

    # Собираем все настройки
    env_content = f"""DATABASE_URL=sqlite:///./blog.db
SECRET_KEY={secret_key}
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
"""

    with open(env_path, "w", encoding="utf-8") as f:
        f.write(env_content)

    print(f"Файл {env_path} успешно создан!")
    print("Ваш уникальный SECRET_KEY сгенерирован и сохранен.")


if __name__ == "__main__":
    init_env()