import telebot
from telebot import types
from pprint import pprint
import datetime

TOKEN = "8749279769:AAG8C1yu1OPRsZS4zg5ZJ1IcE_soR1m5sEs"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start", "button"])
def start(message):
    if message.text == "/start":
        bot.send_message(message.chat.id, f"Hello, @{message.from_user.username} \n🗄️ Telegram Botga xush kelibsiz\n\n/start - Botni ishga tushurish🤖\n/button - tugmalar bilan ishlash🔁\n\nBiz haqimizda - Biz 2023 yildan beri Telegram bot yaratib kelamiz (hazl), va biz zo'rmiz.😎\nHizmatlar - biz bilan siz quruq qolasiz.💵")
    elif message.text == "/button":
        keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)

        btnHello = types.KeyboardButton("Hello👋🏿")
        btnBye = types.KeyboardButton("Bye 🙋🏿‍♂️")
        btnName = types.KeyboardButton("My name👱🏿")
        btnID = types.KeyboardButton("My 🆔")
        btnDate = types.KeyboardButton("Datetime📅")
        btnHelp = types.KeyboardButton("Help🆘")
        btnSticker = types.KeyboardButton("Sticker🤡")
        btnMenu = types.KeyboardButton("Menu📃")

        keyboard.row(btnHelp)
        keyboard.add(btnHello, btnBye, btnName, btnID, btnDate, btnSticker)
        keyboard.row(btnMenu)
        bot.send_message(message.chat.id, "Tugmalarni bosing ◀️", reply_markup=keyboard)


@bot.message_handler(func=lambda msg: True)
def HandlingName (msg):
    if msg.text == "My name👱🏿":
        bot.send_message(msg.chat.id, msg.from_user.first_name)
    elif msg.text == "My 🆔":
        bot.send_message(msg.chat.id, msg.from_user.id)
    elif msg.text == "Datetime📅":
        bot.send_message(msg.chat.id, f"Bugun: {datetime.datetime.today()}")
    elif msg.text == "Help🆘":
        bot.send_message(msg.chat.id, f"Knopkalar bo'yicha guide👨🏻‍🏫\n\nHello👋🏿 - Salomlashish\nBye 🙋🏿‍♂️ - Hayrlashish\nMy name👱🏿 - Ismingizni chiqarib beradi\nMy 🆔 - Telegram ID ingizni chiqarib beradi\nHelp🆘 - Komandalar bo'yicha yordam")
    elif msg.text == "Sticker🤡":
        bot.send_message(msg.chat.id, "🤡")
    elif msg.text == "Menu📃":
        keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)

        btnJoke = types.KeyboardButton("Joke🤡")
        btnSitata = types.KeyboardButton("Sitata💵")
        btnOrqaga = types.KeyboardButton("Back🔙")

        keyboard.add(btnJoke, btnSitata, btnOrqaga)
        bot.send_message(msg.chat.id, "Tugmalarni bosing ◀️", reply_markup=keyboard)
    elif msg.text == "Joke🤡":
        bot.send_message(msg.chat.id, "Hazil: Yosh Doda👶🏻")
    elif msg.text == "Sitata💵":
        bot.send_message(msg.chat.id, "Qilasan Qilasan Qilasan - Rezultat yoq😔\nQilasan Qilasan Qilasan - Rezultat yoq🥺\nQilasan Qilasan Qilasan - Boom Mana Rezultat😎")
    elif msg.text == "Back🔙":
        keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)

        btnHello = types.KeyboardButton("Hello👋🏿")
        btnBye = types.KeyboardButton("Bye 🙋🏿‍♂️")
        btnName = types.KeyboardButton("My name👱🏿")
        btnID = types.KeyboardButton("My 🆔")
        btnDate = types.KeyboardButton("Datetime📅")
        btnHelp = types.KeyboardButton("Help🆘")
        btnSticker = types.KeyboardButton("Sticker🤡")
        btnMenu = types.KeyboardButton("Menu📃")

        keyboard.row(btnHelp)
        keyboard.add(btnHello, btnBye, btnName, btnID, btnDate, btnSticker)
        keyboard.row(btnMenu)
        bot.send_message(msg.chat.id, "Tugmalarni bosing ◀️", reply_markup=keyboard)


 

bot.polling()