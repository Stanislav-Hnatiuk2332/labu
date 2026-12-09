from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards import main_menu_kb, support_inline_kb

router = Router(name="support")


@router.message(Command("support"))
@router.message(F.text == "❓ FAQ / Підтримка")
async def faq_and_support(message: Message) -> None:
    await message.answer(
        "❓ <b>Часті питання (FAQ)</b>\n\n"
        "<b>• Не запускається лаунчер — що робити?</b>\n"
        "Перевір, чи вистачає 6 GB ОЗП і чи не блокує антивірус файли лаунчера.\n\n"
        "<b>• Забув пароль від акаунту?</b>\n"
        "Відновити доступ можна через пошту на https://lastfront.vip/forgot\n\n"
        "<b>• Отримав бан і хочеш оскаржити?</b>\n"
        "Подай апеляцію на форумі або напиши в офіційного бота підтримки 👇",
        reply_markup=support_inline_kb(),
    )


@router.message()
async def fallback_message(message: Message) -> None:
    """Обробляє будь-який невідомий текст, щоб бот не мовчав."""
    await message.answer(
        "🤔 Не зовсім зрозумів цю команду.\n"
        "Користуйся кнопками меню нижче або напиши /help 👇",
        reply_markup=main_menu_kb(),
    )
