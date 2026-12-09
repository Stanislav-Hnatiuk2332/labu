import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

# Завантажуємо токен із .env (файл .env додано в .gitignore)
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError(
        "Не знайдено BOT_TOKEN! Створи файл .env на основі .env.example "
        "та вкажи свій токен від @BotFather."
    )

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "👋 Привіт! Я ехо-бот (Лаба 7).\n"
        "Напиши мені будь-що — і я повторю твоє повідомлення!"
    )


@dp.message()
async def echo_handler(message: Message) -> None:
    """Повторює будь-яке надіслане повідомлення (текст, фото, стікери тощо)."""
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Не можу повторити цей тип повідомлення 😅")


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=BOT_TOKEN)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
