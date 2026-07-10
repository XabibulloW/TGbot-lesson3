from config import TOKEN
from aiogram import Bot, Dispatcher, executor
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start_handler(message):
    await message.answer("Salom, bu mening birinchi aiogram botim.")

@dp.message_handler(commands=["say"])
async def say_handler(message):
    print(message.text)
    parts = message.text.split(maxsplit=1)
    print(parts)
    if len(parts) == 1:
        await message.answer("Vi ne napisali argument, NAPISHI PLIN")
        return
    user_text = parts[1]
    await message.answer(f"Vi napisali: {user_text}")

@dp.message_handler(commands=["add"])
async def add_handler(message):
    parts = message.text.split(maxsplit=3)
    if len(parts) == 1:
        await message.answer("Vi ne napisali argument, NAPISHI PLIN")
        return
    user_text1 = parts[1]
    user_text2 = parts[2]
    await message.answer(f"summma dvux chisel ravno: {int(user_text1) + int(user_text2)}")

@dp.message_handler(commands=["reverse"])
async def reverse_handler(message):
    parts = message.text.split(maxsplit=1)
    if len(parts) == 1:
        await message.answer("Vi ne napisali argument, NAPISHI PLIN")
        return
    user_text = parts[1]
    await message.answer(f"text katoriy vi napisali no naoborot: {user_text[::-1]}")

@dp.message_handler(commands=["upper"])
async def upper_handler(message):
    parts = message.text.split(maxsplit=1)
    if len(parts) == 1:
        await message.answer("Vi ne napisali argument, NAPISHI PLIN")
        return
    user_text = parts[1]
    await message.answer(f"Text katoriy vi napissali no zaglavnimi: {user_text.upper()}")

user_data = {}
@dp.message_handler(commands=["register"])
async def register(message):
    await message.answer("Kak tibya zavut??????")
    bot.register_next_step_handler(message, get_name)

async def get_name(message):
    user_data["name"] == message.answer
    await message.answer(f"Gatova! Vot tvaya anketa:\nIMya: {user_data['name']}")
    

if __name__ == "__main__":
    print("started...")
    executor.start_polling(dp)      




# lst = [1, 2, 3, 4, 5]

# print(lst[::-1])