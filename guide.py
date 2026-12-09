from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from keyboards import guide_inline_kb

router = Router(name="guide")

GUIDE_TEXTS: dict[str, str] = {
    "weapons": (
        "🔫 <b>Зброя на LastFront</b>\n\n"
        "На сервері доступний кастомний вогнестріл: пістолети, штурмові та снайперські "
        "гвинтівки, кулемети й гранатомети.\n\n"
        "💡 <i>Порада:</i> на старті не біжи одразу за топ-снайперкою — "
        "візьми простий автомат і запас патронів, так шансів вижити набагато більше."
    ),
    "vehicles": (
        "🪖 <b>Військова техніка</b>\n\n"
        "У грі є танки, бронемашини, гелікоптери, артилерія та розвідувальні БПЛА.\n\n"
        "💡 <i>Порада:</i> техніка жре ресурси і легко стає ціллю для гранатометів, "
        "тому виїжджай краще з прикриттям піхоти з клану."
    ),
    "clans": (
        "⚔️ <b>Клани та війни</b>\n\n"
        "Гравці об'єднуються в клани, обирають сторону конфлікту, будують бази "
        "та воюють за території на великій карті.\n\n"
        "💡 <i>Порада:</i> соло грати важкувато — заходь у Discord сервера "
        "і знайди собі нормальний сквад, удвох-утрьох фармити й рейдити в рази веселіше."
    ),
    "tips": (
        "💡 <b>Короткі поради новачкам</b>\n\n"
        "• Прив'яжи Telegram або Discord у профілі на <code>lastfront.vip/profile</code> та увімкни 2FA — "
        "акаунт буде в безпеці.\n"
        "• Виділи в лаунчері хоча б 4–6 GB оперативки, щоб не лагало в замісах.\n"
        "• Перевір мікрофон для голосового чату — у бою голосом інфу давати набагато швидше.\n"
        "• Не носи весь лут на собі, ховай запасний екіп на базі."
    ),
}


@router.message(Command("guide"))
@router.message(F.text == "🔫 Довідник гравця")
async def open_guide(message: Message) -> None:
    await message.answer(
        "📖 <b>Довідник гравця LastFront</b>\n\n"
        "Обери категорію, щоб почитати короткий гайд 👇",
        reply_markup=guide_inline_kb(),
    )


@router.callback_query(F.data.startswith("guide:"))
async def guide_callback(callback: CallbackQuery) -> None:
    if not callback.data or not callback.message:
        return

    topic = callback.data.split(":", maxsplit=1)[1]
    text = GUIDE_TEXTS.get(topic, "Розділ не знайдено.")

    try:
        await callback.message.edit_text(text, reply_markup=guide_inline_kb())
    except TelegramBadRequest:
        # Користувач натиснув ту саму кнопку повторно — просто ігноруємо
        pass

    await callback.answer()
