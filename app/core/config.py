import os
import sys
from pathlib import Path

# 1. Определяем АБСОЛЮТНЫЙ путь к корню проекта.
# config.py лежит в app/core/, поэтому поднимаемся на 2 уровня вверх.
BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_path = BASE_DIR / ".env"

# 2. Читаем файл, если он существует
if env_path.exists():
    with open(env_path, "r", encoding="utf-8-sig") as f: # utf-8-sig убирает невидимый BOM
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                # .strip() на всякий случай убирает пробелы вокруг ключа и значения
                os.environ[key.strip()] = value.strip()

# 3. Получаем переменные
DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")

# 4. Проверяем и выводим подробную ошибку, если чего-то нет
if not DATABASE_URL:
    print("\nОШИБКА: Переменная DATABASE_URL не задана.")
    print(f"Программа искала файл .env по пути: {env_path}")
    print(f"Существует ли файл по этому пути? {env_path.exists()}")
    print("Проверьте, что в файле .env написано ровно: DATABASE_URL=sqlite:///./blog.db (без пробелов).\n")
    sys.exit(1)

if not SECRET_KEY:
    print("\nОШИБКА: Переменная SECRET_KEY не задана.")
    print(f"Программа искала файл .env по пути: {env_path}")
    sys.exit(1)

# Эти настройки не секретные, их можно оставить так
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

print("Конфигурация успешно загружена.") # Чтобы вы видели, что всё ок