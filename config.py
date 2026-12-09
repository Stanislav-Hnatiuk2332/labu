import os
from dotenv import load_dotenv

# Завантажуємо змінні з файлу .env (сам .env додано в .gitignore)
load_dotenv()

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")

if not BOT_TOKEN:
    raise ValueError(
        "Не знайдено BOT_TOKEN! Створи файл .env на основі .env.example "
        "та вкажи свій токен від @BotFather."
    )
