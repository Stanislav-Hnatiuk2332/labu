from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards import links_inline_kb

router = Router(name="server")


@router.message(Command("ip"))
@router.message(F.text == "🌐 Про сервер")
async def server_info(message: Message) -> None:
    await message.answer(
        "🪖 <b>LastFront — військово-політичний Minecraft-сервер</b>\n\n"
        "• <b>Сайт:</b> https://lastfront.vip\n"
        "• <b>IP сервера:</b> <code>mc.lastfront.vip</code>\n"
        "• <b>Тематика:</b> сучасна війна, модова зброя, техніка, клани та захоплення територій.\n"
        "• <b>Голосовий чат:</b> підтримується прямо в грі.\n\n"
        "💡 <i>Підказка:</i> з ванільного майнкрафта зайти не вийде — треба фірмовий лаунчер з сайту.",
        reply_markup=links_inline_kb(),
    )


@router.message(F.text == "🚀 Лаунчер")
async def launcher_info(message: Message) -> None:
    await message.answer(
        "🚀 <b>Як почати грати на LastFront:</b>\n\n"
        "1. Зареєструйся на сайті: https://lastfront.vip/signup\n"
        "2. Зайди в особистий кабінет → вкладка <b>Launcher</b>.\n"
        "3. Завантаж лаунчер (підтримуються <b>Windows, macOS, Linux</b>).\n"
        "4. Увійди під своїм логіном — моди підтягнуться самі.\n\n"
        "💻 <b>Рекомендовані вимоги:</b>\n"
        "• ОС: Windows / macOS / Linux\n"
        "• ОЗП (RAM): від <b>6 GB</b>\n"
        "• Відеокарта: NVIDIA / AMD / Intel",
    )


@router.message(F.text == "📜 Правила")
async def server_rules(message: Message) -> None:
    await message.answer(
        "📜 <b>Коротко про головні правила LastFront:</b>\n\n"
        "1. <b>Без чітів і багоюзу</b> — за сторонній софт одразу прилітає бан (у тому числі по HWID).\n"
        "2. <b>Без твінків для обходу бану</b> — мультиакаунти легко паляться в системі.\n"
        "3. <b>Адекватність у чаті та войсі</b> — без спаму, реклами та жорстких образ.\n"
        "4. <b>Дотримуйся правил кланових воєн</b> — не ламай ігровий процес поза правилами рейду.\n\n"
        "Повний список правил завжди актуальний на сайті:\n"
        "👉 https://lastfront.vip/rules",
    )


@router.message(F.text == "🔗 Посилання")
async def official_links(message: Message) -> None:
    await message.answer(
        "🔗 <b>Офіційні ресурси LastFront:</b>\n"
        "Обирай потрібний розділ нижче 👇",
        reply_markup=links_inline_kb(),
    )
