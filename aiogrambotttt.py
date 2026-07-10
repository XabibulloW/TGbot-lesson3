from config import TOKEN
from aiogram import Bot, Dispatcher, executor
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start_handler(message):
    await message.answer("Salom, bu mening birinchi aiogram botim.")

@dp.message_handler(commands=["help"])
async def help_handler(message):
    await message.answer(
        "/start - Botni ishga tushurish\n"
        "/help - yordam\n"
        "/translate - tarjima"
    )

def knopkala():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("Translate 🌍"))
    kb.add(KeyboardButton("Help 🆘"))
    return kb

@dp.message_handler()
async def echo_handler(message):
    await message.answer(f"Siz yozdingiz: {message.text}")

@dp.message_handler(commands=["button"])
async def button_handler(message):
    message.answer("harakatni tanlang: ", reply_markup=knopkala())


    

if __name__ == "__main__":
    print("started...")
    executor.start_polling(dp)