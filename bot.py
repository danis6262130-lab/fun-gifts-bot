from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor

TOKEN86604126758660412675 = "AAEl4WR7DY38fD_qPInbxUljZ4WlwrZ4z4s"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

kb = ReplyKeyboardMarkup(resize_keyboard=True)

kb.row(
    KeyboardButton("✍️Создать сделку"),
    KeyboardButton("🪪Мои сделки")
)

kb.row(
    KeyboardButton("🔐Верификация"),
    KeyboardButton("💳Реквизиты")
)

kb.row(
    KeyboardButton("🌐Язык"),
    KeyboardButton("📩Обращения")
)

kb.row(
    KeyboardButton("📞Поддержка")
)

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        "Добро пожаловать в FunGifts\n\n"
        "🛡️ Защита от мошенников\n"
        "💰 Авто-сделки\n"
        "📊 История сделок\n"
        "🎯 Поддержка 24/7",
        reply_markup=kb
    )

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)