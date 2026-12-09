from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from keyboards import main_menu_kb

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    user_name = message.from_user.first_name if message.from_user else "боєць"
    await message.answer(
        f"👋 Привіт, <b>{user_name}</b>!\n\n"
        "Це бот-помічник військово-політичного Minecraft-сервера "
        "<b>LastFront</b> (<code>lastfront.vip</code>).\n\n"
        "Тут можна швидко дізнатися IP, як поставити лаунчер, почитати про зброю, "
        "техніку, правила та знайти контакти підтримки.\n\n"
        "Тисни потрібну кнопку нижче 👇",
        reply_markup=main_menu_kb(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "📌 <b>Доступні команди:</b>\n"
        "/start — головне меню\n"
        "/help — список команд\n"
        "/ip — швидко отримати IP та сайт сервера\n"
        "/guide — відкрити довідник гравця\n"
        "/support — FAQ та підтримка\n\n"
        "Або просто користуйся кнопками внизу 👇",
        reply_markup=main_menu_kb(),
    )
