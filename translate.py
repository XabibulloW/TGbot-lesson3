from aiogram import Bot, Dispatcher, executor, types
from config import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

en_ru = {
    "hello": "привет",
    "cat": "кот",
    "dog": "собака",
    "book": "книга",
    "gun": "ствол",
    "laptop": "ноутбук",
    "room": "комната",
    "wall": "стена",
    "window": "окно"
}

ru_en = {v: k for k, v in en_ru.items()}

user_mode = {}

def lang_keyboard():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("EN -> RU", callback_data="en_ru"))
    kb.add(types.InlineKeyboardButton("RU -> EN", callback_data='ru_en'))
    return kb

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        "Hello! I'm plain translator.\n"
        "Use /translate"
    )

@dp.message_handler(commands=["translate"])
async def translate(message: types.Message):
    await message.answer(
        "Выберите направление перевода:",
        reply_markup=lang_keyboard()
    )


@dp.callback_query_handler()
async def choose_lang(call: types.CallbackQuery):
    user_mode[call.from_user.id] = call.data

    await call.message.answer("Введите слово для перевода:")
    await call.answer()


@dp.message_handler()
async def translate_word(message: types.Message):
    mode = user_mode.get(message.from_user.id)
    word = message.text.lower()

    if mode == "en_ru":
        result = en_ru.get(word, "Слово не найдено")

    elif mode == "ru_en":
        result = ru_en.get(word, "Word not found")

    else:
        return

    await message.answer(f"Перевод: {result}")


if __name__ == "__main__":
    executor.start_polling(dp)
