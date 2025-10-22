import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
import logging

# Включаем логи (чтобы видеть ошибки)
logging.basicConfig(level=logging.INFO)

# 🔑 Твой токен (вставь свой)
TOKEN = "7914549448:AAHxSiSgKYCR4Xw_h0MvImI-oX2MH8nUtkQ"

# Создаём экземпляры бота и диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- Главное меню ---
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🧾 Истории")],
        [KeyboardButton(text="🕵️ Криминальные истории")],
        [KeyboardButton(text="🤯 Фан факты")],
    ],
    resize_keyboard=True
)

# --- Обработка команды /start ---
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "Привет! 👋\nВыбери категорию, и я пришлю интересный пост:",
        reply_markup=menu
    )

# --- Обработка кнопок ---
@dp.message(lambda msg: msg.text == "🧾 Истории")
async def send_story(message: types.Message):
    await message.answer("📖 Здесь будет история (пока тест).")

@dp.message(lambda msg: msg.text == "🕵️ Криминальные истории")
async def send_crime(message: types.Message):
    await message.answer("🚨 Здесь будет криминальная история (пока тест).")

@dp.message(lambda msg: msg.text == "🤯 Фан факты")
async def send_funfact(message: types.Message):
    await message.answer("💡 Здесь будет фан факт (пока тест).")

# --- Запуск бота ---
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
