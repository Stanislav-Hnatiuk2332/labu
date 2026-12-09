import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import BOT_TOKEN
from routers import all_routers


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    # Підключаємо всі роутери, розбиті за логікою по окремих файлах
    dp.include_routers(*all_routers)

    await bot.delete_webhook(drop_pending_updates=True)
    logging.info("Бот LastFront запущено!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
