from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


def main_menu_kb() -> ReplyKeyboardMarkup:
    """Головне меню бота."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🌐 Про сервер"),
                KeyboardButton(text="🚀 Лаунчер"),
            ],
            [
                KeyboardButton(text="🔫 Довідник гравця"),
                KeyboardButton(text="📜 Правила"),
            ],
            [
                KeyboardButton(text="❓ FAQ / Підтримка"),
                KeyboardButton(text="🔗 Посилання"),
            ],
        ],
        resize_keyboard=True,
        input_field_placeholder="Обери розділ у меню 👇",
    )


def links_inline_kb() -> InlineKeyboardMarkup:
    """Інлайн-кнопки з офіційними посиланнями LastFront."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Сайт lastfront.vip", url="https://lastfront.vip/")],
            [InlineKeyboardButton(text="🛒 Магазин", url="https://lastfront.vip/shop")],
            [InlineKeyboardButton(text="📜 Правила на сайті", url="https://lastfront.vip/rules")],
            [
                InlineKeyboardButton(text="📢 Telegram", url="https://t.me/mcLastFront"),
                InlineKeyboardButton(text="💬 Discord", url="https://discord.gg/FsQUAaQCxy"),
            ],
        ]
    )


def guide_inline_kb() -> InlineKeyboardMarkup:
    """Інлайн-меню довідника гравця."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🔫 Зброя", callback_data="guide:weapons"),
                InlineKeyboardButton(text="🪖 Техніка", callback_data="guide:vehicles"),
            ],
            [
                InlineKeyboardButton(text="⚔️ Клани", callback_data="guide:clans"),
                InlineKeyboardButton(text="💡 Поради новачкам", callback_data="guide:tips"),
            ],
        ]
    )


def support_inline_kb() -> InlineKeyboardMarkup:
    """Кнопки для розділу підтримки."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🎧 Написати в підтримку", url="https://t.me/LastFrontSupport_bot")],
            [InlineKeyboardButton(text="📝 Форум / Апеляції", url="https://lastfront.vip/forum")],
        ]
    )
