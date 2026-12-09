# LastFront Helper Bot (Лабораторна робота №8)

Інформаційний Telegram-бот на `aiogram 3` для гравців військово-політичного Minecraft-сервера **LastFront** (`lastfront.vip`).

## Структура проєкту
- `main.py` — запуск бота та підключення роутерів.
- `config.py` — завантаження `BOT_TOKEN` зі змінних середовища (`.env`).
- `keyboards.py` — головне меню (Reply) та інлайн-кнопки (Inline).
- `routers/` — роутери, розбиті за логікою:
  - `start.py` — `/start`, `/help`.
  - `server.py` — інформація про сервер, IP, лаунчер, правила, посилання.
  - `guide.py` — довідник гравця (зброя, техніка, клани, поради).
  - `support.py` — FAQ, підтримка та обробка невідомих повідомлень.
- `.env.example` — приклад файлу змінних середовища (сам `.env` у `.gitignore`, щоб не спалити токен).

## Як запустити
1. Встанови залежності:
   ```bash
   pip install -r requirements.txt
   ```
2. Скопіюй `.env.example` у `.env` і встав токен від `@BotFather`:
   ```env
   BOT_TOKEN=123456:ABC-DEF...
   ```
3. Запусти бота:
   ```bash
   python main.py
   ```
