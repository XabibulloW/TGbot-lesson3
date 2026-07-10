import telebot
from telebot import types
import datetime

TOKEN = "8749279769:AAG8C1yu1OPRsZS4zg5ZJ1IcE_soR1m5sEs"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start", "button"])
def start(message):
    if message.text == "/start":
        bot.send_message(message.chat.id, f"Hello, @{message.from_user.username} \n🗄️ Telegram Botga xush kelibsiz\n\n/start - Botni ishga tushurish🤖\n/button - tugmalar bilan ishlash🔁\n\nBiz haqimizda - Biz 2023 yildan beri Telegram bot yaratib kelamiz (hazl), va biz zo'rmiz.😎\nHizmatlar - biz bilan siz quruq qolasiz.💵")
    elif message.text == "/button":
        inline_kb = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton("Site🌐", url="https://python.org")
        btn2 = types.InlineKeyboardButton("Documentation📃", url="https://docs.python.org")
        btn3 = types.InlineKeyboardButton("dislike", callback_data="dislike")
        btn4 = types.InlineKeyboardButton("like", callback_data="dislike")
        btn5 = types.InlineKeyboardButton("My ID", callback_data="id")
        btn6 = types.InlineKeyboardButton("Date📅", callback_data="date")

        inline_kb.add(btn1, btn2, btn3, btn4, btn5, btn6)
        bot.send_message(message.chat.id, "Qanaqadr text", reply_markup=inline_kb)
    


@bot.callback_query_handler(func=lambda c: c.data == "like")
def cl_handle(call):
    # print(call)

    # callbackga javob
    bot.answer_callback_query(call.id, "like👍🏻")

    # yoki message edit qilish
    # bot.edit_message_text(
    #     "Button bosildi",
    #     chat_id=call.message.chat.id,
    #     message_id=call.message.message_id
    # )
@bot.callback_query_handler(func=lambda c: c.data == "dislike")
def cl_handle(call):
    # print(call)

    # callbackga javob
    bot.answer_callback_query(call.id, "dislike👎🏻")

@bot.callback_query_handler(func=lambda c: c.data == "id")
def cl_handle(call):
    # print(call)

    # callbackga javob
    bot.answer_callback_query(call.id, call.from_user.id)

@bot.callback_query_handler(func=lambda c: c.data == "date")
def cl_handle(call):
    # print(call)

    # callbackga javob
    bot.answer_callback_query(call.id, datetime.datetime.today())

bot.polling()