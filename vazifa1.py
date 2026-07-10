from config import TOKEN
from aiogram import Bot, Dispatcher, executor
from aiogram.types import *
import random


bot = Bot(TOKEN)
dp = Dispatcher(bot)



kb = ReplyKeyboardMarkup(resize_keyboard=True)

btn1 = KeyboardButton("Mening joyim 📍", request_location=True)
btn2 = KeyboardButton("Tasodifiy joy 🎲")
btn3 = KeyboardButton("Men qayerdaman 🤔")

kb.add(btn1, btn2, btn3)



places = [
    ("Paris", 48.8566, 2.3522),
    ("London", 51.5074, -0.1278),
    ("Berlin", 52.5200, 13.4050),
    ("Dubai", 25.2048, 55.2708)
]


@dp.message_handler(commands=["start"])
async def start(message: Message):
    await message.answer("Tanlangb", reply_markup=kb)



@dp.message_handler(content_types=["location"])
async def get_location(message: Message):

    lat = message.location.latitude
    lon = message.location.longitude

    link = f"https://maps.google.com/?q={lat},{lon}"

    ikb = InlineKeyboardMarkup()
    btn = InlineKeyboardButton("Ochish", url=link)

    ikb.add(btn)

    await message.answer(
        "Sizning joyingiz",
        reply_markup=ikb
    )

@dp.message_handler(content_types=["location"]):
        


@dp.message_handler(text="Tasodifiy joy")
async def random_place(message: Message):

    city = random.choice(places)

    name = city[0]
    lat = city[1]
    lon = city[2]

    link = f"https://maps.google.com/?q={lat},{lon}"

    ikb = InlineKeyboardMarkup()
    btn = InlineKeyboardButton("Mapda ochihs", url=link)

    ikb.add(btn)

    await message.answer(
        name,
        reply_markup=ikb
    )


executor.start_polling(dp)