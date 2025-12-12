import asyncio
import sqlite3
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums import ParseMode
from aiogram.types import FSInputFile
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from dotenv import load_dotenv

# ==== НАЛАШТУВАННЯ ====
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
IMAGE_URL = os.getenv("IMAGE_URL")
MINI_APP_URL = os.getenv("MINI_APP_URL")

awaiting_broadcast = set()

from aiogram.client.default import DefaultBotProperties

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher()

# ==== ІНІЦІАЛІЗАЦІЯ БД ====
def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            last_name TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_user(user: types.User):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR IGNORE INTO users (user_id, username, first_name, last_name)
        VALUES (?, ?, ?, ?)
    """, (user.id, user.username, user.first_name, user.last_name))
    conn.commit()
    conn.close()

def get_all_users():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users")
    users = [row[0] for row in cursor.fetchall()]
    conn.close()
    return users

# ==== /start ====
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    add_user(message.from_user)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text="Open Mini App 🚀",
                web_app=WebAppInfo(url=MINI_APP_URL)
            )]
        ]
    )

    await bot.send_photo(
        chat_id=message.chat.id,
        photo=FSInputFile(IMAGE_URL),
        caption=(
            "<b>Hi there! 👋</b>\n"
            "Welcome to our mini app — here you can buy Telegram Stars "
            "<b>up to 30% cheaper</b> than on Telegram! 🚀"
        ),
        reply_markup=keyboard
    )


# ==== /broadcast ====
@dp.message(Command("broadcast"))
async def broadcast_cmd(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        return await message.reply("⛔ У тебе немає прав для розсилки.")
    
    awaiting_broadcast.add(message.from_user.id)
    await message.reply("Введи текст для розсилки:")

@dp.message(F.text)
async def handle_broadcast_text(message: types.Message):
    if message.from_user.id not in awaiting_broadcast:
        return  # це не розсилка, просто звичайне повідомлення

    awaiting_broadcast.remove(message.from_user.id)
    text = message.text
    users = get_all_users()
    success, fail = 0, 0

    for user_id in users:
        try:
            await bot.send_message(user_id, text)
            success += 1
            await asyncio.sleep(0.05)
        except Exception as e:
            print(f"Помилка надсилання {user_id}: {e}")
            fail += 1

    await message.answer(
        f"✅ Розсилка завершена.\n📬 Успішно: {success}\n❌ Помилок: {fail}"
    )

# ==== ЗАПУСК ====
async def main():
    init_db()
    print("Бот запущений...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
